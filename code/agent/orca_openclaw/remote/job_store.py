from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, Optional

from orca_openclaw.core.json_io import read_json, update_json, write_json
from orca_openclaw.core.run_store import artifact_root, record_artifact


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def new_job_id(submission_id: str, position: int) -> str:
    """Create a short execution id tied to exactly one submission.

    Input hashes are deliberately not used as execution identities. Re-submitting
    identical input therefore creates a new immutable job and never overwrites a
    prior execution.
    """

    suffix = str(submission_id or "").removeprefix("sub_")[:12] or "unknown"
    return f"job_{suffix}_{max(1, int(position)):03d}"


def jobs_root(run_id: str, submission_id: str) -> Path:
    from orca_openclaw.remote.submission_store import submission_dir

    root = submission_dir(run_id, submission_id, create=True) / "jobs"
    root.mkdir(parents=True, exist_ok=True)
    return root


def resolve_submission_id(run_id: str, job_id: str) -> str:
    """Resolve a globally unique job id to its parent submission."""

    job_id = str(job_id or "").strip()
    if not job_id:
        return ""
    try:
        from orca_openclaw.remote.job_index import list_jobs

        for item in list_jobs(run_id=run_id, limit=5000):
            if str(item.get("job_id") or "") == job_id:
                sid = str(item.get("submission_id") or "")
                if sid:
                    return sid
    except Exception:
        pass
    root = artifact_root(run_id, create=False) / "remote" / "submissions"
    if root.exists():
        matches = list(root.glob(f"*/jobs/{job_id}/job_state.json"))
        if len(matches) == 1:
            return matches[0].parents[2].name
    return ""


def job_dir(run_id: str, job_id: str, submission_id: Optional[str] = None, *, create: bool = True) -> Path:
    sid = str(submission_id or "").strip() or resolve_submission_id(run_id, job_id)
    if not sid:
        if create:
            raise ValueError(f"submission_id is required for new remote job {job_id}")
        return artifact_root(run_id, create=False) / "remote" / "submissions" / "_missing" / "jobs" / str(job_id)
    path = (jobs_root(run_id, sid) if create else artifact_root(run_id, create=False) / "remote" / "submissions" / sid / "jobs") / str(job_id)
    if create:
        path.mkdir(parents=True, exist_ok=True)
    return path


def job_relpath(submission_id: str, job_id: str, name: str = "") -> str:
    base = f"remote/submissions/{submission_id}/jobs/{job_id}"
    return f"{base}/{name.lstrip('/')}" if name else base


def state_path(run_id: str, job_id: str, submission_id: Optional[str] = None, *, create: bool = False) -> Path:
    return job_dir(run_id, job_id, submission_id, create=create) / "job_state.json"


def event_path(run_id: str, job_id: str, submission_id: Optional[str] = None, *, create: bool = False) -> Path:
    return job_dir(run_id, job_id, submission_id, create=create) / "events.jsonl"


def append_job_event(run_id: str, job_id: str, event: Dict[str, Any], *, submission_id: Optional[str] = None) -> None:
    sid = str(submission_id or event.get("submission_id") or "").strip() or resolve_submission_id(run_id, job_id)
    p = event_path(run_id, job_id, sid, create=True)
    payload = dict(event)
    payload.setdefault("submission_id", sid)
    payload.setdefault("timestamp", now_iso())
    with p.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(payload, ensure_ascii=False) + "\n")


def read_job_state(run_id: str, job_id: str, submission_id: Optional[str] = None) -> Dict[str, Any]:
    sid = str(submission_id or "").strip() or resolve_submission_id(run_id, job_id)
    if sid:
        p = job_dir(run_id, job_id, sid, create=False) / "job_state.json"
        if p.exists():
            return read_json(p)
    return {"run_id": run_id, "submission_id": sid, "job_id": job_id, "job_state": "missing"}


