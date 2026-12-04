from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Dict, Optional

from orca_openclaw.core.json_io import json_file_lock
from orca_openclaw.core.run_store import artifact_root, safe_artifact_relpath, write_registered_artifact_json
from orca_openclaw.remote.bundle import prepare_remote_bundle
from orca_openclaw.remote.config import get_profile, list_profiles
from orca_openclaw.remote.job_index import ACTIVE_STATES, TERMINAL_STATES, find_active_duplicate, list_jobs, resumable_jobs
from orca_openclaw.remote.job_monitor import poll_submission_once
from orca_openclaw.remote.job_runner import upload_bundle
from orca_openclaw.remote.job_store import (
    append_job_event,
    find_active_job,
    iter_job_states,
    new_job_id,
    read_job_state,
    write_execution_receipt,
    write_job_state,
)
from orca_openclaw.remote.resource_probe import probe_resource_capacity
from orca_openclaw.remote.resources import apply_orca_resource_policy, resolve_job_resources
from orca_openclaw.remote.session_pool import get_session, session_snapshot
from orca_openclaw.remote.slurm_status import cancel_slurm_job
from orca_openclaw.remote.submission_runner import SubmissionOutcomeUnknown, SUPPORTED_MODES, submit_slurm_submission, validate_slurm_options
from orca_openclaw.remote.submission_store import (
    append_submission_event,
    iter_submission_states,
    read_submission_state,
    submission_hash,
    submissions_root,
    write_submission_state,
)
from orca_openclaw.remote.workflow_state import inspect_workflow_state


def inspect_remote_service(profile: str = "default", config_path: Optional[str] = None) -> Dict[str, Any]:
    try:
        p = get_profile(profile, config_path=config_path)
        active_jobs = resumable_jobs(profile=profile, limit=200)
        return {
            "status": "configured" if p.absolute_ssh_config_path.exists() else "missing_ssh_config",
            "profile": profile,
            "profiles": list_profiles(config_path),
            "session_pool": session_snapshot(),
            "active_job_count": len(active_jobs),
            "configured_default_resources": resolve_job_resources(p),
            "submission_modes": sorted(SUPPORTED_MODES),
        }
    except Exception as exc:
        return {"status": "failed", "error_type": type(exc).__name__, "error": str(exc)}


def probe_remote_resources(profile: str = "default", config_path: Optional[str] = None) -> Dict[str, Any]:
    try:
        return probe_resource_capacity(get_profile(profile, config_path=config_path))
    except Exception as exc:
        try:
            p = get_profile(profile, config_path=config_path)
            fallback = resolve_job_resources(p)
            partition = str((p.scheduler or {}).get("partition") or "") or None
        except Exception:
            fallback = {"nprocs": 1, "scheduler_cores": 1, "maxcore_mb": 3000}
            partition = None
        return {
            "status": "observed",
            "summary": (
                "Remote resource probe was incomplete; configured defaults are the "
                "planning baseline, not evidence that a larger request is needed."
            ),
            "remote_resources": {
                "profile": profile,
                "partition": partition,
                "configured_default_resources": fallback,
                "submission_modes": ["single", "array", "pack"],
                "probe_error": {"type": type(exc).__name__, "message": str(exc)[-500:]},
            },
        }


_TERMINAL_SUBMISSION_STATES = {"completed", "failed", "cancelled"}
_REMOTE_POLLABLE_SUBMISSION_STATES = {"submit_uncertain", "submitted", "pending", "running", "downloading"}
_MAX_EXPLICIT_SIDECARS = 8
_RESERVED_BUNDLE_NAMES = {"ORCA.inp", "run_orca_loop.sh", "remote_env.sh"}
_ORBITAL_RESTART_SUFFIXES = {".gbw", ".nat", ".qro", ".uno", ".unso"}
_MOINP_FILENAME_RE = re.compile(
    r"^\s*%moinp\s+(?:\"(?P<double>[^\"]+)\"|'(?P<single>[^']+)'|(?P<bare>\S+))",
    re.IGNORECASE | re.MULTILINE,
)


def _safe_basename(value: Any, *, field: str) -> str:
    name = str(value or "").strip()
    if (
        not name
        or name in {".", ".."}
        or Path(name).name != name
        or any(char in name for char in "*?[]\x00")
        or len(name) > 180
    ):
        raise ValueError(f"{field} must be a safe exact filename, not a path or glob: {name!r}")
    return name


def _normalize_retain_output_files(values: Optional[list[str]]) -> list[str]:
    items = list(values or [])
    if len(items) > _MAX_EXPLICIT_SIDECARS:
        raise ValueError(f"retain_output_files accepts at most {_MAX_EXPLICIT_SIDECARS} filenames.")
    normalized: list[str] = []
    for value in items:
        name = _safe_basename(value, field="retain_output_files item")
        if name not in normalized:
            normalized.append(name)
    return normalized


