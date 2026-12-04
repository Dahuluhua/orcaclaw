from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Optional

from orca_openclaw.core import background_tasks
from orca_openclaw.core.background_task_envelope import make_background_task_envelope
from orca_openclaw.core.run_store import append_event, run_exists
from orca_openclaw.core.tool_result import result
from orca_openclaw.remote.service import (
    cancel_remote_submission,
    inspect_remote_job,
    inspect_remote_service,
    inspect_remote_submission,
    inspect_workflow,
    list_remote_jobs,
    list_remote_submissions,
    probe_remote_resources,
    submit_remote_jobs,
)


def _missing_run(run_id: Optional[str]) -> Optional[dict]:
    rid = str(run_id or "").strip()
    if rid and run_exists(rid):
        return None
    return result("blocked", "A current initialized ORCA run is required. Call create_orca_run first.", run_id=rid or None)


def _remote_submission_monitor_key(*, run_id: str, submission_id: str, profile: str, config_path: Optional[str]) -> str:
    raw = f"{run_id}\0{submission_id}\0{profile or 'default'}\0{config_path or ''}"
    return hashlib.sha1(raw.encode("utf-8", errors="replace")).hexdigest()


def _start_remote_submission_monitor(
    *,
    run_id: str,
    submission_id: str,
    profile: str,
    config_path: Optional[str],
    mode: str = "single",
    wait_seconds: float = 0,
    slurm: Optional[dict] = None,
    array: Optional[dict] = None,
    pack: Optional[dict] = None,
) -> tuple[str, dict]:
    task_key = _remote_submission_monitor_key(run_id=run_id, submission_id=submission_id, profile=profile, config_path=config_path)
    state = background_tasks.start_once(
        run_id=run_id,
        kind="remote_submission_monitor",
        task_key=task_key,
        worker_module="orca_openclaw.remote.remote_submission_monitor_worker_once",
        payload={
            "run_id": run_id,
            "submission_id": submission_id,
            "profile": profile or "default",
            "config_path": config_path,
            "mode": mode,
            "wait_seconds": max(0.0, float(wait_seconds or 0.0)),
            "slurm": dict(slurm or {}),
            "array": dict(array or {}),
            "pack": dict(pack or {}),
        },
    )
    task_id = str(state.get("task_id") or background_tasks.task_id_for("remote_submission_monitor", task_key))
    return task_id, state


def _remote_submission_monitor_state(*, run_id: str, submission_id: str, profile: str, config_path: Optional[str]) -> dict:
    task_key = _remote_submission_monitor_key(
        run_id=run_id,
        submission_id=submission_id,
        profile=profile,
        config_path=config_path,
    )
    task_id = background_tasks.task_id_for("remote_submission_monitor", task_key)
    return background_tasks.inspect(run_id, task_id)


def remote_submission_monitor_envelope(
    *,
    run_id: str,
    submission_id: str,
    profile: str = "default",
    config_path: Optional[str] = None,
    state: Optional[dict] = None,
) -> Optional[dict]:
    """Return the existing monitor envelope for one remote submission.

    This is used by wrapper tools such as ``submit_orca_batch`` so they can
    preserve the original background-task contract instead of hiding the
    monitor inside a compact outer result.  Reading the envelope never starts a
    second monitor.
    """

    task_key = _remote_submission_monitor_key(
        run_id=run_id,
        submission_id=submission_id,
        profile=profile,
        config_path=config_path,
    )
    task_id = background_tasks.task_id_for("remote_submission_monitor", task_key)
    monitor_state = state if isinstance(state, dict) else background_tasks.inspect(run_id, task_id)
    if background_tasks.normalize_task_state(monitor_state.get("state")) == "missing":
        return None
    return make_background_task_envelope(
        task_id=task_id,
        kind="remote_submission_monitor",
        state=str(monitor_state.get("state") or "running"),
        first_tool="inspect_orca_remote_submission",
        id_arg_name="submission_id",
        run_id=run_id,
        inspect_args={
            "run_id": run_id,
            "submission_id": submission_id,
            "profile": profile or "default",
            "config_path": config_path,
        },
        label="Remote ORCA submission monitor",
        metadata={
            "submission_id": submission_id,
            "completion_action": "inspect",
        },
    )


