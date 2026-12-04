from __future__ import annotations

import fnmatch
import hashlib
import posixpath
import time
from pathlib import Path
from typing import Any, Dict, Optional

from orca_openclaw.core.json_io import write_json
from orca_openclaw.remote.cleanup import cleanup_remote_junk
from orca_openclaw.remote.config import RemoteProfile
from orca_openclaw.remote.job_runner import remote_job_root, remote_submission_root
from orca_openclaw.remote.job_store import (
    append_job_event,
    job_dir,
    job_relpath,
    read_job_state,
    record_remote_artifact,
    write_execution_receipt,
    write_job_state,
)
from orca_openclaw.remote.slurm_status import inspect_slurm_job, state_to_submission_state
from orca_openclaw.remote.submission_runner import recover_slurm_job_id
from orca_openclaw.remote.submission_store import append_submission_event, read_submission_state, write_submission_state
from orca_openclaw.remote.ssh_session import SshSession

_TERMINAL_JOB_STATES = {"completed", "application_failed", "cancelled", "missing_output", "transfer_failed"}


def _now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _scheduler_pending_start(job_state: dict[str, Any], observed_at: str) -> tuple[str, str]:
    previous_scheduler_state = str(job_state.get("scheduler_state") or "")
    existing = str(job_state.get("pending_since") or "").strip()
    source = str(job_state.get("pending_since_source") or "").strip()
    if previous_scheduler_state == "pending":
        if existing and source:
            return existing, source
        # Tasks that were already pending before this field existed have no
        # transition timestamp. Their submitted_at plus an unchanged persisted
        # scheduler_state=pending is the earliest authoritative boundary that
        # can be recovered without parsing logs or inventing state.
        submitted_at = str(job_state.get("submitted_at") or "").strip()
        return submitted_at or existing or observed_at, "legacy_pending_backfill"
    return observed_at, "first_pending_observation"


def _slurm_status_snapshot(
    value: Any,
    *,
    observed_at: Any = None,
    superseded_by: Optional[str] = None,
) -> Optional[dict[str, Any]]:
    if not isinstance(value, dict) or not value:
        return None
    snapshot = dict(value)
    snapshot["snapshot"] = True
    if not snapshot.get("observed_at"):
        snapshot["observed_at"] = str(observed_at or _now_iso())
    if superseded_by:
        snapshot["superseded_by"] = superseded_by
    return snapshot