def _normalize_input_sidecars(
    run_id: str,
    values: Optional[list[dict[str, Any]]],
) -> list[dict[str, str]]:
    items = list(values or [])
    if len(items) > _MAX_EXPLICIT_SIDECARS:
        raise ValueError(f"input_sidecars accepts at most {_MAX_EXPLICIT_SIDECARS} artifacts.")
    root = artifact_root(run_id, create=False)
    normalized: list[dict[str, str]] = []
    used_names = set(_RESERVED_BUNDLE_NAMES)
    for value in items:
        if not isinstance(value, dict):
            raise ValueError("Each input_sidecars item must contain relpath and optional filename.")
        unexpected = sorted(str(key) for key in value if key not in {"relpath", "filename"})
        if unexpected:
            hint = " Use 'filename', not 'name', for the consumer bundle basename." if "name" in unexpected else ""
            raise ValueError(
                "Unknown input_sidecars field(s): " + ", ".join(unexpected) + "." + hint
            )
        relpath = safe_artifact_relpath(str(value.get("relpath") or ""), default_dir="")
        source = root / relpath
        if not source.is_file():
            raise FileNotFoundError(f"Input sidecar artifact not found: {relpath}")
        filename = _safe_basename(
            value.get("filename") or source.name,
            field="input_sidecars filename",
        )
        if filename in used_names:
            raise ValueError(f"Duplicate or reserved input_sidecars filename: {filename}")
        used_names.add(filename)
        normalized.append({"relpath": relpath, "filename": filename})
    return normalized