def _compact_error(payload: dict) -> dict:
    error = str(payload.get("last_error") or payload.get("error") or "").strip()
    out: dict = {}
    if payload.get("last_error_type") or payload.get("error_type"):
        out["error_type"] = payload.get("last_error_type") or payload.get("error_type")
    if error:
        out["error"] = error[-500:]
    return out


def _compact_job(job: dict, *, include_parent: bool = True, detailed: bool = False) -> dict:
    if not isinstance(job, dict):
        return {}
    out = {
        "job_id": job.get("job_id"),
        "state": job.get("job_state") or job.get("state"),
    }
    if include_parent and job.get("submission_id"):
        out["submission_id"] = job.get("submission_id")
    if job.get("input_relpath"):
        out["input"] = Path(str(job.get("input_relpath"))).name
    if job.get("slurm_ref"):
        out["slurm_ref"] = job.get("slurm_ref")
    elif job.get("slurm_job_id"):
        out["slurm_ref"] = job.get("slurm_job_id")
    if job.get("exit_code") not in (None, ""):
        out["exit_code"] = job.get("exit_code")
    if job.get("orca_terminated_normally") is not None:
        out["normal_termination"] = bool(job.get("orca_terminated_normally"))
    if job.get("has_orca_error") is not None:
        out["has_orca_error"] = bool(job.get("has_orca_error"))
    if job.get("execution_receipt_relpath"):
        out["execution_receipt_relpath"] = job.get("execution_receipt_relpath")
    requested_retain = job.get("retain_output_files")
    if isinstance(requested_retain, list) and requested_retain:
        out["retain_output_files"] = [str(item) for item in requested_retain[:8]]
    source_sidecars = job.get("input_sidecars")
    if isinstance(source_sidecars, list) and source_sidecars:
        out["input_sidecars"] = [
            {
                key: item.get(key)
                for key in ("relpath", "filename")
                if item.get(key) not in (None, "")
            }
            for item in source_sidecars[:8]
            if isinstance(item, dict)
        ]
    sidecar_usage = job.get("input_sidecar_usage")
    if isinstance(sidecar_usage, dict) and sidecar_usage:
        compact_usage = {
            "sidecars": [
                {
                    key: item.get(key)
                    for key in (
                        "filename",
                        "referenced_by_filename",
                        "orbital_restart_file",
                        "moread_keyword_present",
                        "matching_moinp_present",
                        "orbital_reuse_declared",
                    )
                    if item.get(key) is not None
                }
                for item in (sidecar_usage.get("sidecars") or [])[:8]
                if isinstance(item, dict)
            ]
        }
        warnings = [str(item) for item in (sidecar_usage.get("warnings") or [])[:4]]
        if warnings:
            compact_usage["warnings"] = warnings
        out["input_sidecar_usage"] = compact_usage
    retained = job.get("retained_output_artifacts")
    if isinstance(retained, list) and retained:
        out["retained_output_artifacts"] = [
            {
                key: item.get(key)
                for key in ("name", "relpath", "sha256", "size_bytes")
                if item.get(key) not in (None, "")
            }
            for item in retained[:8]
            if isinstance(item, dict)
        ]
    missing_retained = job.get("missing_retained_output_files")
    if isinstance(missing_retained, list) and missing_retained:
        out["missing_retained_output_files"] = [
            str(item) for item in missing_retained[:8]
        ]
    source_records = job.get("parsed_output_records")
    source_records = source_records if isinstance(source_records, list) else []
    parsed_output_records = []
    for record in source_records[:3]:
        if not isinstance(record, dict) or not record.get("record_id"):
            continue
        parsed_output_records.append(
            {
                key: record.get(key)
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
                if record.get(key) not in (None, "")
            }
        )
    if parsed_output_records:
        out["parsed_output_records"] = parsed_output_records
    if len(source_records) > len(parsed_output_records):
        out["parsed_output_record_count"] = len(source_records)
    if job.get("parsed_output_error"):
        out["parsed_output_error"] = str(job.get("parsed_output_error"))[-500:]
    if detailed:
        for key in ["scheduler_state", "execution_state", "transfer_state"]:
            value = job.get(key)
            if value not in (None, ""):
                out[key] = value
        out.update(_compact_error(job))
    elif str(out.get("state") or "") in {"failed", "application_failed", "cancelled", "missing_output", "transfer_failed"}:
        out.update(_compact_error(job))
    return {k: v for k, v in out.items() if v not in (None, "")}