def _exit_marker_scheduler_updates(previous: dict[str, Any]) -> dict[str, Any]:
    """Record scheduler completion without losing the last raw Slurm observation."""

    updates: dict[str, Any] = {
        "scheduler_state": "completed",
        "scheduler_state_source": "exit_marker",
    }
    if previous.get("slurm_state") not in (None, ""):
        updates["slurm_state_is_snapshot"] = True
        updates["slurm_observed_at"] = str(
            previous.get("slurm_observed_at")
            or previous.get("updated_at")
            or _now_iso()
        )
    return updates


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def poll_submission_once(session: SshSession, profile: RemoteProfile, run_id: str, submission_id: str) -> Dict[str, Any]:
    """Inspect ORCA markers first and Slurm state second.

    Array jobs use their own ``slurm_ref`` (for example ``12345_7``) rather
    than inheriting the parent array state. Pack and single jobs share the
    parent Slurm allocation but keep independent ORCA and transfer states.
    """

    state = read_submission_state(run_id, submission_id)
    if str(state.get("submission_state") or "") == "cancelled":
        return {
            "submission_state": "cancelled",
            "scheduler_state": "cancelled",
            "job_counts": {},
            "all_terminal": True,
        }
    job_ids = [str(x) for x in (state.get("job_ids") or []) if str(x)]
    mode = str(state.get("mode") or "single")
    slurm_job_id = str(state.get("slurm_job_id") or "")
    parent_slurm_cache: Optional[dict[str, Any]] = None

    def ensure_slurm_id() -> str:
        nonlocal slurm_job_id, state
        if slurm_job_id:
            return slurm_job_id
        job_name = str((state.get("slurm") or {}).get("job_name") or "")
        recovered = recover_slurm_job_id(
            session,
            remote_submission_root(profile, run_id, submission_id),
            job_name,
        )
        if recovered:
            slurm_job_id = recovered
            state = _attach_recovered_slurm(run_id, submission_id, mode, job_ids, recovered)
        return slurm_job_id

    def parent_slurm() -> dict[str, Any]:
        nonlocal parent_slurm_cache
        if parent_slurm_cache is None:
            parent_id = ensure_slurm_id()
            parent_slurm_cache = inspect_slurm_job(session, parent_id) if parent_id else {"state": "UNKNOWN"}
        return parent_slurm_cache

    counts = {
        "pending": 0,
        "running": 0,
        "download_pending": 0,
        "downloading": 0,
        "completed": 0,
        "application_failed": 0,
        "cancelled": 0,
        "missing_output": 0,
        "transfer_failed": 0,
    }
    active_downloads: list[str] = []
    exit_marker_job_ids: set[str] = set()
    scheduler_pending_since: list[str] = []
    scheduler_pending_reasons: dict[str, int] = {}

    for job_id in job_ids:
        jstate = read_job_state(run_id, job_id, submission_id)
        current = str(jstate.get("job_state") or "")

        if current == "downloading":
            # A prior monitor may have stopped mid-transfer. The same immutable
            # job is resumed; no new sbatch submission is created.
            jstate = write_job_state(
                run_id,
                job_id,
                submission_id=submission_id,
                job_state="download_pending",
                transfer_state="retryable_error",
                last_error="Previous download did not reach a terminal transfer state.",
            )
            current = "download_pending"

        if current in _TERMINAL_JOB_STATES:
            counts[current] += 1
            continue

        # The application marker is authoritative and is checked before Slurm.
        exit_info = _find_exit_file(session, remote_job_root(profile, run_id, submission_id, job_id))
        if exit_info:
            exit_marker_job_ids.add(job_id)
            exit_code = _read_exit_code(session, exit_info["remote_path"])
            final = _download_and_finalize_job(
                session,
                profile,
                run_id,
                submission_id,
                job_id,
                exit_code,
            )
            final_state = str(final.get("job_state") or "download_pending")
            if final_state in counts:
                counts[final_state] += 1
            else:
                counts["download_pending"] += 1
            continue

        # An array parent can be RUNNING/COMPLETED while individual tasks are in
        # different states. Inspect the exact task reference for each job.
        if mode == "array":
            if not str(jstate.get("slurm_ref") or ""):
                ensure_slurm_id()
                jstate = read_job_state(run_id, job_id, submission_id)
            slurm_ref = str(jstate.get("slurm_ref") or "")
            job_slurm = inspect_slurm_job(session, slurm_ref) if slurm_ref else parent_slurm()
        else:
            job_slurm = parent_slurm()
        job_scheduler_state = state_to_submission_state(job_slurm)

        if current == "download_pending":
            # The previous transfer failed. Keep the execution intact and retry
            # the same job as soon as its marker is visible again.
            write_job_state(
                run_id,
                job_id,
                submission_id=submission_id,
                job_state="download_pending",
                scheduler_state=job_scheduler_state,
                transfer_state="retryable_error",
                slurm_state=job_slurm.get("state"),
            )
            counts["download_pending"] += 1
            continue

        if job_scheduler_state == "pending":
            pending_since, pending_since_source = _scheduler_pending_start(jstate, _now_iso())
            updated_job = write_job_state(
                run_id,
                job_id,
                submission_id=submission_id,
                job_state="pending",
                scheduler_state="pending",
                execution_state="not_started",
                slurm_state=job_slurm.get("state"),
                slurm_reason=job_slurm.get("reason"),
                pending_since=pending_since,
                pending_since_source=pending_since_source,
            )
            scheduler_pending_since.append(str(updated_job.get("pending_since") or pending_since))
            pending_reason = str(job_slurm.get("reason") or "").strip()
            if pending_reason:
                scheduler_pending_reasons[pending_reason] = scheduler_pending_reasons.get(pending_reason, 0) + 1
            counts["pending"] += 1
        elif job_scheduler_state == "running":
            write_job_state(
                run_id,
                job_id,
                submission_id=submission_id,
                job_state="running",
                scheduler_state="running",
                execution_state="running",
                slurm_state=job_slurm.get("state"),
                slurm_reason=job_slurm.get("reason"),
            )
            counts["running"] += 1
        elif job_scheduler_state == "cancelled":
            write_job_state(
                run_id,
                job_id,
                submission_id=submission_id,
                job_state="cancelled",
                scheduler_state="cancelled",
                execution_state="not_completed",
                slurm_state=job_slurm.get("state"),
            )
            counts["cancelled"] += 1
        elif job_scheduler_state in {"completed", "failed"}:
            grace = int((profile.download or {}).get("missing_output_grace_polls") or 5)
            observed = int(jstate.get("output_grace_polls") or 0) + 1
            if observed < grace:
                write_job_state(
                    run_id,
                    job_id,
                    submission_id=submission_id,
                    job_state="pending",
                    scheduler_state=job_scheduler_state,
                    execution_state="awaiting_output_marker",
                    output_grace_polls=observed,
                    slurm_state=job_slurm.get("state"),
                    slurm_reason=job_slurm.get("reason"),
                )
                counts["pending"] += 1
            else:
                write_job_state(
                    run_id,
                    job_id,
                    submission_id=submission_id,
                    job_state="missing_output",
                    scheduler_state=job_scheduler_state,
                    execution_state="output_missing",
                    transfer_state="not_ready",
                    output_grace_polls=observed,
                    slurm_state=job_slurm.get("state"),
                    slurm_reason=job_slurm.get("reason"),
                )
                counts["missing_output"] += 1
        else:
            # UNKNOWN scheduler state is not evidence of a failed execution.
            write_job_state(
                run_id,
                job_id,
                submission_id=submission_id,
                job_state="pending",
                scheduler_state="unknown",
                slurm_state=job_slurm.get("state"),
                slurm_reason=job_slurm.get("reason"),
            )
            counts["pending"] += 1

    terminal_count = sum(counts[name] for name in _TERMINAL_JOB_STATES)
    infrastructure_failures = counts["cancelled"] + counts["missing_output"] + counts["transfer_failed"]
    if job_ids and terminal_count == len(job_ids):
        submission_state = "failed" if infrastructure_failures else "completed"
    elif counts["downloading"] or counts["download_pending"]:
        submission_state = "downloading"
    elif counts["running"]:
        submission_state = "running"
    else:
        submission_state = "pending"

    all_terminal = bool(job_ids and terminal_count == len(job_ids))
    terminal_from_exit_marker = bool(exit_marker_job_ids and all_terminal)
    if parent_slurm_cache is not None:
        parent_scheduler_state = state_to_submission_state(parent_slurm_cache)
    else:
        parent_scheduler_state = str(state.get("scheduler_state") or "observed")

    terminal_scheduler_source: Optional[str] = None
    active_scheduler_states = {"submitted", "pending", "running"}
    if all_terminal and (
        parent_scheduler_state in active_scheduler_states
        or (terminal_from_exit_marker and parent_scheduler_state == "observed")
    ):
        # Job outcomes make an inherited/fresh active-looking scheduler value
        # obsolete. A genuinely terminal parent Slurm observation above remains
        # authoritative. Application failure alone still means the wrapper
        # allocation completed; cancellation/transfer failures retain their
        # infrastructure meaning.
        if counts["cancelled"]:
            parent_scheduler_state = "cancelled"
            terminal_scheduler_source = "terminal_job_outcomes"
        elif infrastructure_failures:
            parent_scheduler_state = "failed"
            terminal_scheduler_source = "terminal_job_outcomes"
        else:
            parent_scheduler_state = "completed"
            terminal_scheduler_source = "exit_marker" if terminal_from_exit_marker else "terminal_job_outcomes"
    submission_updates: dict[str, Any] = {
        "submission_state": submission_state,
        "scheduler_state": parent_scheduler_state,
        "job_counts": counts,
        # These fields describe only jobs authoritatively observed as Slurm
        # PENDING. Unknown scheduler state and output-marker grace remain
        # submission_state=pending but must not trigger queue advisories.
        "pending_job_count": len(scheduler_pending_since),
        "pending_since": min(scheduler_pending_since) if scheduler_pending_since else None,
        "pending_reasons": scheduler_pending_reasons,
        "downloading_job_ids": active_downloads,
        "download_active_count": len(active_downloads),
    }
    if parent_slurm_cache is not None:
        submission_updates["slurm_status"] = _slurm_status_snapshot(parent_slurm_cache)
    if terminal_scheduler_source is not None:
        snapshot = _slurm_status_snapshot(
            parent_slurm_cache if parent_slurm_cache is not None else state.get("slurm_status"),
            observed_at=state.get("updated_at"),
            superseded_by=terminal_scheduler_source,
        )
        submission_updates["scheduler_state_source"] = terminal_scheduler_source
        if snapshot is not None:
            submission_updates["slurm_status"] = snapshot
    # Cancellation may arrive while an SSH/scheduler inspection is in flight.
    # It is authoritative and must not be overwritten by this stale poll.
    latest = read_submission_state(run_id, submission_id)
    if str(latest.get("submission_state") or "") == "cancelled":
        for job_id in job_ids:
            current_job = read_job_state(run_id, job_id, submission_id)
            if str(current_job.get("job_state") or "") not in {"completed", "application_failed"}:
                write_job_state(
                    run_id,
                    job_id,
                    submission_id=submission_id,
                    job_state="cancelled",
                    scheduler_state="cancelled",
                    execution_state="not_completed",
                )
        append_submission_event(
            run_id,
            submission_id,
            {"event": "submission_poll_preserved_cancellation"},
        )
        return {
            "submission_state": "cancelled",
            "scheduler_state": "cancelled",
            "job_counts": counts,
            "all_terminal": True,
        }

    write_submission_state(run_id, submission_id, **submission_updates)
    append_submission_event(
        run_id,
        submission_id,
        {"event": "submission_inspected_once", "submission_state": submission_state, "job_counts": counts},
    )
    return {
        "submission_state": submission_state,
        "scheduler_state": parent_scheduler_state,
        "job_counts": counts,
        "all_terminal": all_terminal,
    }