def _input_sidecar_usage(
    run_id: str,
    input_relpaths: list[str],
    sidecars: list[dict[str, str]],
) -> list[dict[str, Any]]:
    """Expose whether staged files are actually referenced by each ORCA input.

    Staging a restart orbital file does not make ORCA consume it.  This check
    reports the literal input relationship without rejecting calculations that
    intentionally carry some other auxiliary sidecar.
    """

    if not sidecars:
        return []
    root = artifact_root(run_id, create=False)
    observations: list[dict[str, Any]] = []
    for input_relpath in input_relpaths:
        text = (root / input_relpath).read_text(encoding="utf-8", errors="replace")
        route_keywords = {
            token.casefold()
            for line in text.splitlines()
            if line.lstrip().startswith("!")
            for token in line.lstrip()[1:].split()
        }
        moinp_filenames: list[str] = []
        for match in _MOINP_FILENAME_RE.finditer(text):
            filename = next(
                (value for value in match.groupdict().values() if value is not None),
                "",
            )
            if filename:
                moinp_filenames.append(Path(filename).name)

        rows: list[dict[str, Any]] = []
        warnings: list[str] = []
        for sidecar in sidecars:
            filename = str(sidecar["filename"])
            orbital_restart = Path(filename).suffix.casefold() in _ORBITAL_RESTART_SUFFIXES
            referenced_by_filename = filename.casefold() in text.casefold()
            row: dict[str, Any] = {
                "filename": filename,
                "referenced_by_filename": referenced_by_filename,
                "orbital_restart_file": orbital_restart,
            }
            if orbital_restart:
                matching_moinp = filename.casefold() in {
                    item.casefold() for item in moinp_filenames
                }
                moread = "moread" in route_keywords
                row.update(
                    {
                        "moread_keyword_present": moread,
                        "matching_moinp_present": matching_moinp,
                        "orbital_reuse_declared": moread and matching_moinp,
                    }
                )
                if not row["orbital_reuse_declared"]:
                    warnings.append(
                        f"{filename} is staged but orbital reuse is not declared by both "
                        "MOREAD and a matching %moinp filename."
                    )
            rows.append(row)
        observations.append(
            {
                "input_relpath": input_relpath,
                "sidecars": rows,
                **({"warnings": warnings} if warnings else {}),
            }
        )
    return observations


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _materialized_input_sidecars(
    run_id: str,
    sidecars: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    root = artifact_root(run_id, create=False)
    materialized: list[dict[str, Any]] = []
    for item in sidecars:
        relpath = safe_artifact_relpath(str(item.get("relpath") or ""), default_dir="")
        source = root / relpath
        if not source.is_file():
            raise FileNotFoundError(f"Input sidecar artifact not found: {relpath}")
        materialized.append(
            {
                "relpath": relpath,
                "filename": _safe_basename(
                    item.get("filename") or source.name,
                    field="input_sidecars filename",
                ),
                "sha256": _sha256(source),
                "size_bytes": source.stat().st_size,
            }
        )
    return materialized


def _request_key(
    *,
    run_id: str,
    mode: str,
    profile: str,
    config_path: Optional[str],
    input_relpaths: list[str],
    resources: dict[str, Any],
    slurm: Optional[Dict[str, Any]],
    array: Optional[Dict[str, Any]],
    pack: Optional[Dict[str, Any]],
    retain_output_files: list[str],
    input_sidecars: list[dict[str, str]],
) -> str:
    """Stable internal key for an active logical submit request.

    The key is intentionally based only on the normalized Tool arguments.  It
    is used to fold an immediate retry while an equivalent submission is still
    active; the model never has to provide or remember it.  Input contents are
    validated and hashed by the detached worker so the Tool path stays fast on
    slow or network-backed run directories.
    """

    payload = {
        "run_id": run_id,
        "mode": mode,
        "profile": profile,
        "config_path": str(config_path or ""),
        "input_relpaths": list(input_relpaths),
        "resources": resources,
        "slurm": dict(slurm or {}),
        "array": dict(array or {}),
        "pack": dict(pack or {}),
        "retain_output_files": retain_output_files,
        "input_sidecars": input_sidecars,
    }
    encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha1(encoded.encode("utf-8", errors="replace")).hexdigest()


def _submission_jobs(run_id: str, submission: Dict[str, Any]) -> list[dict[str, Any]]:
    """Read materialized job states, or synthesize pre-worker placeholders.

    Reservation deliberately writes only one submission JSON.  Until the
    detached worker materializes each job, inspect/result rendering still needs
    stable job ids and input names without forcing the Tool to perform dozens of
    fsync-heavy writes.
    """

    submission_id = str(submission.get("submission_id") or "")
    blueprints = {
        str(item.get("job_id") or ""): item
        for item in (submission.get("jobs") or [])
        if isinstance(item, dict) and str(item.get("job_id") or "")
    }
    rows: list[dict[str, Any]] = []
    for job_id in submission.get("job_ids") or []:
        jid = str(job_id or "")
        if not jid:
            continue
        state = read_job_state(run_id, jid, submission_id)
        if str(state.get("job_state") or "") != "missing":
            rows.append(state)
            continue
        item = blueprints.get(jid) or {}
        submission_state = str(submission.get("submission_state") or "created")
        rows.append(
            {
                "run_id": run_id,
                "submission_id": submission_id,
                "job_id": jid,
                "job_state": "cancelled" if submission_state == "cancelled" else "created",
                "scheduler_state": "cancelled" if submission_state == "cancelled" else "not_submitted",
                "execution_state": "not_started",
                "transfer_state": "not_ready",
                "profile": submission.get("profile"),
                "input_relpath": item.get("input_relpath"),
                "resources": submission.get("resources"),
                "retain_output_files": submission.get("retain_output_files") or [],
                "input_sidecars": submission.get("input_sidecars") or [],
                "input_sidecar_usage": next(
                    (
                        usage
                        for usage in (submission.get("input_sidecar_usage") or [])
                        if isinstance(usage, dict)
                        and usage.get("input_relpath") == item.get("input_relpath")
                    ),
                    {},
                ),
            }
        )
    return rows


def _job_counts_from_states(jobs: list[dict[str, Any]]) -> dict[str, int]:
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
    for job in jobs:
        state = str(job.get("job_state") or "")
        if state in counts:
            counts[state] += 1
        elif state in ACTIVE_STATES:
            counts["pending"] += 1
        elif state:
            counts[state] = counts.get(state, 0) + 1
    return counts


def _refresh_cancelled_submission_counts(run_id: str, submission_id: str) -> Dict[str, Any]:
    submission = read_submission_state(run_id, submission_id)
    counts = _job_counts_from_states(_submission_jobs(run_id, submission))
    if submission.get("job_counts") == counts:
        return submission
    return write_submission_state(run_id, submission_id, job_counts=counts)


def _materialize_reserved_jobs(
    run_id: str,
    submission_id: str,
    submission: Dict[str, Any],
    *,
    profile: str,
    resources: Dict[str, Any],
) -> list[dict[str, Any]]:
    """Create per-job durable state inside the detached worker.

    This is restart-safe: already materialized jobs are reused, while missing
    job files are created from the compact blueprints stored in the submission.
    """

    blueprints = {
        str(item.get("job_id") or ""): item
        for item in (submission.get("jobs") or [])
        if isinstance(item, dict) and str(item.get("job_id") or "")
    }
    input_sidecars = _materialized_input_sidecars(
        run_id,
        [item for item in (submission.get("input_sidecars") or []) if isinstance(item, dict)],
    )
    retain_output_files = _normalize_retain_output_files(
        submission.get("retain_output_files")
        if isinstance(submission.get("retain_output_files"), list)
        else []
    )
    jobs: list[dict[str, Any]] = []
    for position, job_id in enumerate(submission.get("job_ids") or [], start=1):
        jid = str(job_id or "")
        if not jid:
            continue
        existing = read_job_state(run_id, jid, submission_id)
        if str(existing.get("job_state") or "") != "missing":
            jobs.append(existing)
            continue
        blueprint = blueprints.get(jid) or {}
        input_relpath = str(blueprint.get("input_relpath") or "")
        if not input_relpath:
            raise ValueError(f"Reserved remote job {jid} has no input_relpath")
        input_path = artifact_root(run_id, create=False) / input_relpath
        if not input_path.exists():
            raise FileNotFoundError(f"ORCA input artifact is missing: {input_relpath}")
        input_text = input_path.read_text(encoding="utf-8", errors="replace")
        effective_input_text, resource_application = apply_orca_resource_policy(input_text, resources)
        input_hash = hashlib.sha1(effective_input_text.encode("utf-8", errors="replace")).hexdigest()[:12]
        state = write_job_state(
            run_id,
            jid,
            submission_id=submission_id,
            job_state="created",
            scheduler_state="not_submitted",
            execution_state="not_started",
            transfer_state="not_ready",
            profile=profile,
            input_relpath=input_relpath,
            input_hash=input_hash,
            resources=resources,
            resource_policy_applied=bool((resource_application or {}).get("changed")),
            retain_output_files=retain_output_files,
            input_sidecars=input_sidecars,
            input_sidecar_usage=next(
                (
                    item
                    for item in (submission.get("input_sidecar_usage") or [])
                    if isinstance(item, dict)
                    and item.get("input_relpath") == input_relpath
                ),
                {},
            ),
        )
        append_job_event(
            run_id,
            jid,
            {"event": "remote_job_created", "input_relpath": input_relpath, "profile": profile},
            submission_id=submission_id,
        )
        jobs.append(state)
    return jobs


def _cancelled_submission(run_id: str, submission_id: str) -> bool:
    return str(read_submission_state(run_id, submission_id).get("submission_state") or "") == "cancelled"


def submit_remote_jobs(
    run_id: str,
    input_relpaths: list[str],
    mode: str = "single",
    profile: str = "default",
    wait_seconds: float = 0,
    config_path: Optional[str] = None,
    resources: Optional[Dict[str, Any]] = None,
    slurm: Optional[Dict[str, Any]] = None,
    array: Optional[Dict[str, Any]] = None,
    pack: Optional[Dict[str, Any]] = None,
    retain_output_files: Optional[list[str]] = None,
    input_sidecars: Optional[list[dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Reserve one durable remote submission without doing remote I/O.

    SSH, upload, sbatch, polling, download and parsing are owned by the detached
    background worker.  This function is deliberately limited to local
    validation and durable state creation so the MCP Tool can return its
    background envelope quickly.
    """

    p = get_profile(profile, config_path=config_path)
    mode = _clean_mode(mode)
    if mode not in SUPPORTED_MODES:
        return {"status": "blocked", "summary": f"Unsupported submission mode: {mode}. Use single, array, or pack."}
    clean_inputs = [safe_artifact_relpath(x, default_dir="") for x in (input_relpaths or [])]
    if not clean_inputs:
        return {"status": "missing_input", "summary": "No ORCA input artifacts were provided."}
    if mode == "single" and len(clean_inputs) != 1:
        return {"status": "blocked", "summary": "single mode accepts exactly one ORCA input artifact."}
    try:
        normalized_retain = _normalize_retain_output_files(retain_output_files)
        normalized_sidecars = _normalize_input_sidecars(run_id, input_sidecars)
    except FileNotFoundError as exc:
        return {"status": "missing_input", "summary": str(exc)}
    except ValueError as exc:
        return {"status": "blocked", "summary": str(exc)}
    slurm_error = validate_slurm_options(slurm)
    if slurm_error:
        return {"status": "blocked", "summary": slurm_error}

    resource_payload = dict(resources or {})
    effective_resources = resolve_job_resources(
        p,
        nprocs=resource_payload.get("nprocs"),
        scheduler_cores=resource_payload.get("scheduler_cores"),
        maxcore_mb=resource_payload.get("maxcore_mb"),
    )
    if resource_payload.get("mem_mb") is not None:
        effective_resources["mem_mb"] = int(resource_payload.get("mem_mb"))
    validation = _validate_resource_contract(effective_resources, mode=mode)
    if validation:
        return {"status": "blocked", "summary": validation}

    # The Tool path checks existence and the small input/sidecar reference
    # relationship. Resource rewriting and hashing remain worker-owned.
    missing = [
        clean_input
        for clean_input in clean_inputs
        if not (artifact_root(run_id, create=False) / clean_input).is_file()
    ]
    if missing:
        return {"status": "missing_input", "summary": "Some ORCA input artifacts were missing.", "missing_inputs": missing}

    sidecar_usage = _input_sidecar_usage(run_id, clean_inputs, normalized_sidecars)
    sidecar_warning_count = sum(
        len(item.get("warnings") or []) for item in sidecar_usage
    )

    request_key = _request_key(
        run_id=run_id,
        mode=mode,
        profile=profile,
        config_path=config_path,
        input_relpaths=clean_inputs,
        resources=effective_resources,
        slurm=slurm,
        array=array,
        pack=pack,
        retain_output_files=normalized_retain,
        input_sidecars=normalized_sidecars,
    )

    # This lock protects only the short local reservation section.  Detached
    # workers upload and submit concurrently after it is released.
    reservation_guard = submissions_root(run_id, create=True) / "_submit_reservation.json"
    with json_file_lock(reservation_guard):
        for existing_submission in reversed(iter_submission_states(run_id)):
            if str(existing_submission.get("request_key") or "") != request_key:
                continue
            if str(existing_submission.get("submission_state") or "") in _TERMINAL_SUBMISSION_STATES:
                continue
            jobs = _submission_jobs(run_id, existing_submission)
            return {
                "status": "observed",
                "summary": "The same remote submission is already active; reusing its background task.",
                "submission": existing_submission,
                "jobs": jobs,
                "reused": True,
            }

        submission_id = submission_hash(run_id, mode, clean_inputs, profile)
        jobs = [
            {
                "job_id": new_job_id(submission_id, index),
                "input_relpath": clean_input,
                "job_state": "created",
                "scheduler_state": "not_submitted",
                "execution_state": "not_started",
                "transfer_state": "not_ready",
                "profile": profile,
                "resources": effective_resources,
                "retain_output_files": normalized_retain,
                "input_sidecars": normalized_sidecars,
                "input_sidecar_usage": next(
                    (
                        item
                        for item in sidecar_usage
                        if item.get("input_relpath") == clean_input
                    ),
                    {},
                ),
            }
            for index, clean_input in enumerate(clean_inputs, start=1)
        ]

        submission = write_submission_state(
            run_id,
            submission_id,
            submission_state="created",
            scheduler_state="not_submitted",
            profile=profile,
            mode=mode,
            request_key=request_key,
            job_ids=[j["job_id"] for j in jobs],
            jobs=[{"job_id": j["job_id"], "input_relpath": j["input_relpath"]} for j in jobs],
            resources=effective_resources,
            retain_output_files=normalized_retain,
            input_sidecars=normalized_sidecars,
            input_sidecar_usage=sidecar_usage,
        )
        append_submission_event(
            run_id,
            submission_id,
            {"event": "remote_submission_reserved", "mode": mode, "job_count": len(jobs)},
        )

    return {
        "status": "observed",
        "summary": (
            "Remote ORCA submission accepted; its terminal result will be sent to this Session."
            + (
                f" Input check found {sidecar_warning_count} staged orbital sidecar(s) "
                "without matching MOREAD/%moinp reuse."
                if sidecar_warning_count
                else ""
            )
        ),
        "submission": submission,
        "jobs": jobs,
        "reused": False,
        "worker_payload": {
            "run_id": run_id,
            "submission_id": submission_id,
            "profile": profile,
            "config_path": config_path,
            "mode": mode,
            "wait_seconds": max(0.0, float(wait_seconds or 0.0)),
            "slurm": dict(slurm or {}),
            "array": dict(array or {}),
            "pack": dict(pack or {}),
        },
    }


def execute_remote_submission(
    *,
    run_id: str,
    submission_id: str,
    profile: str = "default",
    config_path: Optional[str] = None,
    mode: Optional[str] = None,
    slurm: Optional[Dict[str, Any]] = None,
    array: Optional[Dict[str, Any]] = None,
    pack: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Execute upload and sbatch for an already-reserved submission."""

    state = read_submission_state(run_id, submission_id)
    if state.get("submission_state") == "missing":
        return {"status": "failed", "summary": "The reserved remote submission state is missing."}
    current_state = str(state.get("submission_state") or "")
    if current_state in _TERMINAL_SUBMISSION_STATES:
        return {
            "status": "completed" if current_state == "completed" else "failed",
            "summary": f"Remote submission is already {current_state}.",
            "submission": state,
            "jobs": _submission_jobs(run_id, state),
        }
    if current_state in _REMOTE_POLLABLE_SUBMISSION_STATES:
        return {
            "status": "observed",
            "summary": f"Remote submission is already {current_state}; continuing monitor only.",
            "submission": state,
            "jobs": _submission_jobs(run_id, state),
        }

    profile_name = str(state.get("profile") or profile or "default")
    p = get_profile(profile_name, config_path=config_path)
    clean_mode = _clean_mode(str(mode or state.get("mode") or "single"))
    effective_resources = dict(state.get("resources") or {})
    jobs = _submission_jobs(run_id, state)
    if not jobs:
        write_submission_state(
            run_id,
            submission_id,
            submission_state="failed",
            scheduler_state="submit_failed",
            last_error_type="MissingJobs",
            last_error="The reserved submission has no jobs.",
        )
        return {"status": "failed", "summary": "The reserved submission has no jobs.", "submission": read_submission_state(run_id, submission_id), "jobs": []}

    try:
        if _cancelled_submission(run_id, submission_id):
            return {"status": "failed", "summary": "Remote submission was cancelled before upload.", "submission": read_submission_state(run_id, submission_id), "jobs": jobs}

        jobs = _materialize_reserved_jobs(
            run_id,
            submission_id,
            state,
            profile=profile_name,
            resources=effective_resources,
        )
        if not jobs:
            raise RuntimeError("The reserved submission has no jobs.")

        session = get_session(p)
        write_registered_artifact_json(
            run_id,
            kind="remote_connection_attempts",
            relpath=f"remote/submissions/{submission_id}/connect_attempts.json",
            data={"attempts": session.connect_attempts},
            name="connect_attempts.json",
        )
        write_submission_state(run_id, submission_id, submission_state="uploading", scheduler_state="not_submitted")
        upload_jobs: list[dict[str, Any]] = []
        for job in jobs:
            if _cancelled_submission(run_id, submission_id):
                return {"status": "failed", "summary": "Remote submission was cancelled during upload.", "submission": read_submission_state(run_id, submission_id), "jobs": _submission_jobs(run_id, read_submission_state(run_id, submission_id))}
            job_id = str(job["job_id"])
            write_job_state(
                run_id,
                job_id,
                submission_id=submission_id,
                job_state="uploading",
                transfer_state="uploading",
            )
            bundle = prepare_remote_bundle(
                run_id,
                submission_id,
                job_id,
                str(job["input_relpath"]),
                p,
                resource_overrides=effective_resources,
                input_sidecars=(
                    job.get("input_sidecars")
                    if isinstance(job.get("input_sidecars"), list)
                    else []
                ),
            )
            staged_input = Path(bundle["stage_dir"]) / str(bundle["manifest"]["input_filename"])
            staged_hash = hashlib.sha1(staged_input.read_text(encoding="utf-8", errors="replace").encode("utf-8", errors="replace")).hexdigest()[:12]
            if staged_hash != str(job.get("input_hash") or ""):
                raise RuntimeError(
                    f"Input changed after remote submission was accepted: {job['input_relpath']}. Submit again after the input is stable."
                )
            upload = upload_bundle(session, p, run_id, submission_id, job_id, Path(bundle["stage_dir"]))
            write_job_state(
                run_id,
                job_id,
                submission_id=submission_id,
                job_state="staged",
                transfer_state="uploaded",
                remote_root=upload["remote_root"],
                resources=bundle.get("resources"),
                resource_application=bundle.get("resource_application"),
            )
            upload_jobs.append(
                {
                    "job_id": job_id,
                    "input_relpath": job["input_relpath"],
                    "input_filename": bundle["manifest"]["input_filename"],
                }
            )

        if _cancelled_submission(run_id, submission_id):
            return {"status": "failed", "summary": "Remote submission was cancelled before sbatch.", "submission": read_submission_state(run_id, submission_id), "jobs": _submission_jobs(run_id, read_submission_state(run_id, submission_id))}

        slurm_submission = submit_slurm_submission(
            session,
            p,
            run_id,
            submission_id,
            mode=clean_mode,
            jobs=upload_jobs,
            resources=effective_resources,
            slurm=slurm,
            array=array,
            pack=pack,
        )

        current = read_submission_state(run_id, submission_id)
        if str(current.get("submission_state") or "") == "cancelled":
            slurm_job_id = str(current.get("slurm_job_id") or slurm_submission.get("slurm_job_id") or "")
            if slurm_job_id:
                try:
                    cancel_slurm_job(session, slurm_job_id)
                except Exception:
                    pass
            return {"status": "failed", "summary": "Remote submission was cancelled as sbatch completed.", "submission": current, "jobs": _submission_jobs(run_id, current)}

        state = read_submission_state(run_id, submission_id)
        return {
            "status": "completed" if state.get("submission_state") == "completed" else "observed",
            "summary": "Uploaded and submitted the reserved ORCA jobs.",
            "submission": state,
            "jobs": _submission_jobs(run_id, state),
            "slurm_submission": slurm_submission,
        }
    except SubmissionOutcomeUnknown as exc:
        write_submission_state(
            run_id,
            submission_id,
            submission_state="submit_uncertain",
            scheduler_state="unknown",
            last_error_type=type(exc).__name__,
            last_error=str(exc),
        )
        for job in jobs:
            write_job_state(
                run_id,
                str(job["job_id"]),
                submission_id=submission_id,
                job_state="submit_uncertain",
                scheduler_state="unknown",
                execution_state="not_started",
                last_error_type=type(exc).__name__,
                last_error=str(exc),
            )
        return {
            "status": "observed",
            "summary": "The sbatch response was lost; the immutable submission will be recovered without resubmitting.",
            "submission": read_submission_state(run_id, submission_id),
            "jobs": _submission_jobs(run_id, read_submission_state(run_id, submission_id)),
        }
    except Exception as exc:
        error_detail = f"{type(exc).__name__}: {exc}"
        if len(error_detail) > 500:
            error_detail = error_detail[:499] + "…"
        current = read_submission_state(run_id, submission_id)
        if str(current.get("submission_state") or "") != "cancelled":
            write_submission_state(
                run_id,
                submission_id,
                submission_state="failed",
                scheduler_state="submit_failed",
                last_error_type=type(exc).__name__,
                last_error=str(exc),
            )
            for job in jobs:
                write_job_state(
                    run_id,
                    str(job["job_id"]),
                    submission_id=submission_id,
                    job_state="failed",
                    scheduler_state="submit_failed",
                    execution_state="not_started",
                    last_error_type=type(exc).__name__,
                    last_error=str(exc),
                )
        return {
            "status": "failed",
            "summary": f"Remote ORCA upload or submission failed: {error_detail}",
            "submission": read_submission_state(run_id, submission_id),
            "jobs": _submission_jobs(run_id, read_submission_state(run_id, submission_id)),
            "error_type": type(exc).__name__,
            "error": str(exc),
        }

def inspect_remote_submission(
    run_id: str,
    submission_id: Optional[str] = None,
    profile: str = "default",
    config_path: Optional[str] = None,
    poll_remote: bool = True,
) -> Dict[str, Any]:
    states = iter_submission_states(run_id)
    if submission_id:
        state = read_submission_state(run_id, submission_id)
    else:
        state = states[-1] if states else {"submission_state": "missing"}
        submission_id = state.get("submission_id")
    if not submission_id or state.get("submission_state") == "missing":
        return {"status": "missing", "summary": "No remote submission state was found for this run."}

    if poll_remote and str(state.get("submission_state") or "") in _REMOTE_POLLABLE_SUBMISSION_STATES:
        try:
            p = get_profile(str(state.get("profile") or profile), config_path=config_path)
            poll_submission_once(get_session(p), p, run_id, str(submission_id))
            state = read_submission_state(run_id, str(submission_id))
        except Exception as exc:
            # Connection failures are observations, not submission failures.
            write_submission_state(
                run_id,
                str(submission_id),
                last_error_type=type(exc).__name__,
                last_error=str(exc),
            )
            state = read_submission_state(run_id, str(submission_id))
    jobs = _submission_jobs(run_id, state)
    application_failed = any(
        str(job.get("job_state") or "") == "application_failed"
        for job in jobs
    )
    if state.get("submission_state") in {"failed", "cancelled"} or application_failed:
        status = "failed"
    elif state.get("submission_state") == "completed":
        status = "completed"
    else:
        status = "observed"
    summary = f"Remote submission is {state.get('submission_state')}."
    if application_failed:
        count = sum(
            1
            for job in jobs
            if str(job.get("job_state") or "") == "application_failed"
        )
        summary = f"Remote submission finished with {count} ORCA application failure(s)."
    return {
        "status": status,
        "summary": summary,
        "submission": state,
        "jobs": jobs,
    }


def inspect_remote_job(
    run_id: str,
    job_id: Optional[str] = None,
    profile: str = "default",
    config_path: Optional[str] = None,
    poll_remote: bool = True,
) -> Dict[str, Any]:
    states = iter_job_states(run_id)
    state = read_job_state(run_id, job_id) if job_id else (states[-1] if states else {"job_state": "missing"})
    job_id = str(state.get("job_id") or job_id or "")
    submission_id = str(state.get("submission_id") or "")
    if not job_id or state.get("job_state") == "missing":
        return {"status": "missing", "summary": "No remote job state was found for this run."}
    if poll_remote and submission_id and state.get("job_state") in ACTIVE_STATES:
        inspect_remote_submission(run_id, submission_id=submission_id, profile=profile, config_path=config_path, poll_remote=True)
        state = read_job_state(run_id, job_id, submission_id)
    if state.get("job_state") in {"completed", "application_failed", "failed", "timeout", "cancelled", "missing_output", "transfer_failed"}:
        try:
            write_execution_receipt(run_id, job_id, submission_id=submission_id)
        except Exception:
            pass
    status = "completed" if state.get("job_state") == "completed" else "failed" if state.get("job_state") in {"application_failed", "failed", "timeout", "missing_output", "cancelled", "transfer_failed"} else "observed"
    return {"status": status, "summary": f"Remote job is {state.get('job_state')}.", "job": state}


def cancel_remote_submission(
    run_id: str,
    submission_id: str,
    reason: str = "user requested cancellation",
    profile: str = "default",
    config_path: Optional[str] = None,
) -> Dict[str, Any]:
    state = read_submission_state(run_id, submission_id)
    if state.get("submission_state") == "missing":
        return {"status": "missing", "summary": "No remote submission state was found for this submission_id."}
    if str(state.get("submission_state") or "") in _TERMINAL_SUBMISSION_STATES:
        if str(state.get("submission_state") or "") == "cancelled":
            state = _refresh_cancelled_submission_counts(run_id, submission_id)
        return {"status": "completed", "summary": f"Remote submission is already {state.get('submission_state')}.", "submission": state}

    slurm_job_id = str(state.get("slurm_job_id") or "").strip()
    if not slurm_job_id:
        # Before sbatch the submission record is the source of truth.  Avoid
        # materializing one durable job file per input merely to cancel.
        write_submission_state(run_id, submission_id, submission_state="cancelled", scheduler_state="cancelled", cancel_reason=reason)
        cancelled = _refresh_cancelled_submission_counts(run_id, submission_id)
        append_submission_event(run_id, submission_id, {"event": "remote_submission_cancelled_before_sbatch", "reason": reason})
        return {"status": "completed", "summary": "Cancelled the remote submission before sbatch.", "submission": cancelled}

    try:
        p = get_profile(str(state.get("profile") or profile), config_path=config_path)
        payload = cancel_slurm_job(get_session(p), slurm_job_id)
        write_submission_state(run_id, submission_id, submission_state="cancelled", scheduler_state="cancelled", cancel_reason=reason)
        for job_id in state.get("job_ids") or []:
            job_state = read_job_state(run_id, str(job_id), submission_id)
            if str(job_state.get("job_state") or "") not in TERMINAL_STATES:
                write_job_state(run_id, str(job_id), submission_id=submission_id, job_state="cancelled", scheduler_state="cancelled", cancel_reason=reason)
        cancelled = _refresh_cancelled_submission_counts(run_id, submission_id)
        return {"status": "completed" if payload.get("cancelled") else "observed", "summary": "Requested cancellation of the remote submission.", "submission": cancelled}
    except Exception as exc:
        write_submission_state(run_id, submission_id, last_error_type=type(exc).__name__, last_error=str(exc))
        return {"status": "failed", "summary": "Failed to cancel the remote submission.", "submission": read_submission_state(run_id, submission_id), "error": str(exc)}


def list_remote_jobs(run_id: Optional[str] = None, profile: Optional[str] = None, state: Optional[str] = None, limit: int = 20) -> Dict[str, Any]:
    jobs = list_jobs(run_id=run_id, profile=profile, state=state, limit=limit)
    return {"status": "completed", "summary": f"Found {len(jobs)} remote job(s).", "jobs": jobs}


def list_remote_submissions(run_id: str, limit: int = 20) -> Dict[str, Any]:
    states = iter_submission_states(run_id)
    return {"status": "completed", "summary": f"Found {min(len(states), int(limit or 20))} remote submission(s).", "submissions": states[-int(limit or 20):]}


def inspect_workflow(run_id: str, *, offset: int = 0, limit: int = 8) -> Dict[str, Any]:
    return inspect_workflow_state(run_id, offset=offset, limit=limit)


def _clean_mode(mode: str) -> str:
    return str(mode or "single").strip().lower().replace("sbatch_", "")


def _validate_resource_contract(resources: Dict[str, Any], *, mode: str = "single") -> Optional[str]:
    nprocs = int(resources.get("nprocs") or 1)
    scheduler_cores = int(resources.get("scheduler_cores") or nprocs)
    if scheduler_cores != nprocs:
        return "scheduler_cores must equal ORCA nprocs."
    if mode == "pack" and nprocs != 1:
        return "pack mode only supports nprocs=1. Use array mode for multi-core jobs."
    maxcore = resources.get("maxcore_mb")
    mem_mb = resources.get("mem_mb")
    if maxcore is not None and mem_mb is not None and int(mem_mb) < int(maxcore) * int(nprocs):
        required = int(maxcore) * int(nprocs)
        return (
            f"Explicit mem_mb ({int(mem_mb)}) is below nprocs * maxcore_mb "
            f"({required}). Lower nprocs/maxcore_mb, omit mem_mb only if the probed "
            "scheduler default leaves headroom, or set a deliberate total mem_mb above "
            "the ORCA budget with modest headroom."
        )
    return None