def _compact_counts(counts: object) -> dict:
    if not isinstance(counts, dict):
        return {}
    return {str(k): int(v) for k, v in counts.items() if isinstance(v, (int, float)) and int(v) > 0}


def _compact_submission(
    submission: dict,
    jobs: Optional[list[dict]] = None,
    *,
    job_offset: int = 0,
    include_jobs: bool = True,
) -> dict:
    if not isinstance(submission, dict):
        return {}
    out = {
        "submission_id": submission.get("submission_id"),
        "state": submission.get("submission_state"),
        "mode": submission.get("mode"),
    }
    counts = _compact_counts(submission.get("job_counts"))
    if counts:
        out["job_counts"] = counts
    if include_jobs:
        source_jobs = jobs if jobs is not None else [item for item in (submission.get("jobs") or []) if isinstance(item, dict)]
        offset = max(0, int(job_offset or 0))
        page_size = 20
        page = source_jobs[offset : offset + page_size]
        compact_jobs = [_compact_job(job, include_parent=False, detailed=False) for job in page]
        compact_jobs = [job for job in compact_jobs if job.get("job_id")]
        if compact_jobs:
            out["jobs"] = compact_jobs
        next_offset = offset + len(page)
        if next_offset < len(source_jobs):
            out["next_job_offset"] = next_offset
        if offset:
            out["job_offset"] = offset
        if len(source_jobs) > page_size:
            out["job_count"] = len(source_jobs)
    out.update(_compact_error(submission))
    return {k: v for k, v in out.items() if v not in (None, "", [], {})}


