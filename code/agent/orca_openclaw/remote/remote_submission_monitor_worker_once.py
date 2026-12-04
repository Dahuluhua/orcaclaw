from __future__ import annotations

import argparse
import json
import time
import traceback
from pathlib import Path
from typing import Any

from orca_openclaw.core import background_tasks
from orca_openclaw.core.json_io import read_json, write_json
from orca_openclaw.core.paths import project_root
from orca_openclaw.core.run_store import append_event, run_dir, update_manifest
from orca_openclaw.remote.config import get_profile
from orca_openclaw.remote.job_monitor import poll_submission_once
from orca_openclaw.remote.job_store import read_job_state, write_job_state
from orca_openclaw.remote.session_pool import get_session
from orca_openclaw.remote.service import execute_remote_submission
from orca_openclaw.parse.orca_records import parse_run_orca_outputs
from orca_openclaw.remote.submission_store import append_submission_event, read_submission_state

_TERMINAL = {"completed", "failed", "cancelled"}
_MAX_DEBUG_TRACEBACK_CHARS = 12_000


def _load(path: str) -> dict[str, Any]:
    data = read_json(Path(path))
    return data if isinstance(data, dict) else {}


def _write_failure_debug(
    debug_dir: str,
    payload: dict[str, Any],
    exc: BaseException,
    formatted_traceback: str,
) -> None:
    """Persist bounded worker diagnostics without expanding the callback result."""

    try:
        run_id = str(payload.get("run_id") or "").strip()
        root = project_root()
        debug = {
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback": formatted_traceback[-_MAX_DEBUG_TRACEBACK_CHARS:],
            "cwd": str(Path.cwd()),
            "resolved_project_root": str(root),
            "resolved_run_path": str(run_dir(run_id, create=False)) if run_id else None,
        }
        write_json(Path(debug_dir) / "worker_error_debug.json", debug)
    except Exception:
        # Diagnostics must not replace the original worker failure.
        pass


def _jobs(run_id: str, submission_id: str, submission: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        read_job_state(run_id, str(job_id), submission_id)
        for job_id in submission.get("job_ids") or []
        if str(job_id)
    ]



def _prepare_parsed_results(run_id: str, submission_id: str, jobs: list[dict[str, Any]]) -> dict[str, Any]:
    """Create generic parsed page records before the remote task wakes OpenClaw."""

    prepared: list[dict[str, Any]] = []
    failed: list[dict[str, Any]] = []
    skipped: list[dict[str, Any]] = []
    for job in jobs:
        job_id = str(job.get("job_id") or "").strip()
        if not job_id:
            continue
        transfer_state = str(job.get("transfer_state") or "")
        job_state = str(job.get("job_state") or "")
        if transfer_state != "downloaded":
            skipped.append({"job_id": job_id, "reason": f"transfer_state={transfer_state or 'missing'}"})
            continue
        last: dict[str, Any] = {}
        for attempt in range(1, 4):
            try:
                last = parse_run_orca_outputs(run_id, job_id=job_id)
            except Exception as exc:
                last = {"status": "failed", "summary": f"{type(exc).__name__}: {exc}"}
            if str(last.get("status") or "") == "completed" and last.get("records"):
                parsed_output_records = []
                for row in last.get("records") or []:
                    if not isinstance(row, dict) or not str(row.get("record_id") or ""):
                        continue
                    pointer = {
                        key: row.get(key)
                        for key in (
                            "record_id",
                            "output_record_relpath",
                            "page_index_relpath",
                            "section_index_relpath",
                            "page_count",
                            "last_page_id",
                            "failure_evidence_page_ids",
                            "failure_excerpts",
                            "termination",
                        )
                        if row.get(key) not in (None, "", [], {})
                    }
                    parsed_output_records.append(pointer)
                write_job_state(
                    run_id,
                    job_id,
                    submission_id=submission_id,
                    parsed_output_records=parsed_output_records,
                    parsed_output_error=None,
                )
                prepared.append(
                    {
                        "job_id": job_id,
                        "job_state": job_state,
                        "parsed_output_records": parsed_output_records,
                    }
                )
                append_event(
                    run_id,
                    {
                        "tool": "automatic_orca_result_paging",
                        "status": "completed",
                        "submission_id": submission_id,
                        "job_id": job_id,
                        "record_count": len(last.get("records") or []),
                    },
                )
                break
            if attempt < 3:
                time.sleep(0.2 * attempt)
        else:
            parser_error = str(last.get("summary") or last.get("error") or "automatic parser did not produce a record")[-500:]
            write_job_state(
                run_id,
                job_id,
                submission_id=submission_id,
                parsed_output_records=[],
                parsed_output_error=parser_error,
            )
            failed.append(
                {
                    "job_id": job_id,
                    "job_state": job_state,
                    "reason": parser_error,
                }
            )
            append_event(
                run_id,
                {
                    "tool": "automatic_orca_result_paging",
                    "status": "failed",
                    "submission_id": submission_id,
                    "job_id": job_id,
                    "reason": failed[-1]["reason"],
                },
            )
    if prepared:
        update_manifest(run_id, last_parse_artifact="parsed/orca_outputs")
    append_submission_event(
        run_id,
        submission_id,
        {
            "event": "automatic_orca_result_paging_finished",
            "prepared": len(prepared),
            "failed": len(failed),
            "skipped": len(skipped),
        },
    )
    return {"prepared": prepared, "failed": failed, "skipped": skipped}

