from __future__ import annotations

from typing import Any

from orca_openclaw.core.tool_result import result
from orca_openclaw.core.run_store import run_exists
from orca_openclaw.molecular.edits import edit_molecule_geometries
from orca_openclaw.molecular.executor import prepare_molecule_geometries


def molecular_prepare_geometries_tool(
    candidates: list[dict[str, Any]],
    run_id: str,
) -> dict:
    if not run_id or not run_exists(run_id):
        return result("blocked", "A current initialized ORCA run is required before generating molecular geometries. Call create_orca_run first.")
    payload = prepare_molecule_geometries(candidates=candidates, run_id=run_id)
    status = str(payload.get("status") or "failed")
    tool_status = "completed" if status in {"completed", "completed_with_failures"} else "failed" if status == "failed" else "missing_input"
    summary = "Prepared molecule geometries from explicit candidate SMILES."
    if tool_status == "failed":
        summary = "No molecule geometries could be prepared from the provided candidate SMILES."
    return result(tool_status, summary, run_id=run_id, **payload)


def molecular_edit_geometries_tool(
    parent: dict[str, Any],
    edits: list[dict[str, Any]],
    run_id: str,
) -> dict:
    if not run_id or not run_exists(run_id):
        return result("blocked", "A current initialized ORCA run is required before generating molecular geometries. Call create_orca_run first.")
    payload = edit_molecule_geometries(parent=parent, edits=edits, run_id=run_id)
    status = str(payload.get("status") or "failed")
    tool_status = "completed" if status in {"completed", "completed_with_failures"} else "failed" if status == "failed" else "missing_input"
    summary = "Executed explicit molecular graph edits and prepared resulting geometries."
    if tool_status == "failed":
        summary = "Molecular graph edits failed before any geometry could be prepared."
    return result(tool_status, summary, run_id=run_id, **payload)