def _attach_recovered_slurm(
    run_id: str,
    submission_id: str,
    mode: str,
    job_ids: list[str],
    recovered: str,
) -> dict[str, Any]:
    mappings: list[dict[str, Any]] = []
    for position, job_id in enumerate(job_ids, start=1):
        task_id = position if mode == "array" else None
        slurm_ref = f"{recovered}_{task_id}" if task_id else recovered
        current_job = read_job_state(run_id, job_id, submission_id)
        current_state = str(current_job.get("job_state") or "")
        next_state = "submitted" if current_state in {"created", "staged", "failed", "submit_uncertain"} else current_state
        write_job_state(
            run_id,
            job_id,
            submission_id=submission_id,
            job_state=next_state or "submitted",
            scheduler_state="submitted",
            slurm_job_id=recovered,
            slurm_ref=slurm_ref,
            slurm_array_task_id=task_id,
        )
        mapping = {"job_id": job_id, "slurm_ref": slurm_ref}
        if task_id:
            mapping["array_task_id"] = task_id
        mappings.append(mapping)
    write_submission_state(
        run_id,
        submission_id,
        submission_state="submitted",
        scheduler_state="submitted",
        slurm_job_id=recovered,
        jobs=mappings,
    )
    return read_submission_state(run_id, submission_id)


