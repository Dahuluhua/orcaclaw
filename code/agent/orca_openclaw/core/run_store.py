from __future__ import annotations

import re
import time
import uuid
from pathlib import Path
from typing import Any, Dict, Optional

from .json_io import json_file_lock, read_json, update_json, write_json
from .paths import runs_root

_SAFE = re.compile(r"[^A-Za-z0-9_.-]+")
_ALLOWED_ARTIFACT_KINDS = {
    "requirement_brief",
    "local_evidence_notes",
    "xyz_geometry",
    "orca_input",
    "orca_output",
    "orca_stderr",
    "orca_exit_code",
    "orca_input_copy",
    "orca_retained_output",
    "xyz_geometry_copy",
    "orca_result_geometry",
    "orca_cube",
    "molecular_visualization",
    "scientific_plot",
    "visualization_manifest",
    "parsed_results",
    "kg_question",
    "kg_plan",
    "kg_answer",
    "kg_sources",
    "kg_bundle_debug",
    "kg_diagnostics",
    "literature_guidance",
    "literature_guidance_raw",
    "literature_ingest",
    "literature_ingest_raw",
    "wikipedia_background",
    "remote_session_log",
    "remote_connection_attempts",
    "remote_job_state",
    "remote_bundle_manifest",
    "remote_submission",
    "remote_submission_state",
    "remote_submission_manifest",
    "remote_raw_output",
    "remote_job_log",
    "remote_download_manifest",
    "remote_execution_receipt",
    "remote_cleanup_manifest",
    "remote_job_index",
    "remote_workflow_state",
    "parsed_output_record",
    "parsed_raw_output",
    "parsed_output_page",
    "parsed_output_page_index",
    "parsed_output_section_index",
    "parsed_output_title_index",
    "parsed_output_title_vectors",
    "parsed_electronic_structure_facts",
    "orca_output_values",
    "orca_evidence_packet",
    "parsed_error_excerpt",
    "parsed_success_excerpt",
    "parsed_runtime_excerpt",
    "parsed_output_tail",
    "parsed_stderr_tail",
    "parsed_scheduler_log_tail",
    "final_output",
}


class RunWorkspaceError(ValueError):
    """Raised when a tool tries to use a missing or uninitialized run."""


def safe_slug(value: str, default: str = "run") -> str:
    value = _SAFE.sub("_", (value or "").strip()).strip("._-")
    return value[:96] or default


def make_run_id(prefix: str = "openclaw_orca", qa_id: Optional[str] = None, molecule: Optional[str] = None) -> str:
    parts = [safe_slug(prefix, "openclaw_orca")]
    if qa_id:
        parts.append(safe_slug(qa_id))
    if molecule:
        parts.append(safe_slug(molecule.lower()))
    parts.append(time.strftime("%Y%m%d_%H%M%S"))
    # Multiple OpenClaw sessions may create their one run concurrently.  A
    # short random suffix removes the check-then-create race without requiring
    # a global run registry or lock.
    parts.append(uuid.uuid4().hex[:8])
    return "_".join(parts)


def run_dir(run_id: str, create: bool = False) -> Path:
    rid = str(run_id or "").strip()
    if not rid:
        raise RunWorkspaceError("run_id is required. Call create_orca_run first.")
    return runs_root() / safe_slug(rid, "run")


def create_run_workspace(run_id: str) -> Path:
    """Create the one workspace boundary owned by create_orca_run."""
    path = run_dir(run_id, create=False)
    path.mkdir(parents=True, exist_ok=False)
    (path / "artifacts").mkdir()
    (path / "logs").mkdir()
    return path


def run_exists(run_id: str) -> bool:
    try:
        require_existing_run(run_id)
    except RunWorkspaceError:
        return False
    return True


def require_existing_run(run_id: str) -> Path:
    """Return an initialized run or fail without creating a run workspace."""
    path = run_dir(run_id, create=False)
    manifest_path = path / "run_manifest.json"
    manifest_lock_path = manifest_path.with_name(f".{manifest_path.name}.lock")

    # Manifest writers publish with ``os.replace`` while holding this sidecar
    # lock.  On mounted filesystems, an unlocked existence check can briefly see
    # neither side of that replacement.  Wait for an in-flight writer before
    # deciding that an otherwise initialized run is missing.  The preliminary
    # check avoids creating a lock file inside a genuinely uninitialized run.
    initialized = False
    if path.is_dir() and (manifest_path.exists() or manifest_lock_path.exists()):
        with json_file_lock(manifest_path):
            initialized = manifest_path.is_file()
    if not initialized:
        raise RunWorkspaceError(
            f"No initialized ORCA run exists for run_id={str(run_id or '').strip()!r}. "
            "Call create_orca_run first and use that session-bound run."
        )
    return path


def artifact_root(run_id: str, create: bool = False) -> Path:
    root = require_existing_run(run_id) / "artifacts"
    if create:
        root.mkdir(parents=True, exist_ok=True)
    return root


