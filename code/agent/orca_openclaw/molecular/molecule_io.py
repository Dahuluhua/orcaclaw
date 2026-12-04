from __future__ import annotations

from typing import Any

from orca_openclaw.core.json_io import write_json
from orca_openclaw.core.run_store import append_event, safe_slug, update_manifest, write_registered_artifact

from .paths import project_relpath, source_path_for_label, xyz_path_for_label
from .text import safe_label


def write_xyz_cache(label: str, xyz_text: str, metadata: dict[str, Any]) -> dict[str, Any]:
    safe = safe_label(label)
    xyz_path = xyz_path_for_label(safe)
    xyz_path.parent.mkdir(parents=True, exist_ok=True)
    xyz_path.write_text(xyz_text.strip() + "\n", encoding="utf-8")
    source_path = source_path_for_label(safe)
    payload = dict(metadata)
    payload.setdefault("label", safe)
    payload["xyz_relpath"] = project_relpath(xyz_path)
    write_json(source_path, payload)
    return {"xyz_filename": xyz_path.name, "relpath": project_relpath(xyz_path), "source_metadata_relpath": project_relpath(source_path)}


def import_xyz_to_run(*, run_id: str, label: str, xyz_text: str, metadata: dict[str, Any]) -> dict[str, Any]:
    safe = safe_slug(safe_label(label), "molecule")
    rel = f"inputs/{safe}.xyz"
    write_registered_artifact(run_id, kind="xyz_geometry", relpath=rel, content=xyz_text.strip() + "\n", metadata=metadata)
    append_event(run_id, {"tool": "molecular_geometry", "status": "completed", "artifact": rel, "molecule": safe})
    update_manifest(run_id, molecule=safe, last_xyz_artifact=rel)
    return {"kind": "xyz_geometry", "relpath": rel}