def _download_and_finalize_job(
    session: SshSession,
    profile: RemoteProfile,
    run_id: str,
    submission_id: str,
    job_id: str,
    exit_code: Optional[int],
) -> dict[str, Any]:
    """Download one immutable job using the monitor's existing SSH session."""

    previous = read_job_state(run_id, job_id, submission_id)
    attempt = int(previous.get("download_attempt") or 0) + 1
    scheduler_updates = _exit_marker_scheduler_updates(previous)
    write_job_state(
        run_id,
        job_id,
        submission_id=submission_id,
        job_state="downloading",
        execution_state="exited",
        transfer_state="downloading",
        exit_code=exit_code,
        download_attempt=attempt,
        download_started_at=time.time(),
        **scheduler_updates,
    )
    append_job_event(
        run_id,
        job_id,
        {"event": "download_started", "attempt": attempt, "exit_code": exit_code},
        submission_id=submission_id,
    )
    try:
        downloaded = download_remote_outputs(session, profile, run_id, submission_id, job_id)
        cleanup_manifest = None
        try:
            cleanup_manifest = cleanup_remote_junk(session, profile, run_id, submission_id, job_id)
        except Exception as cleanup_exc:
            append_job_event(
                run_id,
                job_id,
                {"event": "remote_cleanup_warning", "error_type": type(cleanup_exc).__name__, "error": str(cleanup_exc)},
                submission_id=submission_id,
            )
        facts = downloaded_remote_execution_facts(exit_code, job_dir(run_id, job_id, submission_id) / "downloaded")
        final_state = "completed" if facts.get("process_state") == "orca_terminated_normally" else "application_failed"
        receipt_relpath = job_relpath(submission_id, job_id, "execution_receipt.json")
        final = write_job_state(
            run_id,
            job_id,
            submission_id=submission_id,
            job_state=final_state,
            execution_state=facts.get("process_state"),
            transfer_state="downloaded",
            exit_code=exit_code,
            exit_observed=True,
            has_nonzero_exit_code=facts.get("has_nonzero_exit_code"),
            has_orca_error=facts.get("has_orca_error"),
            orca_terminated_normally=facts.get("orca_terminated_normally"),
            orca_error_termination=facts.get("orca_error_termination"),
            downloaded_output_count=len(downloaded),
            cleanup_manifest_relpath=job_relpath(submission_id, job_id, "cleanup_manifest.json") if cleanup_manifest else None,
            execution_receipt_relpath=receipt_relpath,
            download_finished_at=time.time(),
            **scheduler_updates,
        )
        write_execution_receipt(
            run_id,
            job_id,
            submission_id=submission_id,
            downloaded=downloaded,
        )
        append_job_event(
            run_id,
            job_id,
            {"event": "download_completed", "attempt": attempt, "job_state": final_state, "downloaded_output_count": len(downloaded)},
            submission_id=submission_id,
        )
        return final
    except Exception as exc:
        max_attempts = int((profile.download or {}).get("max_attempts") or 5)
        terminal = attempt >= max_attempts
        state = write_job_state(
            run_id,
            job_id,
            submission_id=submission_id,
            job_state="transfer_failed" if terminal else "download_pending",
            execution_state="exited",
            transfer_state="failed" if terminal else "retryable_error",
            exit_code=exit_code,
            last_error_type=type(exc).__name__,
            last_error=str(exc),
            download_finished_at=time.time(),
            **scheduler_updates,
        )
        append_job_event(
            run_id,
            job_id,
            {"event": "download_failed", "attempt": attempt, "terminal": terminal, "error_type": type(exc).__name__, "error": str(exc)},
            submission_id=submission_id,
        )
        return state


