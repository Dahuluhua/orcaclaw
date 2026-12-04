from __future__ import annotations

from dataclasses import asdict, is_dataclass
from typing import Any


MAX_CITATION_UID_CHARS = 128
MAX_CITATION_NAME_CHARS = 160
MAX_CITATION_KIND_CHARS = 64
MAX_CITATION_SOURCE_CHARS = 320


def to_jsonable(value: Any) -> Any:
    if is_dataclass(value):
        return to_jsonable(asdict(value))
    if isinstance(value, dict):
        return {str(k): to_jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [to_jsonable(v) for v in value]
    return value


def compact_citation_rows(items: Any, *, limit: int = 8) -> list[dict[str, Any]]:
    citations: list[dict[str, Any]] = []
    seen: set[str] = set()
    if not isinstance(items, (list, tuple)):
        return citations
    for item in items:
        row = item if isinstance(item, dict) else {"uid": item}
        uid = str(row.get("uid") or "")[:MAX_CITATION_UID_CHARS]
        if uid and uid not in seen:
            seen.add(uid)
            citation = {"uid": uid}
            for key, char_limit in (
                ("name", MAX_CITATION_NAME_CHARS),
                ("kind", MAX_CITATION_KIND_CHARS),
                ("source", MAX_CITATION_SOURCE_CHARS),
            ):
                value = str(row.get(key) or "")[:char_limit]
                if value:
                    citation[key] = value
            matched_literals = row.get("matched_literals")
            if isinstance(matched_literals, (list, tuple, set)):
                bounded_matches = [
                    str(value)[:80]
                    for value in list(matched_literals)[:4]
                    if value
                ]
                if bounded_matches:
                    citation["matched_literals"] = bounded_matches
            citations.append(citation)
        if len(citations) >= limit:
            break
    return citations


def compact_citations(answer_payload: Any, *, limit: int = 8) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = [
        item if isinstance(item, dict) else {"uid": item}
        for item in (getattr(answer_payload, "citations", None) or [])
    ]
    bundle = getattr(answer_payload, "bundle", None)
    for item in (getattr(bundle, "items", []) or []) if bundle else []:
        rows.append({
            "uid": getattr(item, "uid", ""),
            "name": str(getattr(item, "name", "")),
            "kind": str(getattr(item, "kind", "")),
            "source": str(getattr(item, "source_section", "")),
        })
    return compact_citation_rows(rows, limit=limit)


def compact_bundle_stats(answer_payload: Any) -> dict[str, int]:
    bundle = getattr(answer_payload, "bundle", None)
    if not bundle:
        return {"source_count": 0, "item_count": 0, "evidence_path_count": 0, "section_group_count": 0}
    source_uids: set[str] = set()
    for item in getattr(bundle, "items", []) or []:
        for ref in getattr(item, "source_refs", []) or []:
            uid = str(getattr(ref, "source_uid", ""))
            if uid:
                source_uids.add(uid)
        for snip in getattr(item, "source_snippets", []) or []:
            uid = str(getattr(snip, "source_uid", ""))
            if uid:
                source_uids.add(uid)
    return {
        "source_count": len(source_uids),
        "item_count": len(getattr(bundle, "items", []) or []),
        "evidence_path_count": len(getattr(bundle, "evidence_paths", []) or []),
        "section_group_count": len(getattr(bundle, "section_groups", []) or []),
    }


def compact_literal_match(answer_payload: Any) -> dict[str, Any]:
    """Return bounded exact-literal coverage recorded by the retriever."""
    bundle = getattr(answer_payload, "bundle", None)
    diagnostics = getattr(bundle, "diagnostics", {}) if bundle else {}
    raw = diagnostics.get("literal_match") if isinstance(diagnostics, dict) else None
    if not isinstance(raw, dict) or not raw.get("status"):
        return {}
    return {
        "status": str(raw.get("status"))[:16],
        "reason": str(raw.get("reason") or "")[:80],
        "basis": "exact_canonical_literal_identity",
        "requested": [str(value)[:80] for value in (raw.get("requested") or [])[:8] if value],
        "matched": [str(value)[:80] for value in (raw.get("matched") or [])[:8] if value],
        "missing": [str(value)[:80] for value in (raw.get("missing") or [])[:8] if value],
        "boundary": (
            "Direct requires one canonical graph item to cover every requested literal; "
            "separate items are not combined. This does not certify answer correctness."
        ),
    }


def compact_retrieval_evidence(
    answer_payload: Any,
    *,
    direct_limit: int = 4,
    related_limit: int = 4,
) -> dict[str, list[dict[str, Any]]]:
    """Separate exact canonical hits from merely related retrieved items."""
    bundle = getattr(answer_payload, "bundle", None)
    items = list(getattr(bundle, "items", []) or []) if bundle else []
    diagnostics = getattr(bundle, "diagnostics", {}) if bundle else {}
    literal_match = diagnostics.get("literal_match") if isinstance(diagnostics, dict) else {}
    requested = [str(value) for value in (literal_match or {}).get("requested") or []]
    requested_set = set(requested)
    direct_rows: list[dict[str, Any]] = []
    related_rows: list[dict[str, Any]] = []
    for item in items:
        row = {
            "uid": getattr(item, "uid", ""),
            "name": getattr(item, "name", ""),
            "kind": getattr(item, "kind", ""),
            "source": getattr(item, "source_section", ""),
        }
        raw = getattr(item, "raw", {}) or {}
        item_identities = set(raw.get("exact_literal_identities") or [])
        matched_literals = [
            identity for identity in requested if identity in item_identities
        ][:4]
        if matched_literals:
            row["matched_literals"] = matched_literals
        if requested_set and requested_set.issubset(item_identities):
            direct_rows.append(row)
        else:
            related_rows.append(row)
    return {
        "direct": compact_citation_rows(direct_rows, limit=direct_limit),
        "related": compact_citation_rows(related_rows, limit=related_limit),
    }


def manual_source_versions(answer_payload: Any, *, limit: int = 4) -> list[str]:
    bundle = getattr(answer_payload, "bundle", None)
    versions = getattr(bundle, "manual_source_versions", []) if bundle else []
    return list(dict.fromkeys(str(value)[:160] for value in versions if value))[:limit]


def compact_version_evidence(answer_payload: Any, *, limit: int = 3) -> list[dict[str, Any]]:
    bundle = getattr(answer_payload, "bundle", None)
    items = getattr(bundle, "version_evidence", []) if bundle else []
    out: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in items:
        if not isinstance(item, dict):
            continue
        uid = str(item.get("uid") or "")[:MAX_CITATION_UID_CHARS]
        statement = str(item.get("statement") or "")[:700]
        key = uid or statement
        if not key or key in seen:
            continue
        seen.add(key)
        row: dict[str, Any] = {"uid": uid, "statement": statement}
        for field, char_limit in (
            ("name", MAX_CITATION_NAME_CHARS),
            ("kind", MAX_CITATION_KIND_CHARS),
            ("source_version", 160),
            ("source_section", MAX_CITATION_SOURCE_CHARS),
        ):
            value = str(item.get(field) or "")[:char_limit]
            if value:
                row[field] = value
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
        out.append(row)
        if len(out) == limit:
            break
    return out


def plan_public_summary(answer_payload: Any) -> dict[str, Any]:
    bundle = getattr(answer_payload, "bundle", None)
    if not bundle or not getattr(bundle, "plan", None):
        return {}
    plan = bundle.plan
    return {
        "intent": str(getattr(plan, "intent", "")),
        "routes": list(getattr(plan, "routes", []) or []),
        "keywords": list(getattr(plan, "keywords", []) or [])[:8],
        "entities": list(getattr(plan, "entities", []) or [])[:8],
    }
