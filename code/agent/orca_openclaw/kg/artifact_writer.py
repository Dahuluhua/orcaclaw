from __future__ import annotations

import hashlib
import time
from pathlib import Path
from typing import Any

from orca_openclaw.core.run_store import append_event, write_registered_artifact, write_registered_artifact_json
from orca_openclaw.core.tool_result import artifact, ArtifactRef

from .serializers import (
    compact_bundle_stats,
    compact_citations,
    compact_literal_match,
    compact_retrieval_evidence,
    compact_version_evidence,
    manual_source_versions,
    plan_public_summary,
    to_jsonable,
)


def query_id_for(question: str) -> str:
    stamp = time.strftime("%Y%m%d_%H%M%S", time.gmtime())
    digest = hashlib.sha1((question or "").encode("utf-8")).hexdigest()[:8]
    return f"{stamp}_{digest}"


def write_kg_query_artifacts(*, run_id: str, question: str, answer_payload: Any, query_id: str | None = None) -> list[ArtifactRef]:
    qid = query_id or query_id_for(question)
    root = f"evidence/kg_queries/{qid}"
    answer_text = str(getattr(answer_payload, "answer", "") or "")
    citations = compact_citations(answer_payload)
    stats = compact_bundle_stats(answer_payload)
    plan = plan_public_summary(answer_payload)
    reasoning = str(getattr(answer_payload, "reasoning", "") or "")
    source_versions = manual_source_versions(answer_payload)
    version_evidence = compact_version_evidence(answer_payload)
    literal_match = compact_literal_match(answer_payload)
    evidence_groups = compact_retrieval_evidence(answer_payload) if literal_match else {}

    answer_json = {
        "question": question,
        "answer": answer_text,
        "citations": citations,
        "manual_source_versions": source_versions,
        "version_evidence": version_evidence,
        "boundary": "KG evidence is ORCA/manual/method guidance unless supported by parsed ORCA outputs.",
        "stats": stats,
        **({"literal_match": literal_match} if literal_match else {}),
        **(
            {
                "direct_evidence": evidence_groups.get("direct", []),
                "related_evidence": evidence_groups.get("related", []),
            }
            if evidence_groups
            else {}
        ),
    }
    answer_md = _render_answer_md(
        question=question,
        answer=answer_text,
        citations=citations,
        stats=stats,
        source_versions=source_versions,
        version_evidence=version_evidence,
        literal_match=literal_match,
        evidence_groups=evidence_groups,
    )
    write_registered_artifact(run_id, kind="kg_question", relpath=f"{root}/question.txt", content=question, name="KG question")
    write_registered_artifact_json(run_id, kind="kg_answer", relpath=f"{root}/answer.json", data=answer_json, name="KG answer JSON")
    write_registered_artifact(run_id, kind="kg_answer", relpath=f"{root}/answer.md", content=answer_md, name="KG answer Markdown")
    write_registered_artifact_json(
        run_id,
        kind="kg_sources",
        relpath=f"{root}/sources.json",
        data={
            "citations": citations,
            "manual_source_versions": source_versions,
            "version_evidence": version_evidence,
            "stats": stats,
            **({"literal_match": literal_match} if literal_match else {}),
            **(
                {
                    "direct_evidence": evidence_groups.get("direct", []),
                    "related_evidence": evidence_groups.get("related", []),
                }
                if evidence_groups
                else {}
            ),
        },
        name="KG sources",
    )
    write_registered_artifact_json(run_id, kind="kg_plan", relpath=f"{root}/plan.json", data=plan, name="KG public retrieval plan")
    write_registered_artifact_json(run_id, kind="kg_diagnostics", relpath=f"{root}/diagnostics.json", data={"reasoning": reasoning, "stats": stats}, name="KG diagnostics")
    # Debug artifact may include internal retrieval signals. It is a durable file, not prompt-facing tool data.
    write_registered_artifact_json(run_id, kind="kg_bundle_debug", relpath=f"{root}/bundle.debug.json", data=to_jsonable(getattr(answer_payload, "bundle", None)), name="KG debug bundle")
    append_event(run_id, {"tool": "query_orca_manual_kg", "status": "completed", "query_id": qid, "artifact_root": root})
    return [
        artifact("kg_answer", f"{root}/answer.md", name="KG answer"),
        artifact("kg_sources", f"{root}/sources.json", name="KG sources"),
    ]


def _render_answer_md(
    *,
    question: str,
    answer: str,
    citations: list[dict[str, str]],
    stats: dict[str, int],
    source_versions: list[str],
    version_evidence: list[dict[str, Any]],
    literal_match: dict[str, Any],
    evidence_groups: dict[str, list[dict[str, str]]],
) -> str:
    lines = ["# ORCA manual KG answer", "", "## Question", "", question, "", "## Answer", "", answer or "No synthesized answer was returned.", "", "## Evidence boundary", "", "This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.", "", "## Retrieval stats", ""]
    for k, v in stats.items():
        lines.append(f"- {k}: {v}")
    if citations:
        lines.extend(["", "## Citations", ""])
        for c in citations:
            label = c.get("uid", "")
            name = c.get("name", "")
            kind = c.get("kind", "")
            source = c.get("source", "")
            detail = " | ".join(x for x in [name, kind, source] if x)
            lines.append(f"- {label}" + (f": {detail}" if detail else ""))
    if source_versions:
        lines.extend(["", "## Manual source versions", ""])
        lines.extend(f"- {value}" for value in source_versions)
    if version_evidence:
        lines.extend(["", "## Version-specific evidence", ""])
        lines.extend(
            f"- {item.get('statement', '')}"
            for item in version_evidence
            if item.get("statement")
        )
    if literal_match:
        lines.extend(["", "## Exact canonical literal coverage", ""])
        lines.append(f"- status: {literal_match.get('status', '')}")
        lines.append(f"- reason: {literal_match.get('reason', '')}")
        lines.append(f"- requested: {', '.join(literal_match.get('requested', [])) or 'none'}")
        lines.append(f"- matched: {', '.join(literal_match.get('matched', [])) or 'none'}")
        lines.append(f"- missing: {', '.join(literal_match.get('missing', [])) or 'none'}")
        lines.append(f"- boundary: {literal_match.get('boundary', '')}")
        for label, key in (("Direct exact evidence", "direct"), ("Related alternatives", "related")):
            rows = evidence_groups.get(key, [])
            if rows:
                lines.extend(["", f"### {label}", ""])
                lines.extend(f"- {row.get('uid', '')}: {row.get('name', '')}" for row in rows)
    lines.append("")
    return "\n".join(lines)
