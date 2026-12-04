from __future__ import annotations

from typing import Optional

from orca_openclaw.core.dataset import public_task_brief
from orca_openclaw.core.knowledge import retrieve_notes
from orca_openclaw.core.run_store import append_event, update_manifest, write_registered_artifact_json
from orca_openclaw.core.tool_result import artifact, result


def retrieve_orca_evidence_notes_tool(query: str, molecule: Optional[str] = None, qa_id: Optional[str] = None, run_id: Optional[str] = None, limit: int = 5) -> dict:
    notes = retrieve_notes(query=query, molecule=molecule, limit=limit)
    if qa_id:
        notes["benchmark_brief"] = public_task_brief(qa_id, molecule=molecule)
    artifacts = []
    if run_id:
        write_registered_artifact_json(run_id, kind="local_evidence_notes", relpath="local_evidence_notes.json", data=notes)
        append_event(run_id, {"tool": "retrieve_orca_evidence_notes", "status": "completed", "artifact": "local_evidence_notes.json"})
        update_manifest(run_id, last_evidence_notes_artifact="local_evidence_notes.json")
        artifacts.append(artifact("local_evidence_notes", "local_evidence_notes.json"))
    return result(
        "completed",
        "Retrieved local ORCA method/evidence guidance notes. These notes are not computed results.",
        run_id=run_id,
        artifacts=artifacts,
        notes=notes.get("notes") or [],
        boundary=notes.get("boundary") or "Local notes are guidance only.",
    )
