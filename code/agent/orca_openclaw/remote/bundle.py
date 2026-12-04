from __future__ import annotations

import hashlib
import json
import re
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional

from orca_openclaw.core.json_io import write_json
from orca_openclaw.core.run_store import artifact_root, safe_artifact_relpath, write_registered_artifact_json
from orca_openclaw.remote.config import RemoteProfile
from orca_openclaw.remote.job_store import job_dir, job_relpath, record_remote_artifact
from orca_openclaw.remote.resources import apply_orca_resource_policy, resolve_job_resources

_XYZFILE_RE = re.compile(r"^\s*\*\s+xyzfile\s+[-+]?\d+\s+\d+\s+(?P<name>\S+)\s*$", re.IGNORECASE | re.MULTILINE)
_RESERVED_BUNDLE_NAMES = {"ORCA.inp", "run_orca_loop.sh", "remote_env.sh"}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def prepare_remote_bundle(
    run_id: str,
    submission_id: str,
    job_id: str,
    input_relpath: str,
    profile: RemoteProfile,
    resource_overrides: Optional[Dict[str, Any]] = None,
    input_sidecars: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    clean_input = safe_artifact_relpath(input_relpath, default_dir="")
    if not clean_input.startswith("inputs/") or not clean_input.lower().endswith(".inp"):
        raise ValueError("Remote ORCA execution requires an ORCA input artifact under inputs/*.inp.")
    root = artifact_root(run_id)
    local_input = root / clean_input
    if not local_input.exists():
        raise FileNotFoundError(f"ORCA input artifact not found: {clean_input}")
    source_text = local_input.read_text(encoding="utf-8", errors="replace")
    resource_overrides = dict(resource_overrides or {})
    resources = resolve_job_resources(
        profile,
        nprocs=resource_overrides.get("nprocs"),
        scheduler_cores=resource_overrides.get("scheduler_cores"),
        maxcore_mb=resource_overrides.get("maxcore_mb"),
    )
    text, resource_application = apply_orca_resource_policy(source_text, resources)
    sidecars: List[Dict[str, Any]] = []
    m = _XYZFILE_RE.search(text)
    if m:
        name = m.group("name").strip().strip('"\'')
        xyz = root / "inputs" / name
        if not xyz.exists():
            raise FileNotFoundError(f"Input references missing XYZ sidecar: inputs/{name}")
        sidecars.append(
            {
                "source": xyz,
                "local_relpath": str(xyz.relative_to(root)).replace("\\", "/"),
                "bundle_name": xyz.name,
                "sha256": _sha256(xyz),
            }
        )

    used_names = set(_RESERVED_BUNDLE_NAMES)
    used_names.update(str(item["bundle_name"]) for item in sidecars)
    for item in input_sidecars or []:
        if not isinstance(item, dict):
            raise ValueError("Each input_sidecars item must be an object.")
        clean = safe_artifact_relpath(str(item.get("relpath") or ""), default_dir="")
        source = root / clean
        if not source.is_file():
            raise FileNotFoundError(f"Input sidecar artifact not found: {clean}")
        bundle_name = str(item.get("filename") or source.name).strip()
        if Path(bundle_name).name != bundle_name or bundle_name in {"", ".", ".."}:
            raise ValueError(f"Input sidecar filename must be a safe basename: {bundle_name!r}")
        if bundle_name in used_names:
            raise ValueError(f"Duplicate or reserved remote bundle filename: {bundle_name}")
        expected_sha256 = str(item.get("sha256") or "").strip()
        actual_sha256 = _sha256(source)
        if expected_sha256 and expected_sha256 != actual_sha256:
            raise RuntimeError(f"Input sidecar changed after submission was accepted: {clean}")
        used_names.add(bundle_name)
        sidecars.append(
            {
                "source": source,
                "local_relpath": clean,
                "bundle_name": bundle_name,
                "sha256": actual_sha256,
            }
        )

    jdir = job_dir(run_id, job_id, submission_id)
    stage_dir = jdir / "bundle"
    stage_dir.mkdir(parents=True, exist_ok=True)
    staged_files: List[Dict[str, str]] = []
    input_dst = stage_dir / "ORCA.inp"
    input_dst.write_text(text, encoding="utf-8")
    staged_files.append({"local_relpath": clean_input, "bundle_name": input_dst.name, "resource_policy_applied": bool(resource_application.get("changed"))})
    for item in sidecars:
        src = Path(item["source"])
        dst = stage_dir / str(item["bundle_name"])
        shutil.copy2(src, dst)
        staged_files.append(
            {
                "local_relpath": str(item["local_relpath"]),
                "bundle_name": dst.name,
                "sha256": str(item["sha256"]),
            }
        )

    runner_src = Path(__file__).resolve().parent / "assets" / "run_orca_loop.sh"
    runner_dst = stage_dir / "run_orca_loop.sh"
    shutil.copy2(runner_src, runner_dst)
    runner_dst.chmod(0o755)
    staged_files.append({"local_relpath": "remote/assets/run_orca_loop.sh", "bundle_name": "run_orca_loop.sh"})

    remote_env = _render_remote_env(profile, resources)
    (stage_dir / "remote_env.sh").write_text(remote_env, encoding="utf-8")
    staged_files.append({"local_relpath": "generated_remote_env", "bundle_name": "remote_env.sh"})

    manifest = {
        "run_id": run_id,
        "submission_id": submission_id,
        "job_id": job_id,
        "input_relpath": clean_input,
        "input_filename": "ORCA.inp",
        "sidecar_filenames": [str(item["bundle_name"]) for item in sidecars],
        "files": staged_files,
        "remote_output_dir": "generated_outputs",
        "runner": "run_orca_loop.sh",
        "remote_env": "remote_env.sh",
        "scheduler": profile.scheduler,
        "runner_config": profile.runner,
        "resources": resources,
        "resource_application": resource_application,
    }
    write_json(jdir / "remote_bundle_manifest.json", manifest)
    record_remote_artifact(run_id, job_id, kind="remote_bundle_manifest", relpath=job_relpath(submission_id, job_id, "remote_bundle_manifest.json"), name="remote_bundle_manifest.json")
    return {
        "manifest": manifest,
        "stage_dir": str(stage_dir),
        "input_text": text,
        "sidecars": [str(item["source"]) for item in sidecars],
        "resources": resources,
        "resource_application": resource_application,
    }


def _render_remote_env(profile: RemoteProfile, resources: Optional[Dict[str, Any]] = None) -> str:
    runner = profile.runner or {}
    resources = dict(resources or resolve_job_resources(profile))
    lines = ["# Generated by ORCA OpenClaw remote execution service.", "set +u"]
    for line in runner.get("module_setup") or []:
        lines.append(str(line))
    orca_dir = str(runner.get("orca_dir") or "").rstrip("/")
    if orca_dir:
        lines.append(f"export ORCA_DIR={json.dumps(orca_dir)}")
        lines.append("export PATH=\"$ORCA_DIR:$PATH\"")
        lines.append("export ORCA_BIN=\"$ORCA_DIR/orca\"")
    else:
        lines.append("export ORCA_BIN=${ORCA_BIN:-orca}")
    lines.append(f"export OMP_NUM_THREADS={int(runner.get('omp_num_threads') or 1)}")
    lines.append("export MKL_NUM_THREADS=1")
    lines.append("export OPENBLAS_NUM_THREADS=1")
    lines.append(f"export OPENCLAW_ORCA_NPROCS={int(resources.get('nprocs') or 1)}")
    lines.append(f"export OPENCLAW_SCHEDULER_CORES={int(resources.get('scheduler_cores') or resources.get('nprocs') or 1)}")
    lines.append("set -u")
    return "\n".join(lines) + "\n"
