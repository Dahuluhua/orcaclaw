from __future__ import annotations

import posixpath
import re
import shlex
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

from orca_openclaw.core.json_io import write_json
from orca_openclaw.core.run_store import record_artifact
from orca_openclaw.remote.config import RemoteProfile
from orca_openclaw.remote.job_runner import remote_job_root, remote_submission_root
from orca_openclaw.remote.job_store import append_job_event, write_job_state
from orca_openclaw.remote.submission_store import append_submission_event, submission_dir, write_submission_state
from orca_openclaw.remote.ssh_session import SshSession


SUPPORTED_MODES = {"single", "array", "pack"}
class SubmissionOutcomeUnknown(RuntimeError):
    """The sbatch response was lost and no unique Slurm id could be recovered."""


SUPPORTED_SLURM_OPTIONS = {
    "partition",
    "job_name",
    "time_limit",
    "time_min",
    "account",
    "qos",
    "nodelist",
    "exclude",
    "constraint",
    "reservation",
}


def validate_slurm_options(slurm: Optional[Dict[str, Any]]) -> Optional[str]:
    """Return a short validation error before any upload side effects occur."""

    unknown = sorted(set(dict(slurm or {})) - SUPPORTED_SLURM_OPTIONS)
    if unknown:
        return "Unsupported Slurm option(s): " + ", ".join(unknown)
    return None