def run(payload: dict[str, Any]) -> dict[str, Any]:
    run_id = str(payload.get("run_id") or "")
    submission_id = str(payload.get("submission_id") or "")
    profile_name = str(payload.get("profile") or "default")
    config_path = payload.get("config_path")
    poll_seconds = max(5.0, float(payload.get("poll_seconds") or 30.0))
    wait_seconds = max(0.0, float(payload.get("wait_seconds") or 0.0))
    if not run_id or not submission_id:
        raise ValueError("remote_submission_monitor requires run_id and submission_id")

    append_submission_event(
        run_id,
        submission_id,
        {"event": "remote_submission_worker_started", "poll_seconds": poll_seconds},
    )
    submit_result = execute_remote_submission(
        run_id=run_id,
        submission_id=submission_id,
        profile=profile_name,
        config_path=config_path,
        mode=str(payload.get("mode") or "single"),
        slurm=payload.get("slurm") if isinstance(payload.get("slurm"), dict) else None,
        array=payload.get("array") if isinstance(payload.get("array"), dict) else None,
        pack=payload.get("pack") if isinstance(payload.get("pack"), dict) else None,
    )
    if str(submit_result.get("status") or "") == "failed":
        submission = read_submission_state(run_id, submission_id)
        return {
            "status": "failed",
            "summary": str(submit_result.get("summary") or "Remote upload or submission failed."),
            "error_type": submit_result.get("error_type"),
            "error": submit_result.get("error"),
            "payload": {
                "run_id": run_id,
                "submission_id": submission_id,
                "submission_state": submission.get("submission_state"),
                "summary": str(submit_result.get("summary") or "Remote upload or submission failed."),
            },
        }

    if wait_seconds > 0:
        time.sleep(wait_seconds)

    last_error: dict[str, Any] | None = None
    while True:
        submission = read_submission_state(run_id, submission_id)
        state = str(submission.get("submission_state") or "missing")
        if state in _TERMINAL:
            break
        try:
            profile = get_profile(profile_name or str(submission.get("profile") or "default"), config_path=config_path)
            poll_submission_once(get_session(profile), profile, run_id, submission_id)
            last_error = None
        except Exception as exc:
            last_error = {"error_type": type(exc).__name__, "error": str(exc)}
            append_submission_event(run_id, submission_id, {"event": "remote_submission_monitor_poll_warning", **last_error})
        submission = read_submission_state(run_id, submission_id)
        if str(submission.get("submission_state") or "missing") in _TERMINAL:
            break
        time.sleep(poll_seconds)

    jobs = _jobs(run_id, submission_id, submission)
    final_state = str(submission.get("submission_state") or "missing")
    application_failed = sum(1 for job in jobs if str(job.get("job_state") or "") == "application_failed")
    infrastructure_failed = sum(1 for job in jobs if str(job.get("job_state") or "") in {"failed", "missing_output", "transfer_failed", "cancelled"})
    paging = _prepare_parsed_results(run_id, submission_id, jobs) if final_state == "completed" else {"prepared": [], "failed": [], "skipped": []}
    paging_failed = len(paging.get("failed") or [])
    paging_skipped = len(paging.get("skipped") or [])
    paging_problems = paging_failed + paging_skipped
    status = "completed" if final_state == "completed" and application_failed == 0 and infrastructure_failed == 0 and paging_problems == 0 else "failed"
    if final_state == "completed" and application_failed > 0 and paging_problems == 0:
        summary = (
            f"Remote submission finished, but ORCA failed in {application_failed} of "
            f"{len(jobs)} job(s); parsed failure evidence is ready."
        )
    elif final_state == "completed" and application_failed > 0:
        summary = (
            f"Remote submission finished with {application_failed} ORCA application failure(s), "
            f"and automatic result paging failed for {paging_problems} job(s)."
        )
    elif final_state == "completed" and paging_problems == 0:
        summary = (
            f"Remote submission finished and parsed pages are ready: {len(jobs)} job(s), "
            f"{application_failed} application failure(s), {infrastructure_failed} infrastructure failure(s)."
        )
    elif final_state == "completed":
        summary = (
            f"Remote calculation and download completed, but automatic result paging failed for "
            f"{paging_problems} job(s)."
        )
    else:
        summary = f"Remote submission could not complete ({final_state})."
    return {
        "status": status,
        "summary": summary,
        "payload": {
            "run_id": run_id,
            "submission_id": submission_id,
            "submission_state": final_state,
            "application_failed_count": application_failed,
            "infrastructure_failed_count": infrastructure_failed,
            "last_poll_error": last_error,
            "parsed_results": paging,
            "summary": summary,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-file", required=True)
    parser.add_argument("--output-file", required=True)
    parser.add_argument("--debug-dir", required=True)
    args = parser.parse_args()
    payload = _load(args.input_file)
    try:
        result = run(payload)
    except Exception as exc:
        _write_failure_debug(args.debug_dir, payload, exc, traceback.format_exc())
        result = {"status": "failed", "error_type": type(exc).__name__, "error": str(exc)}
    write_json(Path(args.output_file), result)

    # The generic background state must reach the same terminal state even if
    # an OpenClaw binding was delayed or missing.  This also writes the
    # completion event that a newly attached watcher can deliver immediately.
    run_id = str(payload.get("run_id") or "").strip()
    task_id = str(payload.get("background_task_id") or "").strip()
    if run_id and task_id:
        try:
            background_tasks.inspect(run_id, task_id)
        except Exception:
            pass
    return 0 if result.get("status") == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