def _compact_remote_resources(data: object) -> dict:
    if not isinstance(data, dict):
        return {}
    configured_defaults = (
        data.get("configured_default_resources")
        if isinstance(data.get("configured_default_resources"), dict)
        else {}
    )
    planning_baseline = {
        key: configured_defaults.get(key)
        for key in ("nprocs", "maxcore_mb")
        if configured_defaults.get(key) not in (None, "")
    }
    partition_facts = (
        data.get("partition_facts")
        if isinstance(data.get("partition_facts"), dict)
        else {}
    )
    orca_runtime = (
        dict(data["orca_runtime"])
        if isinstance(data.get("orca_runtime"), dict)
        else {}
    )
    out = {
        "partition": data.get("partition"),
        "planning_baseline": planning_baseline,
        "physical_node_ceiling_not_target": data.get("node_shape"),
        "scheduler_default_mem_per_cpu_mb": partition_facts.get("def_mem_per_cpu_mb"),
        "orca_runtime": orca_runtime,
        "selection_guidance": (
            "Use planning_baseline as a scale reference and resolve any baseline_memory_warning. "
            "Increase only for method/system or measured timing/memory evidence. Large requests "
            "can queue longer and need not speed small jobs."
        ),
        "memory_semantics": (
            "maxcore_mb is ORCA memory per process, so nprocs * maxcore_mb is its aggregate "
            "budget. Omit mem_mb only when the probed scheduler default leaves headroom above "
            "that budget; otherwise lower maxcore_mb or deliberately set a reasonable total "
            "mem_mb with headroom. For single/array jobs mem_mb is total memory per job, not "
            "another per-process value. "
            "Pack mode scales per-member mem_mb unless pack.total_mem_mb is supplied."
        ),
    }
    default_mem_per_cpu = partition_facts.get("def_mem_per_cpu_mb")
    baseline_nprocs = planning_baseline.get("nprocs")
    baseline_maxcore = planning_baseline.get("maxcore_mb")
    if default_mem_per_cpu and baseline_nprocs and baseline_maxcore:
        scheduler_default_total = int(default_mem_per_cpu) * int(baseline_nprocs)
        orca_budget = int(baseline_maxcore) * int(baseline_nprocs)
        if scheduler_default_total <= orca_budget:
            out["baseline_memory_warning"] = (
                f"At the configured baseline Slurm would assign about {scheduler_default_total} MB, "
                f"below the {orca_budget} MB aggregate ORCA MaxCore budget. Lower maxcore_mb "
                "enough to leave process overhead, or set a deliberate total mem_mb above the "
                "ORCA budget with modest headroom."
            )
    capacity = data.get("capacity") if isinstance(data.get("capacity"), dict) else {}
    if capacity:
        availability = {
            "aggregate_idle_cores": capacity.get("mixed_idle_cores_estimate"),
            "cpu_only_nodes_fitting_core_request": capacity.get("fit_counts_by_cores"),
        }
        best_nodes = capacity.get("best_nodes")
        if isinstance(best_nodes, list):
            availability["sample_node_free_resources"] = [
                {
                    key: node.get(key)
                    for key in ("idle_cores", "free_mem_mb")
                    if node.get(key) not in (None, "")
                }
                for node in best_nodes[:3]
                if isinstance(node, dict)
            ]
        out["availability_snapshot"] = {
            key: value
            for key, value in availability.items()
            if value not in (None, "", {}, [])
        }
    queue = data.get("user_queue") if isinstance(data.get("user_queue"), dict) else {}
    if queue:
        out["user_queue"] = {key: queue.get(key) for key in ["running", "pending", "pending_reasons"] if queue.get(key) not in (None, "", {})}
        pending_samples = queue.get("pending_samples")
        if isinstance(pending_samples, list) and pending_samples:
            out["user_queue"]["pending_samples"] = [
                {
                    key: sample.get(key)
                    for key in ("reason", "partition", "start_time")
                    if sample.get(key) not in (None, "")
                }
                for sample in pending_samples[:2]
                if isinstance(sample, dict)
            ]
    if data.get("probe_error"):
        out["probe_error"] = data.get("probe_error")
    return {k: v for k, v in out.items() if v not in (None, "", {}, [])}


def _append_run_remote_event(run_id: str, *, tool: str, payload: dict, status: str = "observed") -> None:
    try:
        append_event(
            run_id,
            {
                "tool": tool,
                "status": status,
                "submission_id": str(payload.get("submission_id") or ""),
                "submission_state": str(payload.get("submission_state") or ""),
                "job_id": str(payload.get("job_id") or ""),
                "job_state": str(payload.get("job_state") or ""),
                "exit_code": payload.get("exit_code"),
            },
        )
    except Exception:
        pass


def inspect_remote_execution_status_tool(profile: str = "default", config_path: Optional[str] = None) -> dict:
    data = inspect_remote_service(profile=profile, config_path=config_path)
    status = "completed" if data.get("status") == "configured" else "missing" if data.get("status") == "missing_ssh_config" else "failed"
    return result(
        status,
        "Remote execution service is configured." if status == "completed" else "Remote execution service is not fully configured.",
        remote_service={
            "status": data.get("status"),
            "active_job_count": data.get("active_job_count"),
            "submission_modes": data.get("submission_modes"),
        },
    )


def probe_remote_orca_resources_tool(profile: str = "default", config_path: Optional[str] = None) -> dict:
    payload = probe_remote_resources(profile=profile, config_path=config_path)
    remote_resources = _compact_remote_resources(payload.get("remote_resources") or {})
    summary = str(payload.get("summary") or "Probed remote Slurm resources.")
    if remote_resources.get("baseline_memory_warning"):
        summary += " The configured baseline memory must be reconciled before submission."
    return result(
        str(payload.get("status") or "observed"),
        summary,
        remote_resources=remote_resources,
    )