def submit_slurm_submission(
    session: SshSession,
    profile: RemoteProfile,
    run_id: str,
    submission_id: str,
    *,
    mode: str,
    jobs: List[Dict[str, Any]],
    resources: Dict[str, Any],
    slurm: Optional[Dict[str, Any]] = None,
    array: Optional[Dict[str, Any]] = None,
    pack: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    mode = _clean_mode(mode)
    if mode not in SUPPORTED_MODES:
        raise ValueError(f"Unsupported remote submission mode: {mode}")
    if not jobs:
        raise ValueError("Remote submission requires at least one job.")
    if mode == "single" and len(jobs) != 1:
        raise ValueError("single mode accepts exactly one job.")

    sdir = submission_dir(run_id, submission_id, create=True)
    manifest = _build_manifest(run_id, submission_id, profile, mode, jobs, resources, slurm, array, pack)
    write_json(sdir / "submission_manifest.json", manifest)
    record_artifact(
        run_id,
        kind="remote_submission_manifest",
        relpath=f"remote/submissions/{submission_id}/submission_manifest.json",
        name="submission_manifest.json",
    )
    _write_local_manifest_files(sdir, manifest)

    script = render_sbatch_script(profile, manifest)
    (sdir / "submit.sbatch").write_text(script, encoding="utf-8")
    (sdir / "submit_once.sh").write_text(render_submit_once_script(), encoding="utf-8")
    record_artifact(
        run_id,
        kind="remote_submission",
        relpath=f"remote/submissions/{submission_id}/submit.sbatch",
        name="submit.sbatch",
    )

    remote_root = remote_submission_root(profile, run_id, submission_id)
    write_submission_state(
        run_id,
        submission_id,
        submission_state="submitting",
        scheduler_state="submitting",
        profile=profile.name,
        mode=mode,
        remote_root=remote_root,
        job_ids=[str(job["job_id"]) for job in jobs],
        jobs=[{"job_id": str(job["job_id"]), "input_relpath": str(job.get("input_relpath") or "")} for job in jobs],
        job_count=len(jobs),
        resources=resources,
        slurm=manifest.get("slurm"),
    )
    session.mkdir_p(remote_root)
    for name in ["submission_manifest.json", "job_ids.txt", "submit.sbatch", "submit_once.sh"]:
        session.put_file(sdir / name, posixpath.join(remote_root, name))
    session.exec(
        "chmod +x "
        + shlex.quote(session.remote_abspath(posixpath.join(remote_root, "submit.sbatch")))
        + " "
        + shlex.quote(session.remote_abspath(posixpath.join(remote_root, "submit_once.sh"))),
        check=True,
    )

    # Verify this exact session immediately before the non-idempotent sbatch call.
    code, out, err = session.exec("printf ORCA_SSH_READY", check=True, timeout=15)
    if out != "ORCA_SSH_READY":
        raise RuntimeError("SSH pre-submit verification returned an unexpected response")

    cmd = "cd " + shlex.quote(session.remote_abspath(remote_root)) + " && bash submit_once.sh"
    try:
        code, out, err = session.exec(cmd, check=True, timeout=30, retry_transport=False)
        slurm_job_id = _parse_sbatch_job_id(out)
    except Exception as exc:
        slurm_job_id = recover_slurm_job_id(
            session,
            remote_root,
            str((manifest.get("slurm") or {}).get("job_name") or ""),
        )
        if not slurm_job_id:
            raise SubmissionOutcomeUnknown(
                "sbatch outcome is unknown; the command response was lost and no unique Slurm job id was recoverable"
            ) from exc
    submitted_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    mappings: list[dict[str, Any]] = []
    for idx, job in enumerate(jobs, start=1):
        job_id = str(job["job_id"])
        array_task_id = idx if mode == "array" else None
        slurm_ref = f"{slurm_job_id}_{array_task_id}" if array_task_id else slurm_job_id
        mapping = {
            "job_id": job_id,
            "input_relpath": str(job.get("input_relpath") or ""),
            "slurm_ref": slurm_ref,
        }
        if array_task_id:
            mapping["array_task_id"] = array_task_id
        mappings.append(mapping)
        write_job_state(
            run_id,
            job_id,
            submission_id=submission_id,
            job_state="submitted",
            scheduler_state="submitted",
            execution_state="not_started",
            transfer_state="not_ready",
            submission_mode=mode,
            slurm_job_id=slurm_job_id,
            slurm_ref=slurm_ref,
            slurm_array_task_id=array_task_id,
            remote_root=remote_job_root(profile, run_id, submission_id, job_id),
            submitted_at=submitted_at,
        )
        append_job_event(
            run_id,
            job_id,
            {
                "event": "job_attached_to_submission",
                "mode": mode,
                "slurm_ref": slurm_ref,
            },
            submission_id=submission_id,
        )

    write_submission_state(
        run_id,
        submission_id,
        submission_state="submitted",
        scheduler_state="submitted",
        profile=profile.name,
        mode=mode,
        slurm_job_id=slurm_job_id,
        remote_root=remote_root,
        job_ids=[item["job_id"] for item in mappings],
        jobs=mappings,
        job_count=len(mappings),
        resources=resources,
        slurm=manifest.get("slurm"),
        submitted_at=submitted_at,
    )
    append_submission_event(
        run_id,
        submission_id,
        {"event": "submitted_slurm_submission", "mode": mode, "slurm_job_id": slurm_job_id, "job_count": len(jobs)},
    )
    return {
        "submission_id": submission_id,
        "mode": mode,
        "slurm_job_id": slurm_job_id,
        "jobs": mappings,
    }


def render_submit_once_script() -> str:
    """Render an idempotent wrapper for the non-idempotent sbatch operation."""

    return """#!/usr/bin/env bash
set -euo pipefail
exec 9>.submit.lock
flock 9
if [[ -s .slurm_job_id ]]; then
  cat .slurm_job_id
  exit 0
fi
job_id="$(sbatch --parsable submit.sbatch)"
printf '%s\n' "$job_id" > .slurm_job_id.tmp
mv .slurm_job_id.tmp .slurm_job_id
printf '%s\n' "$job_id"
"""


def recover_slurm_job_id(session: SshSession, remote_root: str, job_name: str) -> str:
    """Recover one unique parent Slurm id after a lost submit response."""

    root = session.remote_abspath(remote_root)
    marker_cmd = "cat " + shlex.quote(posixpath.join(root, ".slurm_job_id")) + " 2>/dev/null || true"
    for attempt in range(3):
        _code, out, _err = session.exec(marker_cmd, check=False, timeout=15)
        marker = _first_slurm_id(out)
        if marker:
            return marker
        if job_name:
            quoted_name = shlex.quote(job_name)
            commands = [
                "squeue -h -n " + quoted_name + " -o '%A' 2>/dev/null || true",
                "sacct -n -X --name=" + quoted_name + " --format=JobIDRaw 2>/dev/null || true",
            ]
            found: list[str] = []
            for command in commands:
                _code, output, _err = session.exec(command, check=False, timeout=20)
                found.extend(_all_parent_slurm_ids(output))
            unique = sorted(set(found))
            if len(unique) == 1:
                return unique[0]
            if len(unique) > 1:
                return ""
        if attempt < 2:
            time.sleep(1.0)
    return ""


def _first_slurm_id(text: str) -> str:
    values = _all_parent_slurm_ids(text)
    return values[0] if len(set(values)) == 1 and values else ""


def _all_parent_slurm_ids(text: str) -> list[str]:
    values: list[str] = []
    for line in str(text or "").splitlines():
        token = line.strip().split(";", 1)[0].strip()
        match = re.match(r"^(\d+)(?:_[0-9]+)?$", token)
        if match:
            values.append(match.group(1))
    return values


def render_sbatch_script(profile: RemoteProfile, manifest: Dict[str, Any]) -> str:
    mode = str(manifest.get("mode") or "single")
    resources = dict(manifest.get("resources") or {})
    slurm = dict(manifest.get("slurm") or {})
    jobs = list(manifest.get("jobs") or [])
    nprocs = int(resources.get("nprocs") or 1)
    scheduler_cores = int(resources.get("scheduler_cores") or nprocs)
    mem_mb = _positive_int(resources.get("mem_mb"))
    pack_cfg = dict(manifest.get("pack") or {})
    if mode == "pack" and mem_mb:
        mem_mb = _positive_int(pack_cfg.get("total_mem_mb")) or mem_mb * int(pack_cfg.get("max_parallel") or 1)
    lines: List[str] = ["#!/usr/bin/env bash"]
    lines.extend(
        _sbatch_header(
            slurm,
            mode=mode,
            job_count=len(jobs),
            nprocs=nprocs,
            scheduler_cores=scheduler_cores,
            mem_mb=mem_mb,
            pack=pack_cfg,
        )
    )
    lines.extend(["set -euo pipefail", 'SUBMISSION_ROOT="$(pwd -P)"', ""])
    if mode == "single":
        job_id = shlex.quote(str(jobs[0]["job_id"]))
        lines.extend(
            [
                f"JOB_ID={job_id}",
                'JOB_ROOT="$SUBMISSION_ROOT/jobs/$JOB_ID"',
                'cd "$JOB_ROOT"',
                "bash run_orca_loop.sh ORCA.inp generated_outputs remote_env.sh",
            ]
        )
    elif mode == "array":
        lines.extend(
            [
                'TASK_ID="${SLURM_ARRAY_TASK_ID:?missing SLURM_ARRAY_TASK_ID}"',
                'JOB_ID="$(sed -n "${TASK_ID}p" job_ids.txt)"',
                'if [[ -z "$JOB_ID" ]]; then echo "missing job id for task $TASK_ID" >&2; exit 2; fi',
                'JOB_ROOT="$SUBMISSION_ROOT/jobs/$JOB_ID"',
                'cd "$JOB_ROOT"',
                "bash run_orca_loop.sh ORCA.inp generated_outputs remote_env.sh",
            ]
        )
    elif mode == "pack":
        max_parallel = int(pack_cfg.get("max_parallel") or 1)
        lines.extend(
            [
                f"MAX_PARALLEL={max_parallel}",
                "active_jobs() { jobs -pr | wc -l; }",
                "run_one() {",
                '  local job_id="$1"',
                '  local job_root="$SUBMISSION_ROOT/jobs/$job_id"',
                '  ( cd "$job_root" && srun --exclusive --exact -N1 -n1 -c 1 bash run_orca_loop.sh ORCA.inp generated_outputs remote_env.sh ) &',
                "}",
                "STATUS=0",
                "while IFS= read -r JOB_ID; do",
                '  [[ -z "$JOB_ID" ]] && continue',
                '  while [[ "$(active_jobs)" -ge "$MAX_PARALLEL" ]]; do wait -n || STATUS=$?; done',
                '  run_one "$JOB_ID"',
                "done < job_ids.txt",
                "wait || STATUS=$?",
                'exit "$STATUS"',
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def _sbatch_header(
    slurm: Dict[str, Any],
    *,
    mode: str,
    job_count: int,
    nprocs: int,
    scheduler_cores: int,
    mem_mb: Optional[int],
    pack: Dict[str, Any],
) -> List[str]:
    job_name = _safe_job_name(str(slurm.get("job_name") or f"orca_{mode}"))
    if mode == "pack":
        ntasks = max(1, int((pack or {}).get("max_parallel") or 1))
    else:
        ntasks = max(1, int(nprocs))
    header = [
        f"#SBATCH -J {job_name}",
        "#SBATCH --nodes=1",
        f"#SBATCH --ntasks={ntasks}",
        "#SBATCH --cpus-per-task=1",
    ]
    if mem_mb:
        header.append(f"#SBATCH --mem={int(mem_mb)}M")
    option_flags = [
        ("partition", "-p"),
        ("account", "-A"),
        ("qos", "--qos"),
        ("time_limit", "--time"),
        ("time_min", "--time-min"),
        ("nodelist", "--nodelist"),
        ("exclude", "--exclude"),
        ("constraint", "--constraint"),
        ("reservation", "--reservation"),
    ]
    for key, flag in option_flags:
        value = str(slurm.get(key) or "").strip()
        if value:
            header.append(f"#SBATCH {flag}={value}" if flag.startswith("--") else f"#SBATCH {flag} {value}")
    if mode == "array":
        max_concurrent = _positive_int(slurm.get("array_max_concurrent"))
        suffix = f"%{max_concurrent}" if max_concurrent else ""
        header.append(f"#SBATCH --array=1-{max(1, job_count)}{suffix}")
        header.append("#SBATCH -o slurm-%A_%a.out")
        header.append("#SBATCH -e slurm-%A_%a.err")
    else:
        header.append("#SBATCH -o slurm-%j.out")
        header.append("#SBATCH -e slurm-%j.err")
    return header


def _build_manifest(
    run_id: str,
    submission_id: str,
    profile: RemoteProfile,
    mode: str,
    jobs: List[Dict[str, Any]],
    resources: Dict[str, Any],
    slurm: Optional[Dict[str, Any]],
    array: Optional[Dict[str, Any]],
    pack: Optional[Dict[str, Any]],
) -> Dict[str, Any]:
    requested = dict(slurm or {})
    validation_error = validate_slurm_options(requested)
    if validation_error:
        raise ValueError(validation_error)
    sched = dict(profile.scheduler or {})
    slurm_cfg = {
        "partition": requested.get("partition", sched.get("partition")),
        "job_name": requested.get("job_name") or f"orca_{mode}_{submission_id[-6:]}",
        "time_limit": requested.get("time_limit"),
        "time_min": requested.get("time_min"),
        "account": requested.get("account"),
        "qos": requested.get("qos"),
        "nodelist": requested.get("nodelist"),
        "exclude": requested.get("exclude"),
        "constraint": requested.get("constraint"),
        "reservation": requested.get("reservation"),
    }
    slurm_cfg = {k: v for k, v in slurm_cfg.items() if v not in (None, "")}
    if mode == "array":
        max_concurrent = _positive_int((array or {}).get("max_concurrent"))
        if max_concurrent:
            slurm_cfg["array_max_concurrent"] = max_concurrent
    resources = dict(resources or {})
    resources.setdefault("scheduler_cores", resources.get("nprocs") or 1)
    pack_cfg: Dict[str, Any] = {}
    if mode == "pack":
        max_parallel = _positive_int((pack or {}).get("max_parallel")) or 1
        pack_cfg = {"max_parallel": max_parallel}
        if resources.get("mem_mb") is not None:
            pack_cfg["total_mem_mb"] = int(resources.get("mem_mb")) * max_parallel
    return {
        "submission_id": submission_id,
        "profile": profile.name,
        "mode": mode,
        "jobs": [
            {
                "job_id": str(job.get("job_id") or ""),
                "input_relpath": str(job.get("input_relpath") or ""),
                "input_filename": str(job.get("input_filename") or "ORCA.inp"),
            }
            for job in jobs
        ],
        "resources": resources,
        "slurm": slurm_cfg,
        "pack": pack_cfg,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }


def _write_local_manifest_files(sdir: Path, manifest: Dict[str, Any]) -> None:
    jobs = list(manifest.get("jobs") or [])
    (sdir / "job_ids.txt").write_text("".join(str(j["job_id"]) + "\n" for j in jobs), encoding="utf-8")


def _parse_sbatch_job_id(stdout: str) -> str:
    text = str(stdout or "").strip().splitlines()[-1].strip()
    if not text:
        raise RuntimeError("sbatch did not return a Slurm job id")
    return text.split(";", 1)[0]


def _clean_mode(mode: str) -> str:
    return str(mode or "single").strip().lower().replace("sbatch_", "")


def _positive_int(value: Any) -> Optional[int]:
    if value is None or value == "":
        return None
    try:
        parsed = int(str(value).strip())
    except Exception:
        return None
    return parsed if parsed > 0 else None


def _safe_job_name(value: str) -> str:
    import re

    text = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(value or "orca"))
    return text.strip("._-")[:64] or "orca"