def _find_exit_file(session: SshSession, remote_root: str) -> Optional[Dict[str, str]]:
    output_dir = posixpath.join(remote_root, "generated_outputs")
    if not session.exists(output_dir):
        return None
    names = session.listdir(output_dir)
    for name in names:
        if name.endswith(".exit_code"):
            return {"name": name, "remote_path": posixpath.join(output_dir, name)}
    return None


def _read_exit_code(session: SshSession, remote_path: str) -> Optional[int]:
    _code, out, _err = session.exec("cat " + _q(session.remote_abspath(remote_path)) + " 2>/dev/null || true")
    try:
        return int(str(out).strip().split()[0])
    except Exception:
        return None


def download_remote_outputs(
    session: SshSession,
    profile: RemoteProfile,
    run_id: str,
    submission_id: str,
    job_id: str,
) -> list[dict[str, str]]:
    remote_root = remote_job_root(profile, run_id, submission_id, job_id)
    download_dir = job_dir(run_id, job_id, submission_id) / "downloaded"
    download_dir.mkdir(parents=True, exist_ok=True)
    state = read_job_state(run_id, job_id, submission_id)
    requested_retained = {
        str(item)
        for item in (state.get("retain_output_files") or [])
        if str(item)
    }
    names: list[tuple[str, str]] = []
    for subdir in [".", "generated_outputs"]:
        base = remote_root if subdir == "." else posixpath.join(remote_root, subdir)
        for name in session.listdir(base):
            if _should_download(name, profile, requested_retained):
                names.append((base, name))
    downloaded: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for base, name in names:
        key = (base, name)
        if key in seen:
            continue
        seen.add(key)
        remote_path = posixpath.join(base, name)
        local_path = download_dir / name
        session.get_file(remote_path, local_path)
        rel = job_relpath(submission_id, job_id, f"downloaded/{name}")
        is_retained = name in requested_retained
        record_remote_artifact(
            run_id,
            job_id,
            kind=_artifact_kind(name, retained=is_retained),
            relpath=rel,
            name=name,
            metadata={"retained_for_reuse": True} if is_retained else None,
        )
        downloaded.append({"name": name, "relpath": rel})
    retained_by_name: dict[str, dict[str, Any]] = {}
    for item in downloaded:
        name = str(item.get("name") or "")
        if name not in requested_retained:
            continue
        local_path = download_dir / name
        retained_by_name[name] = {
            "name": name,
            "relpath": str(item.get("relpath") or ""),
            "sha256": _sha256(local_path),
            "size_bytes": local_path.stat().st_size,
        }
    retained = [retained_by_name[name] for name in sorted(retained_by_name)]
    missing_retained = sorted(requested_retained - set(retained_by_name))
    manifest = {
        "submission_id": submission_id,
        "job_id": job_id,
        "downloaded": downloaded,
        "downloaded_count": len(downloaded),
        "requested_retained_output_files": sorted(requested_retained),
        "retained_output_artifacts": retained,
        "missing_retained_output_files": missing_retained,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    write_json(job_dir(run_id, job_id, submission_id) / "download_manifest.json", manifest)
    record_remote_artifact(
        run_id,
        job_id,
        kind="remote_download_manifest",
        relpath=job_relpath(submission_id, job_id, "download_manifest.json"),
        name="download_manifest.json",
    )
    write_job_state(
        run_id,
        job_id,
        submission_id=submission_id,
        retained_output_artifacts=retained,
        missing_retained_output_files=missing_retained,
    )
    return downloaded


def _artifact_kind(name: str, *, retained: bool = False) -> str:
    if retained:
        return "orca_retained_output"
    if name.endswith(".out"):
        return "orca_output"
    if name.endswith(".err"):
        return "orca_stderr"
    if name.endswith(".exit_code"):
        return "orca_exit_code"
    if name.endswith(".inp"):
        return "orca_input_copy"
    if name.endswith(".xyz"):
        return "xyz_geometry_copy"
    if name.casefold().endswith((".cube", ".cub")):
        return "orca_cube"
    return "remote_job_log"


def downloaded_remote_execution_facts(exit_code: Optional[int], download_dir: Optional[Path] = None) -> dict[str, Any]:
    out_text = ""
    if download_dir is not None:
        try:
            out_files = sorted(Path(download_dir).glob("*.out"))
            if out_files:
                out_text = out_files[0].read_text(encoding="utf-8", errors="replace")
        except Exception:
            out_text = ""
    normal = "ORCA TERMINATED NORMALLY" in out_text
    error_termination = any(
        marker in out_text
        for marker in [
            "ORCA finished by error termination",
            "ORCA TERMINATED ABNORMALLY",
            "aborting the run",
            "There are not enough slots available",
            "not enough slots available",
        ]
    )
    if normal:
        process_state = "orca_terminated_normally"
    elif exit_code is None:
        process_state = "exit_code_unreadable"
    elif exit_code != 0:
        process_state = "exited_nonzero"
    else:
        process_state = "orca_abnormal_termination"
    return {
        "process_state": process_state,
        "has_nonzero_exit_code": bool(exit_code not in (0, None)),
        "orca_terminated_normally": normal,
        "orca_error_termination": error_termination,
        "has_orca_error": bool(error_termination or not normal),
    }


def _should_download(
    name: str,
    profile: RemoteProfile,
    retained_names: Optional[set[str]] = None,
) -> bool:
    if name in (retained_names or set()):
        return True
    dl = profile.download or {}
    includes = dl.get("includes") or [
        "*.inp",
        "*.out",
        "*.err",
        "*.exit_code",
        "*.success",
        "*.failed",
        "*.started",
        "*.running",
        "job.log",
    ]
    excludes = dl.get("excludes") or []
    if any(fnmatch.fnmatch(name, pat) for pat in excludes):
        return False
    return any(fnmatch.fnmatch(name, pat) for pat in includes)


def _q(text: str) -> str:
    import shlex

    return shlex.quote(text)