def write_job_state(run_id: str, job_id: str, *, submission_id: Optional[str] = None, **updates: Any) -> Dict[str, Any]:
    sid = str(submission_id or updates.get("submission_id") or "").strip() or resolve_submission_id(run_id, job_id)
    if not sid:
        raise ValueError(f"submission_id is required when writing remote job state: {job_id}")
    path = state_path(run_id, job_id, sid, create=True)

    def mutate(value: Any) -> Dict[str, Any]:
        state = dict(value) if isinstance(value, dict) else {}
        state.update(updates)
        state["run_id"] = run_id
        state["submission_id"] = sid
        state["job_id"] = job_id
        state.setdefault("created_at", now_iso())
        state["updated_at"] = now_iso()
        return state

    state = update_json(path, mutate, default={})
    relpath = job_relpath(sid, job_id, "job_state.json")
    record_artifact(run_id, kind="remote_job_state", relpath=relpath, name="job_state.json")
    try:
        from orca_openclaw.remote.job_index import upsert_job

        upsert_job(state, job_state_relpath=f"outputs/runs/{run_id}/artifacts/{relpath}")
    except Exception:
        pass
    return state


def iter_job_states(run_id: str, submission_id: Optional[str] = None) -> list[dict[str, Any]]:
    root = artifact_root(run_id, create=False) / "remote" / "submissions"
    if not root.exists():
        return []
    pattern = f"{submission_id}/jobs/*/job_state.json" if submission_id else "*/jobs/*/job_state.json"
    items: list[dict[str, Any]] = []
    for p in sorted(root.glob(pattern)):
        try:
            items.append(read_json(p))
        except Exception:
            pass
    return sorted(items, key=lambda item: str(item.get("updated_at") or item.get("created_at") or ""))


def find_active_job(run_id: str, input_relpath: str, profile: str, input_hash: str) -> Optional[Dict[str, Any]]:
    from orca_openclaw.remote.job_index import ACTIVE_STATES

    for state in iter_job_states(run_id):
        if state.get("input_relpath") == input_relpath and state.get("profile") == profile and state.get("input_hash") == input_hash:
            if state.get("job_state") in ACTIVE_STATES:
                return state
    return None


def record_remote_artifact(
    run_id: str,
    job_id: str,
    *,
    kind: str,
    relpath: str,
    name: Optional[str] = None,
    metadata: Optional[Dict[str, Any]] = None,
) -> dict:
    return record_artifact(run_id, kind=kind, relpath=relpath, name=name, metadata=metadata)


