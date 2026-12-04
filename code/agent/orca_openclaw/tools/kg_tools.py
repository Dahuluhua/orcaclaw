from __future__ import annotations

import hashlib
import time
from pathlib import Path
from typing import Any, Optional

from orca_openclaw.core import background_tasks
from orca_openclaw.core.background_task_envelope import make_background_task_envelope
from orca_openclaw.core.tool_result import artifact, result
from orca_openclaw.core.run_store import (
    append_event,
    artifact_root,
    run_exists,
    safe_artifact_relpath,
)
from orca_openclaw.kg.service import inspect_kg_status, query_orca_manual_kg
from orca_openclaw.kg.serializers import compact_citation_rows

MAX_GUIDANCE_CHARS = 4_600
MAX_PROMPT_CITATIONS = 6
KG_INLINE_COMPLETION_SECONDS = 12.0


def _preview(text: Any, limit: int = MAX_GUIDANCE_CHARS) -> tuple[str, bool]:
    clean = str(text or "")
    if len(clean) <= limit:
        return clean, False
    marker = "\n[full answer is in the registered artifact]"
    return clean[: max(0, limit - len(marker))].rstrip() + marker, True


def _compact_version_evidence_rows(items: Any) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for item in items or []:
        if not isinstance(item, dict):
            continue
        row = {
            "uid": str(item.get("uid") or "")[:128],
            "statement": str(item.get("statement") or "")[:700],
        }
        source_version = str(item.get("source_version") or "")[:160]
        if source_version:
            row["source_version"] = source_version
        version_fields = item.get("version_fields")
        if isinstance(version_fields, list):
            row["version_fields"] = [
                {
                    "field": str(value.get("field") or "")[:64],
                    "value": str(value.get("value") or "")[:80],
                }
                for value in version_fields[:4]
                if isinstance(value, dict) and value.get("field") and value.get("value")
            ]
        rows.append(row)
        if len(rows) == 3:
            break
    return rows