def submit_orca_remote_jobs_tool(
    run_id: str,
    input_relpaths: list[str],
    mode: str = "single",
    profile: str = "default",
    wait_seconds: float = 0,
    config_path: Optional[str] = None,
    resources: Optional[dict] = None,
    slurm: Optional[dict] = None,
    array: Optional[dict] = None,
    pack: Optional[dict] = None,
    retain_output_files: Optional[list[str]] = None,
    input_sidecars: Optional[list[dict]] = None,
) -> dict:
    blocked = _missing_run(run_id)
    if blocked:
        return blocked
    payload = submit_remote_jobs(
        run_id=run_id,
        input_relpaths=input_relpaths,
        mode=mode,
        profile=profile,
        wait_seconds=wait_seconds,
        config_path=config_path,
        resources=resources,
        slurm=slurm,
        array=array,
        pack=pack,
        retain_output_files=retain_output_files,
        input_sidecars=input_sidecars,
    )
    submission = payload.get("submission") or {}
    jobs = payload.get("jobs") or []
    submission_id = str(submission.get("submission_id") or "")
    _append_run_remote_event(run_id, tool="submit_orca_remote_jobs", payload=submission, status=str(payload.get("status") or "observed"))
    status = str(payload.get("status") or "observed")
    extra = {}
    if submission_id and status == "observed":
        # The MCP Tool owns only local reservation.  The detached worker owns
        # SSH, upload, sbatch, polling, download and parsing.
        monitor_id, monitor_state = _start_remote_submission_monitor(
            run_id=run_id,
            submission_id=submission_id,
            profile=profile,
            config_path=config_path,
            mode=mode,
            wait_seconds=wait_seconds,
            slurm=slurm,
            array=array,
            pack=pack,
        )
        envelope = remote_submission_monitor_envelope(
            run_id=run_id,
            submission_id=submission_id,
            profile=profile,
            config_path=config_path,
            state=monitor_state,
        )
        if envelope:
            extra["background_task"] = envelope
    return result(
        status,
        str(payload.get("summary") or "Submitted remote ORCA jobs."),
        run_id=run_id,
        submission=_compact_submission(submission, jobs),
        **extra,
    )


def inspect_orca_remote_submission_tool(
    run_id: str,
    submission_id: Optional[str] = None,
    profile: str = "default",
    config_path: Optional[str] = None,
    job_offset: int = 0,
) -> dict:
    blocked = _missing_run(run_id)
    if blocked:
        return blocked
    if not submission_id:
        local_payload = inspect_remote_submission(
            run_id=run_id,
            submission_id=None,
            profile=profile,
            config_path=config_path,
            poll_remote=False,
        )
        submission_id = str((local_payload.get("submission") or {}).get("submission_id") or "") or None
    poll_remote = True
    monitor_active = False
    if submission_id:
        monitor_state = _remote_submission_monitor_state(
            run_id=run_id,
            submission_id=submission_id,
            profile=profile,
            config_path=config_path,
        )
        monitor_active = background_tasks.task_state_is_active(monitor_state.get("state"))
        poll_remote = not monitor_active
    payload = inspect_remote_submission(
        run_id=run_id,
        submission_id=submission_id,
        profile=profile,
        config_path=config_path,
        poll_remote=poll_remote,
    )
    submission = payload.get("submission") or {}
    jobs = payload.get("jobs") or []
    _append_run_remote_event(run_id, tool="inspect_orca_remote_submission", payload=submission, status=str(payload.get("status") or "observed"))
    return result(
        str(payload.get("status") or "observed"),
        "Remote ORCA monitor is active; its terminal result will be sent to this Session."
        if monitor_active
        else str(payload.get("summary") or "Inspected remote ORCA submission."),
        run_id=run_id,
        submission=_compact_submission(submission, jobs, job_offset=job_offset),
        **({"monitor_active": True} if monitor_active else {}),
    )


