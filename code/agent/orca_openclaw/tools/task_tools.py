from __future__ import annotations

from typing import Optional

from orca_openclaw.core.dataset import public_task_brief
from orca_openclaw.core.run_store import (
    append_event,
    run_exists,
    update_manifest,
    write_registered_artifact_json,
)
from orca_openclaw.core.tool_result import artifact, result




def load_orca_benchmark_brief_tool(
    qa_id: Optional[str] = None,
    molecule: Optional[str] = None,
    user_goal: Optional[str] = None,
    run_id: str = "",
) -> dict:
    """Load a benchmark brief when a benchmark QA id is available.

    This tool is deliberately optional. Ordinary ad-hoc ORCA tasks do not need a
    benchmark qa_id and should continue from the user's goal, molecule name, and
    available local artifacts.
    """

    if not run_id or not run_exists(run_id):
        return result("blocked", "A current initialized ORCA run is required. Call create_orca_run first.")
    normalized_qa_id = (qa_id or "").strip()
    if not normalized_qa_id:
        if run_id:
            append_event(
                run_id,
                {
                    "tool": "load_orca_benchmark_brief",
                    "status": "observed",
                    "reason": "no_qa_id_for_ad_hoc_task",
                },
            )
            update_manifest(run_id, molecule=molecule, user_goal=user_goal)
        return result(
            "observed",
            "No benchmark qa_id was provided. Treat this as an ad-hoc ORCA evidence task and continue from the user goal, molecule name, and available artifacts.",
            run_id=run_id,
        )

    brief = public_task_brief(normalized_qa_id, molecule=molecule)
    if brief.get("status") == "missing":
        if run_id:
            append_event(
                run_id,
                {
                    "tool": "load_orca_benchmark_brief",
                    "status": "missing",
                    "qa_id": normalized_qa_id,
                },
            )
        return result(
            "missing",
            "The requested benchmark item was not found. Ordinary ORCA work can still continue as an ad-hoc task if the user goal is clear.",
            run_id=run_id,
            qa_id=normalized_qa_id,
        )

    if user_goal:
        brief["user_goal"] = user_goal

    artifacts = []
    if run_id:
        write_registered_artifact_json(run_id, kind="requirement_brief", relpath="requirement_brief.json", data=brief)
        append_event(
            run_id,
            {
                "tool": "load_orca_benchmark_brief",
                "status": "completed",
                "qa_id": normalized_qa_id,
                "artifact": "requirement_brief.json",
            },
        )
        update_manifest(run_id, qa_id=normalized_qa_id, molecule=molecule, user_goal=user_goal, last_requirement_artifact="requirement_brief.json")
        artifacts.append(artifact("requirement_brief", "requirement_brief.json"))

    evidence_requirements = brief.get("evidence_requirements") or {}
    return result(
        "completed",
        "Loaded a benchmark task brief. This is guidance for a benchmark item, not a required step for ad-hoc ORCA tasks.",
        run_id=run_id,
        artifacts=artifacts,
        qa_id=str(brief.get("qa_id") or normalized_qa_id),
        question=str(brief.get("question") or ""),
        evidence_requirements=evidence_requirements,
    )




def prepare_orca_requirement_brief_tool(
    qa_id: Optional[str] = None,
    molecule: Optional[str] = None,
    user_goal: Optional[str] = None,
    run_id: Optional[str] = None,
) -> dict:
    """Backward-compatible internal alias for older callers.

    The OpenClaw MCP surface should prefer load_orca_benchmark_brief.
    """

    return load_orca_benchmark_brief_tool(qa_id=qa_id, molecule=molecule, user_goal=user_goal, run_id=run_id)


def _section_by_heading(text: str, heading: str) -> str:
    lines = text.splitlines()
    start = None
    heading_norm = heading.lower().strip()
    for idx, line in enumerate(lines):
        stripped = line.strip().lstrip("#").strip().lower()
        if stripped == heading_norm:
            start = idx + 1
            break
    if start is None:
        return ""
    end = len(lines)
    for idx in range(start, len(lines)):
        stripped = lines[idx].strip()
        if stripped.startswith("## ") or stripped.startswith("# "):
            end = idx
            break
    return "\n".join(lines[start:end]).strip()
