from __future__ import annotations

from typing import Optional

from orca_openclaw.core.run_store import (
    append_event,
    create_run_workspace,
    initialize_manifest,
    make_run_id,
    read_manifest,
    run_exists,
)
from orca_openclaw.core.tool_result import artifact, result


def create_orca_run_tool(
    qa_id: Optional[str] = None,
    molecule: Optional[str] = None,
    user_goal: Optional[str] = None,
) -> dict:
    run_id = make_run_id(qa_id=qa_id, molecule=molecule)
    create_run_workspace(run_id)
    initialize_manifest(
        run_id,
        qa_id=qa_id,
        molecule=molecule,
        user_goal=user_goal,
        created_by="openclaw_orca_0_6_40",
        interface="orca_tool_result.v1",
    )
    append_event(run_id, {"tool": "create_orca_run", "status": "completed"})
    data = {}
    if molecule:
        data["molecule"] = molecule
    if qa_id:
        data["qa_id"] = qa_id
    return result(
        "completed",
        "Created a durable local ORCA evidence run workspace.",
        run_id=run_id,
        **data,
    )


def inspect_orca_run_tool(
    run_id: str = "",
    limit: int = 10,
    artifact_kind: Optional[str] = None,
) -> dict:
    if not run_id:
        return result("blocked", "This session has no ORCA run. Call create_orca_run first.")
    if not run_exists(run_id):
        return result("missing", "No local run workspace exists for the requested run_id.", run_id=run_id)
    manifest = read_manifest(run_id)
    wanted_kind = str(artifact_kind or "").strip()
    registered_artifacts = [
        artifact(
            str(item.get("kind") or "local_evidence_notes"),
            str(item["relpath"]),
            str(item.get("name") or "") or None,
        )
        # The newest evidence is normally what a long-running Session needs
        # after a callback or context compaction.
        for item in reversed(manifest.get("artifacts") or [])
        if isinstance(item, dict)
        and item.get("relpath")
        and (not wanted_kind or str(item.get("kind") or "") == wanted_kind)
    ][: max(1, min(int(limit), 50))]
    data = {
        "artifact_access": {
            "scope": "tool_managed_run_artifact",
            "relpath_base": "artifact_read_root",
            "read_path_rule": "artifact_read_root + '/' + relpath",
        },
    }
    if wanted_kind:
        data["artifact_kind"] = wanted_kind
    for key in ("molecule", "qa_id", "user_goal"):
        value = str(manifest.get(key) or "")
        if value:
            data[key] = value
    return result(
        "completed",
        "Inspected structured run state. For a generic filesystem read, append an "
        "artifact relpath to artifact_read_root.",
        run_id=run_id,
        artifacts=registered_artifacts,
        **data,
    )