def append_event(run_id: str, event: Dict[str, Any]) -> None:
    path = require_existing_run(run_id) / "logs" / "events.jsonl"
    event = dict(event)
    event.setdefault("timestamp", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    with path.open("a", encoding="utf-8") as fh:
        fh.write(__import__("json").dumps(event, ensure_ascii=False) + "\n")


def safe_artifact_relpath(relpath: str, *, default_dir: str = "artifacts") -> str:
    raw = (relpath or "").strip().replace("\\", "/")
    if not raw:
        raise ValueError("Artifact relpath is required.")
    candidate = Path(raw)
    if candidate.is_absolute():
        raise ValueError("Artifact relpath must be relative, not absolute.")
    parts = candidate.parts
    if any(part in {"", ".", ".."} for part in parts):
        raise ValueError("Artifact relpath must not contain empty, current, or parent path segments.")
    clean = str(candidate)
    if clean.startswith("outputs/") or clean.startswith("/"):
        raise ValueError("Artifact relpath must be relative to the run artifact root, not a project/output path.")
    if len(clean) > 220:
        raise ValueError("Artifact relpath is too long.")
    if "/" not in clean and default_dir:
        clean = f"{default_dir}/{clean}"
    return clean


def write_artifact(run_id: str, relpath: str, content: str) -> str:
    clean = safe_artifact_relpath(relpath, default_dir="")
    path = artifact_root(run_id, create=True) / clean
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return str(path)


def write_artifact_json(run_id: str, relpath: str, data: Any) -> str:
    clean = safe_artifact_relpath(relpath, default_dir="")
    path = artifact_root(run_id, create=True) / clean
    write_json(path, data)
    return str(path)


def read_manifest(run_id: str) -> Dict[str, Any]:
    path = require_existing_run(run_id) / "run_manifest.json"
    manifest = read_json(path)
    if not isinstance(manifest, dict):
        raise RunWorkspaceError(f"Run manifest is invalid for run_id={run_id!r}.")
    manifest.setdefault("run_id", run_id)
    manifest.setdefault("artifacts", [])
    return manifest


def initialize_manifest(run_id: str, **values: Any) -> Dict[str, Any]:
    """Initialize a newly created workspace. Only create_orca_run may call this."""
    path = run_dir(run_id, create=False)
    if not path.is_dir():
        raise RunWorkspaceError("Run workspace must be created before its manifest is initialized.")
    manifest: Dict[str, Any] = {"run_id": run_id, "artifacts": []}
    manifest.update(values)
    write_json(path / "run_manifest.json", manifest)
    return manifest


def update_manifest(run_id: str, **updates: Any) -> Dict[str, Any]:
    path = require_existing_run(run_id) / "run_manifest.json"

    def mutate(value: Any) -> Dict[str, Any]:
        if not isinstance(value, dict):
            raise RunWorkspaceError(f"Run manifest is invalid for run_id={run_id!r}.")
        manifest = dict(value)
        manifest.setdefault("run_id", run_id)
        manifest.setdefault("artifacts", [])
        manifest.update(updates)
        manifest.setdefault("artifacts", [])
        return manifest

    return update_json(path, mutate)


def record_artifact(run_id: str, *, kind: str, relpath: str, name: Optional[str] = None, metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    clean_kind = str(kind or "local_evidence_notes")
    if clean_kind not in _ALLOWED_ARTIFACT_KINDS:
        clean_kind = "local_evidence_notes"
    clean_relpath = safe_artifact_relpath(relpath, default_dir="")
    item: Dict[str, Any] = {"kind": clean_kind, "relpath": clean_relpath}
    if name:
        item["name"] = str(name)
    if metadata:
        item["metadata"] = _clean_metadata(metadata)

    path = require_existing_run(run_id) / "run_manifest.json"

    def mutate(value: Any) -> Dict[str, Any]:
        if not isinstance(value, dict):
            raise RunWorkspaceError(f"Run manifest is invalid for run_id={run_id!r}.")
        manifest = dict(value)
        manifest.setdefault("run_id", run_id)
        existing = manifest.get("artifacts") if isinstance(manifest.get("artifacts"), list) else []
        artifacts = [
            a for a in existing
            if isinstance(a, dict)
            and not (a.get("kind") == clean_kind and a.get("relpath") == clean_relpath)
        ]
        artifacts.append(item)
        manifest["artifacts"] = artifacts
        return manifest

    update_json(path, mutate)
    return item


def write_registered_artifact(run_id: str, *, kind: str, relpath: str, content: str, name: Optional[str] = None, metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    clean_relpath = safe_artifact_relpath(relpath, default_dir="")
    write_artifact(run_id, clean_relpath, content)
    return record_artifact(run_id, kind=kind, relpath=clean_relpath, name=name, metadata=metadata)


def write_registered_artifact_json(run_id: str, *, kind: str, relpath: str, data: Any, name: Optional[str] = None, metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    clean_relpath = safe_artifact_relpath(relpath, default_dir="")
    write_artifact_json(run_id, clean_relpath, data)
    return record_artifact(run_id, kind=kind, relpath=clean_relpath, name=name, metadata=metadata)


def list_runs(limit: int = 10) -> list[dict[str, Any]]:
    root = runs_root()
    items = []
    if not root.exists():
        return items
    initialized = [x for x in root.iterdir() if x.is_dir() and (x / "run_manifest.json").is_file()]
    for p in sorted(initialized, key=lambda x: x.stat().st_mtime, reverse=True)[:limit]:
        manifest = read_json(p / "run_manifest.json")
        if not isinstance(manifest, dict):
            continue
        item = {"run_id": p.name}
        for key in ("molecule", "qa_id", "user_goal"):
            value = str(manifest.get(key) or "")
            if value:
                item[key] = value
        items.append(item)
    return items


def _clean_metadata(metadata: Dict[str, Any]) -> Dict[str, Any]:
    clean: Dict[str, Any] = {}
    for key, value in metadata.items():
        if isinstance(value, (str, int, float, bool)) or value is None:
            clean[str(key)] = value
    return clean