def write_execution_receipt(
    run_id: str,
    job_id: str,
    *,
    submission_id: Optional[str] = None,
    downloaded: Optional[list[dict[str, Any]]] = None,
) -> Dict[str, Any]:
    sid = str(submission_id or "").strip() or resolve_submission_id(run_id, job_id)
    state = read_job_state(run_id, job_id, sid)
    downloaded_items = downloaded if downloaded is not None else _read_downloaded_items(run_id, sid, job_id)
    input_relpath = str(state.get("input_relpath") or "")
    bundle_input_filename = _bundle_input_filename(run_id, sid, job_id)
    expected_stem = Path(bundle_input_filename).stem if bundle_input_filename else ""
    primary_output = _select_primary_output_relpath(
        run_id,
        downloaded_items,
        expected_name=f"{expected_stem}.out" if expected_stem else None,
    )
    output_files = _classify_downloaded_outputs(downloaded_items, primary_output)
    sidecar_filenames = _bundle_sidecar_filenames(run_id, sid, job_id)
    primary_geometry = _select_primary_geometry_relpath(
        run_id,
        downloaded_items,
        primary_output_relpath=primary_output,
        sidecar_filenames=sidecar_filenames,
    )
    geometry_files = _classify_downloaded_geometries(
        downloaded_items,
        primary_geometry_relpath=primary_geometry,
        sidecar_filenames=sidecar_filenames,
    )
    receipt: Dict[str, Any] = {
        "submission_id": sid,
        "job_id": job_id,
        "input_relpath": input_relpath,
        "job_state": state.get("job_state"),
        "scheduler_state": state.get("scheduler_state") or state.get("slurm_state"),
        "execution_state": state.get("execution_state") or state.get("process_state"),
        "transfer_state": state.get("transfer_state"),
        "exit_code": state.get("exit_code"),
        "orca_terminated_normally": state.get("orca_terminated_normally"),
        "downloaded_files": downloaded_items,
        "output_files": output_files,
        "geometry_files": geometry_files,
        "primary_output_relpath": primary_output,
        "primary_geometry_relpath": primary_geometry,
        "primary_error_relpath": (_find_downloaded_relpath(downloaded_items, f"{expected_stem}.err") if expected_stem else None) or _first_with_suffix(downloaded_items, ".err"),
        "primary_exit_code_relpath": (_find_downloaded_relpath(downloaded_items, f"{expected_stem}.exit_code") if expected_stem else None) or _first_with_suffix(downloaded_items, ".exit_code"),
        "scheduler_log_relpath": _find_downloaded_relpath(downloaded_items, "job.log"),
        "retained_output_artifacts": state.get("retained_output_artifacts"),
        "missing_retained_output_files": state.get("missing_retained_output_files"),
        "created_at": now_iso(),
    }
    receipt = {k: v for k, v in receipt.items() if v not in (None, "", [])}
    relpath = job_relpath(sid, job_id, "execution_receipt.json")
    write_json(job_dir(run_id, job_id, sid) / "execution_receipt.json", receipt)
    record_artifact(run_id, kind="remote_execution_receipt", relpath=relpath, name="execution_receipt.json")
    if primary_geometry:
        record_artifact(
            run_id,
            kind="orca_result_geometry",
            relpath=primary_geometry,
            name=Path(primary_geometry).name,
            metadata={
                "submission_id": sid,
                "job_id": job_id,
                "input_relpath": input_relpath,
                "role": "primary_geometry",
            },
        )
    return receipt


def _read_downloaded_items(run_id: str, submission_id: str, job_id: str) -> list[dict[str, Any]]:
    path = job_dir(run_id, job_id, submission_id, create=False) / "download_manifest.json"
    if not path.exists():
        return []
    try:
        data = read_json(path)
        items = data.get("downloaded") or []
        return items if isinstance(items, list) else []
    except Exception:
        return []


def _find_downloaded_relpath(items: list[dict[str, Any]], name: str) -> Optional[str]:
    for item in items:
        if item.get("name") == name:
            return str(item.get("relpath") or "")
    return None


def _first_with_suffix(items: list[dict[str, Any]], suffix: str) -> Optional[str]:
    for item in items:
        name = str(item.get("name") or "")
        if name.endswith(suffix):
            return str(item.get("relpath") or "")
    return None


def _bundle_input_filename(run_id: str, submission_id: str, job_id: str) -> str:
    path = job_dir(run_id, job_id, submission_id, create=False) / "remote_bundle_manifest.json"
    if path.is_file():
        try:
            data = read_json(path)
            return str(data.get("input_filename") or "")
        except Exception:
            pass
    submission_manifest = artifact_root(run_id, create=False) / "remote" / "submissions" / submission_id / "submission_manifest.json"
    if submission_manifest.is_file():
        try:
            data = read_json(submission_manifest)
            for item in data.get("jobs") or []:
                if isinstance(item, dict) and str(item.get("job_id") or "") == job_id:
                    return str(item.get("input_filename") or "")
        except Exception:
            pass
    return ""


def _bundle_sidecar_filenames(run_id: str, submission_id: str, job_id: str) -> set[str]:
    path = job_dir(run_id, job_id, submission_id, create=False) / "remote_bundle_manifest.json"
    if path.is_file():
        try:
            data = read_json(path)
            return {str(item) for item in (data.get("sidecar_filenames") or []) if str(item)}
        except Exception:
            return set()
    return set()


