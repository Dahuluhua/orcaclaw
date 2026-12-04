from __future__ import annotations

from typing import Any, Dict, List, Optional

from orca_openclaw.core.json_io import read_json
from orca_openclaw.core.paths import runs_root

ACTIVE_STATES = {"created", "uploading", "staged", "submitting", "submit_uncertain", "submitted", "pending", "running", "download_pending", "downloading"}
TERMINAL_STATES = {"completed", "application_failed", "failed", "timeout", "cancelled", "missing_output", "transfer_failed"}


def _derived_jobs() -> list[dict[str, Any]]:
    """Build the cross-run view from run-owned immutable job state files.

    The index is deliberately derived rather than persisted under
    outputs/remote_jobs. Each job's source of truth remains inside its run.
    """

    items: list[dict[str, Any]] = []
    root = runs_root()
    for path in root.glob("*/artifacts/remote/submissions/*/jobs/*/job_state.json"):
        try:
            state = read_json(path)
        except Exception:
            continue
        if not isinstance(state, dict):
            continue
        run_id = str(state.get("run_id") or path.parents[6].name)
        job_id = str(state.get("job_id") or path.parent.name)
        submission_id = str(state.get("submission_id") or path.parents[2].name)
        if not run_id or not job_id:
            continue
        compact = {
            "run_id": run_id,
            "job_id": job_id,
            "profile": state.get("profile"),
            "input_relpath": state.get("input_relpath"),
            "input_hash": state.get("input_hash"),
            "state": state.get("job_state") or state.get("state"),
            "submission_id": submission_id,
            "submission_mode": state.get("submission_mode"),
            "slurm_job_id": state.get("slurm_job_id"),
            "slurm_ref": state.get("slurm_ref"),
            "scheduler_state": state.get("scheduler_state"),
            "execution_state": state.get("execution_state"),
            "transfer_state": state.get("transfer_state"),
            "created_at": state.get("created_at"),
            "updated_at": state.get("updated_at"),
            "parsed": state.get("parsed") if state.get("parsed") is not None else None,
            "job_state_relpath": str(path.relative_to(root.parent.parent)) if path.is_absolute() else str(path),
        }
        items.append({k: v for k, v in compact.items() if v not in (None, "")})
    return sorted(items, key=lambda x: str(x.get("updated_at") or x.get("created_at") or ""), reverse=True)


def read_index() -> Dict[str, Any]:
    return {"jobs": _derived_jobs()}


def write_index(data: Dict[str, Any]) -> None:
    # Compatibility no-op. The cross-run index is derived from run-owned files.
    return None


def append_index_event(event: Dict[str, Any]) -> None:
    # Job events are already persisted in each run/job directory.
    return None


def upsert_job(job: Dict[str, Any], *, job_state_relpath: Optional[str] = None) -> Dict[str, Any]:
    """Compatibility return helper; write_job_state is the only persistence path."""
    compact = {
        "run_id": job.get("run_id"),
        "job_id": job.get("job_id"),
        "profile": job.get("profile"),
        "input_relpath": job.get("input_relpath"),
        "input_hash": job.get("input_hash"),
        "state": job.get("job_state") or job.get("state"),
        "submission_id": job.get("submission_id"),
        "submission_mode": job.get("submission_mode"),
        "slurm_job_id": job.get("slurm_job_id"),
        "slurm_ref": job.get("slurm_ref"),
        "scheduler_state": job.get("scheduler_state"),
        "execution_state": job.get("execution_state"),
        "transfer_state": job.get("transfer_state"),
        "created_at": job.get("created_at"),
        "updated_at": job.get("updated_at"),
        "job_state_relpath": job_state_relpath or job.get("job_state_relpath"),
    }
    if job.get("parsed") is not None:
        compact["parsed"] = bool(job.get("parsed"))
    return {k: v for k, v in compact.items() if v not in (None, "")}


def list_jobs(*, run_id: Optional[str] = None, profile: Optional[str] = None, state: Optional[str] = None, limit: int = 20) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for item in _derived_jobs():
        if run_id and item.get("run_id") != run_id:
            continue
        if profile and item.get("profile") != profile:
            continue
        if state and item.get("state") != state:
            continue
        out.append(dict(item))
        if len(out) >= max(1, int(limit or 20)):
            break
    return out


def find_active_duplicate(run_id: str, input_relpath: str, profile: str, input_hash: str) -> Optional[Dict[str, Any]]:
    for item in list_jobs(run_id=run_id, profile=profile, limit=5000):
        if item.get("input_relpath") == input_relpath and item.get("input_hash") == input_hash and item.get("state") in ACTIVE_STATES:
            return dict(item)
    return None


def resumable_jobs(*, run_id: Optional[str] = None, profile: Optional[str] = None, limit: int = 100) -> List[Dict[str, Any]]:
    return [item for item in list_jobs(run_id=run_id, profile=profile, limit=limit) if item.get("state") in ACTIVE_STATES]
