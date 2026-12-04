from __future__ import annotations

import time
from typing import Any

from orca_openclaw.parse.orca_records import parse_run_orca_outputs, repair_existing_orca_record_metadata
from orca_openclaw.remote.job_store import iter_job_states, write_execution_receipt, write_job_state


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def repair_run_result_metadata(
    run_id: str,
    *,
    full_reparse: bool = False,
    rebuild_title_vectors: bool = False,
) -> dict[str, Any]:
    repaired_receipts = 0
    repaired_job_states = 0
    receipt_errors: list[dict[str, str]] = []
    for job in iter_job_states(run_id):
        job_id = str(job.get("job_id") or "")
        submission_id = str(job.get("submission_id") or "")
        if not job_id or not submission_id:
            continue
        try:
            if repair_terminal_job_state_snapshot(run_id, job_id, submission_id=submission_id, state=job):
                repaired_job_states += 1
            write_execution_receipt(run_id, job_id, submission_id=submission_id)
            repaired_receipts += 1
        except Exception as exc:
            receipt_errors.append(
                {
                    "job_id": job_id,
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )
    parse_summary = (
        parse_run_orca_outputs(run_id)
        if full_reparse
        else repair_existing_orca_record_metadata(
            run_id,
            rebuild_title_vectors=rebuild_title_vectors,
        )
    )
    return {
        "run_id": run_id,
        "status": "completed" if not receipt_errors and parse_summary.get("status") == "completed" else "completed_with_errors",
        "repaired_receipt_count": repaired_receipts,
        "repaired_job_state_count": repaired_job_states,
        "receipt_errors": receipt_errors,
        "parse_summary": parse_summary,
        "repair_mode": "full_reparse" if full_reparse else "metadata_only",
        "repaired_at": now_iso(),
    }


def repair_terminal_job_state_snapshot(
    run_id: str,
    job_id: str,
    *,
    submission_id: str,
    state: dict[str, Any],
) -> bool:
    """Normalize a stale scheduler snapshot after deterministic terminal evidence.

    Historical monitor callbacks can finish downloading a successful ORCA job
    before a final scheduler poll replaces ``RUNNING``.  Preserve that observed
    value as repair provenance, but expose the semantically final scheduler state
    to collectors.  Non-terminal and failed jobs are never rewritten.
    """

    job_state = str(state.get("job_state") or "").strip().lower()
    execution_state = str(state.get("execution_state") or "").strip().lower()
    transfer_state = str(state.get("transfer_state") or "").strip().lower()
    exit_code = state.get("exit_code")
    normal = bool(state.get("orca_terminated_normally")) or execution_state == "orca_terminated_normally"
    if not (job_state == "completed" and normal and transfer_state == "downloaded" and exit_code == 0):
        return False

    scheduler_state = str(state.get("scheduler_state") or "").strip().lower()
    slurm_state = str(state.get("slurm_state") or "").strip().upper()
    if scheduler_state == "completed" and slurm_state in {"", "COMPLETED"}:
        return False

    repair_metadata = dict(state.get("metadata_repair") or {})
    repair_metadata.setdefault(
        "terminal_scheduler_normalization",
        {
            "previous_scheduler_state": state.get("scheduler_state"),
            "previous_slurm_state": state.get("slurm_state"),
            "reason": "completed job with exit_code=0, normal ORCA termination, and downloaded outputs",
            "repaired_at": now_iso(),
        },
    )
    write_job_state(
        run_id,
        job_id,
        submission_id=submission_id,
        scheduler_state="completed",
        slurm_state="COMPLETED",
        metadata_repair=repair_metadata,
    )
    return True