def _compact_literal_match(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or value.get("status") not in {"direct", "partial", "missing"}:
        return {}
    return {
        "status": str(value["status"]),
        "reason": str(value.get("reason") or "")[:80],
        "basis": "exact_canonical_literal_identity",
        "requested": [str(item)[:80] for item in (value.get("requested") or [])[:8] if item],
        "matched": [str(item)[:80] for item in (value.get("matched") or [])[:8] if item],
        "missing": [str(item)[:80] for item in (value.get("missing") or [])[:8] if item],
        "boundary": (
            "Direct requires one canonical graph item to cover every requested literal; "
            "separate items are not combined. This does not certify answer correctness."
        ),
    }


def _compact_evidence_refs(items: Any, *, limit: int = 2) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for item in items or []:
        if not isinstance(item, dict) or not item.get("uid"):
            continue
        row = {"uid": str(item["uid"])[:64]}
        name = str(item.get("name") or "")[:80]
        kind = str(item.get("kind") or "")[:32]
        source = str(item.get("source") or "")[:120]
        if name:
            row["name"] = name
        if kind:
            row["kind"] = kind
        if source:
            row["source"] = source
        matched_literals = item.get("matched_literals")
        if isinstance(matched_literals, (list, tuple, set)):
            bounded_matches = [
                str(value)[:80]
                for value in list(matched_literals)[:4]
                if value
            ]
            if bounded_matches:
                row["matched_literals"] = bounded_matches
        rows.append(row)
        if len(rows) == limit:
            break
    return rows


def inspect_orca_kg_status_tool() -> dict:
    status = inspect_kg_status()
    if status.get("connected"):
        return result(
            "completed",
            f"Connected to ORCA manual KG at {status.get('neo4j_uri')} / {status.get('database')}.",
            kg_status=status,
        )
    return result(
        "missing",
        "Optional ORCA manual KG is unavailable. Continue required computation without it.",
        kg_status=status,
    )




def _normalize_artifact_refs(items: Any) -> list:
    """Convert worker JSON artifact dictionaries back to ToolResult refs.

    Background workers must persist JSON, so ArtifactRef instances cross the
    process boundary as dictionaries.  Older failed runs may contain strings
    from default=str; ignore those instead of crashing result serialization.
    """
    refs = []
    for item in items or []:
        if hasattr(item, "to_dict"):
            refs.append(item)
        elif isinstance(item, dict) and item.get("kind") and item.get("relpath"):
            refs.append(artifact(str(item["kind"]), str(item["relpath"]), item.get("name")))
    return refs


def _kg_task_key(*, question: str) -> str:
    return hashlib.sha1(question.encode("utf-8", errors="replace")).hexdigest()


def _finalize_kg_payload(payload: dict[str, Any], *, run_id: Optional[str], kg_query_id: str) -> dict:
    artifacts = _normalize_artifact_refs(payload.pop("artifacts", []) or [])
    literal_match = _compact_literal_match(payload.get("literal_match"))
    answer_text = str(payload.get("answer") or "")
    if literal_match.get("status") in {"partial", "missing"}:
        missing = ", ".join(literal_match.get("missing") or []) or "none"
        warning = (
            f"Evidence boundary: exact literal coverage is {literal_match['status']}; "
            f"missing: {missing}. Related evidence is not direct evidence for missing syntax."
        )
        answer_text = warning + ("\n" + answer_text if answer_text else "")
    answer, answer_truncated = _preview(
        answer_text,
        # Literal-match metadata and the direct full-answer path consume part
        # of the same prompt budget; keep the inline evidence bounded.
        limit=3_000 if literal_match else MAX_GUIDANCE_CHARS,
    )
    interpretation_boundary = (
        "An ORCA option's dimension or excitation-truncation value describes an algorithmic "
        "setting; it does not identify active-orbital count or physical composition unless "
        "the cited manual explicitly says so."
    )
    version_boundary = (
        "A manual_source_versions value identifies the manual edition only, not the feature's "
        "minimum version. Without explicit version_evidence, it cannot establish that a "
        "documented feature is unavailable in an older runtime."
    )
    manual_boundary = str(
        payload.get("boundary") or "KG evidence is ORCA manual/method guidance."
    ).strip()
    match_summary = ""
    if literal_match:
        missing = ", ".join(literal_match.get("missing") or []) or "none"
        separation_note = (
            " Matches occur only across separate evidence items."
            if literal_match.get("reason")
            == "requested_literals_only_match_across_separate_items"
            else ""
        )
        match_summary = (
            f" Exact canonical literal coverage: {literal_match['status']}; missing: {missing}; "
            "related evidence "
            "does not establish any missing literal syntax."
            + separation_note
        )
    answer_read_path = ""
    if answer_truncated and run_id:
        answer_ref = next(
            (item for item in artifacts if getattr(item, "kind", "") == "kg_answer"),
            None,
        )
        if answer_ref is not None:
            answer_read_path = str(
                artifact_root(run_id)
                / safe_artifact_relpath(answer_ref.relpath, default_dir="")
            )
    return result(
        "completed",
        "ORCA manual KG query completed."
        + match_summary
        + " "
        + version_boundary
        + " "
        + interpretation_boundary
        + (
            " The inline answer is truncated; use answer_read_path for the full answer."
            if answer_read_path
            else ""
        ),
        run_id=run_id,
        artifacts=artifacts,
        kg_query_id=kg_query_id,
        answer=answer,
        answer_truncated=answer_truncated,
        **({"answer_read_path": answer_read_path} if answer_read_path else {}),
        citations=compact_citation_rows(payload.get("citations"), limit=MAX_PROMPT_CITATIONS),
        manual_source_versions=[
            str(value)[:160]
            for value in (payload.get("manual_source_versions") or [])[:4]
            if value
        ],
        version_evidence=_compact_version_evidence_rows(payload.get("version_evidence")),
        **({"literal_match": literal_match} if literal_match else {}),
        **(
            {
                "direct_evidence": (
                    _compact_evidence_refs(payload.get("direct_evidence"))
                    if literal_match.get("status") == "direct"
                    else []
                ),
                "related_evidence": _compact_evidence_refs(payload.get("related_evidence")),
            }
            if literal_match
            else {}
        ),
        boundary=f"{manual_boundary} {interpretation_boundary}",
    )


def query_orca_manual_kg_tool(
    question: Optional[str] = None,
    run_id: str = "",
    kg_query_id: Optional[str] = None,
) -> dict:
    if not run_id or not run_exists(run_id):
        return result("blocked", "A current initialized ORCA run is required for KG background work. Call create_orca_run first.")
    if kg_query_id:
        task_state = background_tasks.inspect(run_id, kg_query_id)
        state = background_tasks.normalize_task_state(task_state.get("state"))
        if background_tasks.task_state_is_active(state):
            return result(
                "observed",
                "ORCA manual KG query is still running; its terminal result will be sent to this Session.",
                run_id=run_id,
                kg_query_id=kg_query_id,
                state=background_tasks.normalize_task_state(state),
            )
        if state == "completed":
            raw = background_tasks.read_result(run_id, kg_query_id)
            payload = raw.get("payload") or {}
            if not isinstance(payload, dict):
                return result("failed", "KG query worker returned a non-dict payload.", run_id=run_id, kg_query_id=kg_query_id)
            return _finalize_kg_payload(payload, run_id=run_id, kg_query_id=kg_query_id)
        if state == "failed":
            raw = background_tasks.read_result(run_id, kg_query_id)
            return result("failed", f"ORCA manual KG query worker failed: {raw.get('error_type') or task_state.get('error_type')}: {raw.get('error') or task_state.get('error')}", run_id=run_id, kg_query_id=kg_query_id, debug_dir=str(Path(str(task_state.get("output_file") or "")).parent) if task_state.get("output_file") else "")
        if state == "cancelled":
            return result("failed", "ORCA manual KG query background task was cancelled.", run_id=run_id, kg_query_id=kg_query_id)
        return result("missing", "No ORCA manual KG query state was found for this kg_query_id.", run_id=run_id, kg_query_id=kg_query_id)

    question_text = (question or "").strip()
    if not question_text:
        return result("blocked", "query_orca_manual_kg requires question unless kg_query_id is provided.", run_id=run_id)
    if len(question_text) > 4_000:
        return result("failed", "ORCA manual question must be 4000 characters or fewer.", run_id=run_id)
    kg_status = inspect_kg_status()
    if not kg_status.get("connected"):
        append_event(
            run_id,
            {
                "tool": "query_orca_manual_kg",
                "status": "missing",
                "reason": "kg_unavailable_before_worker_start",
            },
        )
        return result(
            "missing",
            "Optional ORCA manual KG is unavailable; no background task was started.",
            run_id=run_id,
            kg_status={
                "connected": False,
                "error": str(kg_status.get("error") or "unavailable")[-180:],
            },
        )
    task_key = _kg_task_key(question=question_text)
    task_state = background_tasks.start_once(
        run_id=run_id,
        kind="kg_query",
        task_key=task_key,
        worker_module="orca_openclaw.kg.kg_query_worker_once",
        payload={"question": question_text, "run_id": run_id},
    )
    kg_query_id = str(task_state.get("task_id") or background_tasks.task_id_for("kg_query", task_key))
    task_state_name = background_tasks.normalize_task_state(task_state.get("state"))
    if background_tasks.task_state_is_active(task_state_name):
        deadline = time.monotonic() + KG_INLINE_COMPLETION_SECONDS
        task_state = background_tasks.inspect(run_id, kg_query_id)
        task_state_name = background_tasks.normalize_task_state(task_state.get("state"))
        while background_tasks.task_state_is_active(task_state_name):
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            time.sleep(min(0.25, remaining))
            task_state = background_tasks.inspect(run_id, kg_query_id)
            task_state_name = background_tasks.normalize_task_state(task_state.get("state"))
    if task_state_name == "completed":
        raw = background_tasks.read_result(run_id, kg_query_id)
        payload = raw.get("payload") or {}
        if isinstance(payload, dict):
            return _finalize_kg_payload(payload, run_id=run_id, kg_query_id=kg_query_id)
        return result(
            "failed",
            "KG query worker returned a non-dict payload.",
            run_id=run_id,
            kg_query_id=kg_query_id,
        )
    if task_state_name == "failed":
        raw = background_tasks.read_result(run_id, kg_query_id)
        return result("failed", f"ORCA manual KG query worker failed: {raw.get('error_type') or task_state.get('error_type')}: {raw.get('error') or task_state.get('error')}", run_id=run_id, kg_query_id=kg_query_id)
    if task_state_name == "cancelled":
        return result("failed", "ORCA manual KG query background task was cancelled.", run_id=run_id, kg_query_id=kg_query_id)
    return result(
        "observed",
        "ORCA manual KG query was accepted; its terminal result will be sent to this Session.",
        run_id=run_id,
        kg_query_id=kg_query_id,
        state=task_state_name,
        background_task=make_background_task_envelope(
            task_id=kg_query_id,
            kind="kg_query",
            state=task_state_name,
            first_tool="query_orca_manual_kg",
            id_arg_name="kg_query_id",
            run_id=run_id,
            label="ORCA manual KG query",
            end_turn=False,
        ),
    )