def _select_primary_geometry_relpath(
    run_id: str,
    items: list[dict[str, Any]],
    *,
    primary_output_relpath: Optional[str],
    sidecar_filenames: set[str],
) -> Optional[str]:
    output_stem = Path(primary_output_relpath).stem if primary_output_relpath else ""
    root = artifact_root(run_id, create=False)
    scored: list[tuple[int, str]] = []
    for item in items:
        name = str(item.get("name") or "")
        relpath = str(item.get("relpath") or "")
        if not name.casefold().endswith(".xyz") or not relpath:
            continue
        score = 0
        if name in sidecar_filenames:
            score -= 200
        if output_stem and Path(name).stem.casefold() == output_stem.casefold():
            score += 150
        if name.casefold() == "orca.xyz":
            score += 100
        if any(token in name.casefold() for token in ("_trj", ".trj", "trajectory", "scan")):
            score -= 60
        path = root / relpath
        if path.is_file():
            try:
                first = path.read_text(encoding="utf-8", errors="replace").splitlines()[0].strip()
                if int(first) > 0:
                    score += 20
            except Exception:
                score -= 100
        scored.append((score, relpath))
    if not scored:
        return None
    best_score = max(score for score, _ in scored)
    best = [relpath for score, relpath in scored if score == best_score and score > 0]
    return best[0] if len(best) == 1 else None


def _classify_downloaded_geometries(
    items: list[dict[str, Any]],
    *,
    primary_geometry_relpath: Optional[str],
    sidecar_filenames: set[str],
) -> list[dict[str, str]]:
    geometries: list[dict[str, str]] = []
    for item in items:
        name = str(item.get("name") or "")
        relpath = str(item.get("relpath") or "")
        if not name.casefold().endswith(".xyz") or not relpath:
            continue
        if relpath == primary_geometry_relpath:
            role = "primary_result_geometry"
        elif name in sidecar_filenames:
            role = "input_sidecar_geometry"
        elif any(token in name.casefold() for token in ("_trj", ".trj", "trajectory")):
            role = "trajectory_geometry"
        else:
            role = "auxiliary_geometry"
        geometries.append({"name": name, "relpath": relpath, "role": role})
    return geometries


def _select_primary_output_relpath(
    run_id: str,
    items: list[dict[str, Any]],
    *,
    expected_name: str | None,
) -> Optional[str]:
    candidates = [item for item in items if str(item.get("name") or "").casefold().endswith(".out")]
    if expected_name:
        exact = [item for item in candidates if str(item.get("name") or "") == expected_name]
        if len(exact) == 1:
            return str(exact[0].get("relpath") or "") or None
    scored: list[tuple[int, str]] = []
    root = artifact_root(run_id, create=False)
    for item in candidates:
        name = str(item.get("name") or "")
        relpath = str(item.get("relpath") or "")
        score = 0
        if expected_name and name.casefold() == expected_name.casefold():
            score += 100
        if ".smd." in name.casefold():
            score -= 25
        path = root / relpath if relpath else Path()
        if relpath and path.is_file():
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except Exception:
                text = ""
            upper = text.upper()
            if "ORCA TERMINATED NORMALLY" in upper:
                score += 80
            elif "ORCA FINISHED BY ERROR TERMINATION" in upper or "ORCA TERMINATED ABNORMALLY" in upper:
                score += 60
            if "PROGRAM VERSION" in upper or "O   R   C   A" in upper:
                score += 20
        scored.append((score, relpath))
    if not scored:
        return None
    best_score = max(score for score, _ in scored)
    best = [relpath for score, relpath in scored if score == best_score and relpath]
    return best[0] if len(best) == 1 else None


def _classify_downloaded_outputs(
    items: list[dict[str, Any]],
    primary_output_relpath: Optional[str],
) -> list[dict[str, str]]:
    outputs: list[dict[str, str]] = []
    for item in items:
        name = str(item.get("name") or "")
        relpath = str(item.get("relpath") or "")
        if not name.casefold().endswith(".out") or not relpath:
            continue
        outputs.append(
            {
                "name": name,
                "relpath": relpath,
                "role": "primary_orca_output" if relpath == primary_output_relpath else "auxiliary_orca_output",
            }
        )
    return outputs