def inspect_orca_remote_job_tool(run_id: str, job_id: Optional[str] = None, profile: str = "default", config_path: Optional[str] = None) -> dict:
    blocked = _missing_run(run_id)
    if blocked:
        return blocked
    payload = inspect_remote_job(
        run_id=run_id,
        job_id=job_id,
        profile=profile,
        config_path=config_path,
        poll_remote=False,
    )
    job = payload.get("job") or {}
    submission_id = str(job.get("submission_id") or "")
    if submission_id:
        monitor_state = _remote_submission_monitor_state(
            run_id=run_id,
            submission_id=submission_id,
            profile=profile,
            config_path=config_path,
        )
        if not background_tasks.task_state_is_active(monitor_state.get("state")):
            payload = inspect_remote_job(
                run_id=run_id,
                job_id=job_id,
                profile=profile,
                config_path=config_path,
                poll_remote=True,
            )
            job = payload.get("job") or {}
    _append_run_remote_event(run_id, tool="inspect_orca_remote_job", payload=job, status=str(payload.get("status") or "observed"))
    return result(
        str(payload.get("status") or "observed"),
        str(payload.get("summary") or "Inspected remote ORCA job."),
        run_id=run_id,
        job=_compact_job(job, detailed=True),
    )


def cancel_orca_remote_submission_tool(run_id: str, submission_id: str, reason: str = "user requested cancellation", profile: str = "default", config_path: Optional[str] = None) -> dict:
    blocked = _missing_run(run_id)
    if blocked:
        return blocked
    payload = cancel_remote_submission(run_id=run_id, submission_id=submission_id, reason=reason, profile=profile, config_path=config_path)
    submission = payload.get("submission") or {}
    tool_status = str(payload.get("status") or "observed")
    operation_status = (
        "success" if tool_status == "completed"
        else "failed" if tool_status in {"failed", "missing"}
        else "in_progress"
    )
    submission_state = str(submission.get("submission_state") or "missing")
    _append_run_remote_event(run_id, tool="cancel_orca_remote_submission", payload=submission, status=tool_status)
    return result(
        tool_status,
        f"Cancellation operation: {operation_status}; remote submission: {submission_state}.",
        run_id=run_id,
        operation_status=operation_status,
        submission_state=submission_state,
        submission=_compact_submission(submission, include_jobs=False),
    )


def list_orca_remote_jobs_tool(run_id: Optional[str] = None, profile: Optional[str] = None, state: Optional[str] = None, limit: int = 20) -> dict:
    blocked = _missing_run(run_id)
    if blocked:
        return blocked
    payload = list_remote_jobs(run_id=run_id, profile=profile, state=state, limit=limit)
    return result(
        str(payload.get("status") or "completed"),
        str(payload.get("summary") or "Listed remote jobs."),
        remote_jobs=[_compact_job(item) for item in payload.get("jobs") or []],
    )


def list_orca_remote_submissions_tool(run_id: str, limit: int = 20) -> dict:
    blocked = _missing_run(run_id)
    if blocked:
        return blocked
    payload = list_remote_submissions(run_id=run_id, limit=limit)
    return result(
        str(payload.get("status") or "completed"),
        str(payload.get("summary") or "Listed remote submissions."),
        run_id=run_id,
        remote_submissions=[_compact_submission(item, include_jobs=False) for item in payload.get("submissions") or []],
    )


def inspect_orca_workflow_state_tool(run_id: str, offset: int = 0, limit: int = 8) -> dict:
    blocked = _missing_run(run_id)
    if blocked:
        return blocked
    payload = inspect_workflow(run_id, offset=offset, limit=limit)
    status = str(payload.get("status") or "observed")
    compact = {
        key: payload.get(key)
        for key in [
            "has_input",
            "has_geometry",
            "active_submission_count",
            "completed_submission_count",
            "latest_submission_id",
            "latest_submission_state",
            "latest_job_id",
            "latest_job_state",
            "has_parsed_output",
            "has_application_failure",
            "has_infrastructure_failure",
            "input_relpaths",
            "calculation_count",
            "result_count",
            "index_offset",
            "next_offset",
            "calculation_index",
            "result_index",
        ]
        if payload.get(key) not in (None, "")
    }
    return result(
        status if status in {"completed", "observed", "missing", "failed"} else "observed",
        "Indexed the run's inputs, immutable calculation attempts, parsed results, and compact observed facts. The index records evidence; it does not decide scientific sufficiency or comparability.",
        run_id=run_id,
        workflow_state=compact,
    )
