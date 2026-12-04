from __future__ import annotations

import json
import math
import random
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from orca_kg.config import DemoConfig
from orca_kg.extractors.base import ExtractionContext
from orca_kg.extractors.type_rules import normalize_lower
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.loader import SimpleDocument
from orca_kg.progress import create_progress
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph
from orca_kg.utils import (
    compact_text,
    extract_code_blocks,
    extract_emphasis_terms,
    extract_inline_code,
    extract_placeholders,
    find_shell_like_commands,
    infer_command_name,
    make_template,
    _make_run_dir,
)


STRUCTURAL_REL_TYPES = {
    "HAS_ENTITY",
    "DOCUMENTED_IN",
    "SUPPORTS_ENTITY",
    "SUPPORTED_BY_TEXT",
    "HAS_CHAPTER",
    "HAS_SECTION",
    "HAS_CHUNK",
    "PART_OF",
}
STRUCTURE_KINDS = {"Manual", "Chapter", "Section", "Chunk"}
TEMPLATE_SUPPORT_KINDS = {"ExampleTemplate", "SyntaxPattern"}
FILE_LIKE_RE = re.compile(r"\b[A-Za-z0-9_.-]+\.(?:inp|out|gbw|xyz|run|exe|tmp|log|txt|dat)\b", flags=re.IGNORECASE)
ERROR_CUE_RE = re.compile(
    r"(?:error|warning|unrecognized|duplicated keyword|missing keyword|cannot open file|expected|termination)",
    flags=re.IGNORECASE,
)


@dataclass
class SectionAuditRecord:
    section_uid: str
    section_name: str
    score: float
    output: dict[str, Any]


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v) for v in value if v not in (None, "")]
    if isinstance(value, (tuple, set)):
        return [str(v) for v in value if v not in (None, "")]
    return [str(value)] if value not in (None, "") else []


def _node_section_uids(node: GraphNode | None) -> list[str]:
    if node is None:
        return []
    if node.kind == "Section":
        return [node.uid]
    return _as_list((node.properties or {}).get("source_section_uid"))


def _classify_relation_scope(rel: GraphRelation, graph: KnowledgeGraph) -> str:
    if rel.rel_type in STRUCTURAL_REL_TYPES:
        return "structural"
    start = graph.nodes.get(rel.start_uid)
    end = graph.nodes.get(rel.end_uid)
    start_sections = set(_node_section_uids(start))
    end_sections = set(_node_section_uids(end))
    if not start_sections or not end_sections:
        return "unanchored"
    if start_sections & end_sections:
        return "intra_section"
    return "cross_section_bridge"


def annotate_relation_scopes(graph: KnowledgeGraph) -> None:
    """Annotate each relation with an explicit section-scope label.

    Non-structural relations whose endpoint section-anchor sets are disjoint are
    explicitly labeled as cross-section bridges.
    """
    for rel in graph.relations.values():
        start = graph.nodes.get(rel.start_uid)
        end = graph.nodes.get(rel.end_uid)
        start_sections = sorted(set(_node_section_uids(start)))
        end_sections = sorted(set(_node_section_uids(end)))
        scope = _classify_relation_scope(rel, graph)
        rel.properties["section_scope"] = scope
        rel.properties["start_section_uids"] = start_sections
        rel.properties["end_section_uids"] = end_sections
        rel.properties["is_cross_section_bridge"] = scope == "cross_section_bridge"


def _clean_unit(value: str) -> str:
    v = normalize_lower(value)
    v = v.strip("`\"' ")
    v = re.sub(r"\s+", " ", v)
    return v


def _dedupe_units(values: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for raw in values:
        v = _clean_unit(raw)
        if len(v) < 2:
            continue
        if v in seen:
            continue
        seen.add(v)
        out.append(v)
    return out


def _node_variants(node: GraphNode) -> list[str]:
    variants = [node.name]
    props = node.properties or {}
    for key in ("template", "raw_example", "preview", "description", "evidence"):
        value = props.get(key)
        if isinstance(value, str) and value.strip():
            variants.append(value)
    return _dedupe_units(variants)


def _string_match(left: str, right: str) -> bool:
    if not left or not right:
        return False
    if left == right:
        return True
    if len(left) >= 4 and left in right:
        return True
    if len(right) >= 4 and right in left:
        return True
    return False


def _node_matches_unit(node: GraphNode, unit: str) -> bool:
    for variant in _node_variants(node):
        if _string_match(unit, variant):
            return True
    return False


def _extract_source_entity_units(text: str) -> list[str]:
    units: list[str] = []
    units.extend(extract_emphasis_terms(text))
    units.extend(extract_inline_code(text))
    units.extend(extract_placeholders(text))
    for cmd in find_shell_like_commands(text):
        units.append(cmd)
        inferred = infer_command_name(cmd)
        if inferred:
            units.append(inferred)
    units.extend(FILE_LIKE_RE.findall(text or ""))
    return _dedupe_units(units)


def _error_like_lines(text: str) -> list[str]:
    lines: list[str] = []
    for line in (text or "").splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if ERROR_CUE_RE.search(stripped) or extract_placeholders(stripped):
            lines.append(stripped)
    return _dedupe_units(lines)


def _extract_source_template_units(text: str) -> list[str]:
    units: list[str] = []
    for block in extract_code_blocks(text):
        block = block.strip()
        if block:
            units.append(make_template(block))
    for cmd in find_shell_like_commands(text):
        units.append(make_template(cmd))
    for line in _error_like_lines(text):
        units.append(make_template(line))
    return _dedupe_units(units)


def _text_supports_node(text: str, node: GraphNode) -> bool:
    normalized_text = _clean_unit(text)
    if not normalized_text:
        return False
    for variant in _node_variants(node):
        if _string_match(variant, normalized_text):
            return True
    return False


def _relation_display(rel: GraphRelation, graph: KnowledgeGraph) -> str:
    start = graph.nodes.get(rel.start_uid)
    end = graph.nodes.get(rel.end_uid)
    s = start.name if start else rel.start_uid
    e = end.name if end else rel.end_uid
    return f"{s} -[{rel.rel_type}]-> {e}"


class SourceOmissionAuditService:
    def __init__(self, cfg: DemoConfig, llm_client: OpenAILLMClient | None) -> None:
        self.cfg = cfg
        self.llm_client = llm_client

    def enabled(self) -> bool:
        return bool(self.cfg.enable_source_omission_audit)

    def audit(self, docs: list[SimpleDocument], contexts: list[tuple[SimpleDocument, ExtractionContext]], graph: KnowledgeGraph) -> dict[str, Any] | None:
        if not self.enabled() or not contexts:
            return None
        annotate_relation_scopes(graph)
        selected = self._select_sections(contexts, graph)
        records: list[SectionAuditRecord] = []
        with create_progress(len(selected), desc="Source omission audit", enabled=self.cfg.show_progress, unit="section") as progress:
            for doc, context in selected:
                payload = self._build_payload(doc, context, graph)
                output = self._audit_payload(payload, graph)
                records.append(SectionAuditRecord(context.section_uid, context.section_name, payload["section_profile"]["section_score"], output))
                progress.update(1)
        report = self._aggregate(records, len(contexts), len(selected))
        if self.llm_client is not None:
            setattr(self.llm_client, "_last_source_omission_report", report)
        self._write_report(report)
        return report

    def _select_sections(self, contexts: list[tuple[SimpleDocument, ExtractionContext]], graph: KnowledgeGraph) -> list[tuple[SimpleDocument, ExtractionContext]]:
        scored: list[tuple[float, tuple[SimpleDocument, ExtractionContext]]] = []
        for doc, context in contexts:
            score = self._section_score(context, graph, doc)
            scored.append((score, (doc, context)))
        scored.sort(key=lambda x: x[0], reverse=True)
        hotspot_k = min(self.cfg.source_audit_hotspot_top_k, len(scored))
        selected = [item for _, item in scored[:hotspot_k]]
        remaining = [item for _, item in scored[hotspot_k:]]
        if self.cfg.source_audit_max_sections > 0:
            max_sections = self.cfg.source_audit_max_sections
        else:
            max_sections = max(hotspot_k, int(math.ceil(len(contexts) * self.cfg.source_audit_section_sample_ratio)))
        need_more = max(0, max_sections - len(selected))
        if need_more > 0 and remaining:
            rng = random.Random(42)
            if need_more >= len(remaining):
                selected.extend(remaining)
            else:
                selected.extend(rng.sample(remaining, need_more))
        return selected

    def _section_score(self, context: ExtractionContext, graph: KnowledgeGraph, doc: SimpleDocument) -> float:
        node_count = 0
        rel_count = 0
        for node in graph.nodes.values():
            sids = node.properties.get("source_section_uid") if node.properties else None
            if isinstance(sids, list):
                if context.section_uid in sids:
                    node_count += 1
            elif sids == context.section_uid:
                node_count += 1
        for rel in graph.relations.values():
            if rel.rel_type in STRUCTURAL_REL_TYPES:
                continue
            if rel.start_uid in graph.nodes:
                start = graph.nodes[rel.start_uid]
                sids = start.properties.get("source_section_uid") if start.properties else None
                if isinstance(sids, list):
                    if context.section_uid in sids:
                        rel_count += 1
                elif sids == context.section_uid:
                    rel_count += 1
        text = doc.page_content or ""
        cue_score = len(extract_code_blocks(text)) * 2 + len(find_shell_like_commands(text)) + len(extract_placeholders(text))
        return node_count + rel_count * 0.5 + cue_score

    def _build_payload(self, doc: SimpleDocument, context: ExtractionContext, graph: KnowledgeGraph) -> dict[str, Any]:
        text = doc.page_content or ""
        anchored_nodes: list[GraphNode] = []
        for node in graph.nodes.values():
            if node.kind in STRUCTURE_KINDS:
                continue
            if context.section_uid in _node_section_uids(node):
                anchored_nodes.append(node)
        anchored_uids = {node.uid for node in anchored_nodes}

        intra_section_relations: list[GraphRelation] = []
        cross_section_bridges: list[GraphRelation] = []
        for rel in graph.relations.values():
            if rel.rel_type in STRUCTURAL_REL_TYPES:
                continue
            scope = rel.properties.get("section_scope") or _classify_relation_scope(rel, graph)
            if rel.start_uid in anchored_uids and rel.end_uid in anchored_uids:
                intra_section_relations.append(rel)
            elif scope == "cross_section_bridge" and (rel.start_uid in anchored_uids or rel.end_uid in anchored_uids):
                cross_section_bridges.append(rel)

        section_score = self._section_score(context, graph, doc)
        return {
            "section": {
                "section_uid": context.section_uid,
                "section_name": context.section_name,
                "chapter_name": context.chapter_name,
                "title": context.title,
                "hierarchy_path": context.hierarchy_path,
                "chunk_uid": context.chunk_uid,
            },
            "section_profile": {
                "section_score": section_score,
                "text_length": len(text),
                "code_block_count": len(extract_code_blocks(text)),
                "inline_code_count": len(extract_inline_code(text)),
                "command_count": len(find_shell_like_commands(text)),
                "placeholder_count": len(extract_placeholders(text)),
            },
            "source_text": text[: self.cfg.llm_max_chars],
            "source_entity_units": _extract_source_entity_units(text),
            "source_template_units": _extract_source_template_units(text),
            "anchored_nodes": anchored_nodes,
            "intra_section_relations": intra_section_relations,
            "cross_section_bridges": cross_section_bridges,
        }

    def _has_complete_anchor(self, node: GraphNode, section_uid: str, chunk_uid: str, graph: KnowledgeGraph) -> bool:
        required = {
            (section_uid, "HAS_ENTITY", node.uid),
            (node.uid, "DOCUMENTED_IN", section_uid),
            (chunk_uid, "SUPPORTS_ENTITY", node.uid),
            (node.uid, "SUPPORTED_BY_TEXT", chunk_uid),
        }
        if node.kind == "ExampleTemplate":
            required.add((section_uid, "HAS_EXAMPLE", node.uid))
        return all(key in graph.relations for key in required)

    def _audit_payload(self, payload: dict[str, Any], graph: KnowledgeGraph) -> dict[str, Any]:
        section = payload["section"]
        section_uid = section["section_uid"]
        chunk_uid = section["chunk_uid"]
        text = payload["source_text"]
        source_entity_units: list[str] = payload["source_entity_units"]
        source_template_units: list[str] = payload["source_template_units"]
        anchored_nodes: list[GraphNode] = payload["anchored_nodes"]
        intra_section_relations: list[GraphRelation] = payload["intra_section_relations"]
        cross_section_bridges: list[GraphRelation] = payload["cross_section_bridges"]

        matched_entity_units: list[str] = []
        for unit in source_entity_units:
            if any(_node_matches_unit(node, unit) for node in anchored_nodes):
                matched_entity_units.append(unit)
        matched_entity_units = _dedupe_units(matched_entity_units)
        missing_entity_units = [u for u in source_entity_units if u not in set(matched_entity_units)]

        template_nodes = [n for n in anchored_nodes if n.kind in TEMPLATE_SUPPORT_KINDS]
        matched_template_units: list[str] = []
        for unit in source_template_units:
            if any(_node_matches_unit(node, unit) for node in template_nodes):
                matched_template_units.append(unit)
        matched_template_units = _dedupe_units(matched_template_units)
        missing_template_units = [u for u in source_template_units if u not in set(matched_template_units)]

        supported_node_uids: set[str] = set()
        unsupported_graph_items: list[str] = []
        for node in anchored_nodes:
            supported = any(_string_match(_clean_unit(unit), variant) for unit in source_entity_units + source_template_units for variant in _node_variants(node))
            supported = supported or _text_supports_node(text, node)
            if supported:
                supported_node_uids.add(node.uid)
            else:
                unsupported_graph_items.append(f"{node.uid} ('{compact_text(node.name, 80)}') is not lexically grounded by the audited section cues.")

        supported_relation_count = 0
        unsupported_intra_section_relations: list[str] = []
        invalid_anchor_items: list[str] = []

        valid_node_anchor_count = 0
        for node in anchored_nodes:
            if self._has_complete_anchor(node, section_uid, chunk_uid, graph):
                valid_node_anchor_count += 1
            else:
                invalid_anchor_items.append(f"Node {node.uid} ('{compact_text(node.name, 80)}') is missing one or more required section/chunk anchor relations.")

        for rel in intra_section_relations:
            start_ok = rel.start_uid in supported_node_uids
            end_ok = rel.end_uid in supported_node_uids
            if start_ok and end_ok:
                supported_relation_count += 1
            else:
                unsupported_intra_section_relations.append(_relation_display(rel, graph))
            if rel.properties.get("section_scope") != "intra_section":
                invalid_anchor_items.append(f"Relation {_relation_display(rel, graph)} should be marked as intra_section but is labeled '{rel.properties.get('section_scope', '')}'.")

        bridge_records: list[dict[str, Any]] = []
        valid_bridge_count = 0
        anchored_uids = {node.uid for node in anchored_nodes}
        for rel in cross_section_bridges:
            start_in = rel.start_uid in anchored_uids
            end_in = rel.end_uid in anchored_uids
            valid_scope = rel.properties.get("section_scope") == "cross_section_bridge"
            valid_membership = start_in ^ end_in
            if valid_scope and valid_membership:
                valid_bridge_count += 1
            else:
                invalid_anchor_items.append(f"Bridge {_relation_display(rel, graph)} violates cross-section bridge invariants.")
            bridge_records.append(
                {
                    "relation": _relation_display(rel, graph),
                    "start_uid": rel.start_uid,
                    "end_uid": rel.end_uid,
                    "rel_type": rel.rel_type,
                    "section_scope": rel.properties.get("section_scope"),
                    "start_section_uids": rel.properties.get("start_section_uids", []),
                    "end_section_uids": rel.properties.get("end_section_uids", []),
                }
            )

        entity_unit_recall = len(matched_entity_units) / max(len(source_entity_units), 1)
        template_unit_recall = len(matched_template_units) / max(len(source_template_units), 1)
        intra_section_relation_grounding = supported_relation_count / max(len(intra_section_relations), 1)

        total_anchor_items = len(anchored_nodes) + len(intra_section_relations) + len(cross_section_bridges)
        valid_anchor_items = valid_node_anchor_count + sum(1 for rel in intra_section_relations if rel.properties.get("section_scope") == "intra_section") + valid_bridge_count
        anchor_integrity_score = valid_anchor_items / max(total_anchor_items, 1)

        output = {
            "audit_method": "deterministic_section_unit_audit_v2",
            "source_entity_unit_count": len(source_entity_units),
            "graph_anchored_node_count": len(anchored_nodes),
            "matched_source_entity_units": matched_entity_units,
            "missing_source_entity_units": missing_entity_units,
            "source_template_unit_count": len(source_template_units),
            "graph_template_support_node_count": len(template_nodes),
            "matched_source_template_units": matched_template_units,
            "missing_source_template_units": missing_template_units,
            "intra_section_relation_count": len(intra_section_relations),
            "supported_intra_section_relation_count": supported_relation_count,
            "unsupported_intra_section_relations": unsupported_intra_section_relations,
            "cross_section_bridge_count": len(cross_section_bridges),
            "cross_section_bridges": bridge_records,
            "invalid_anchor_items": invalid_anchor_items,
            "unsupported_graph_items": unsupported_graph_items,
            "entity_unit_recall": entity_unit_recall,
            "template_unit_recall": template_unit_recall,
            "intra_section_relation_grounding": intra_section_relation_grounding,
            "anchor_integrity_score": anchor_integrity_score,
            # Backward-compatible aliases retained for downstream scripts.
            "missing_entities": missing_entity_units,
            "missing_templates": missing_template_units,
            "missing_relations": unsupported_intra_section_relations,
            "missing_anchors": invalid_anchor_items,
            "entity_coverage": entity_unit_recall,
            "template_coverage": template_unit_recall,
            "relation_coverage": intra_section_relation_grounding,
            "anchor_integrity": anchor_integrity_score,
            "notes": [
                "Coverage-like scores are deterministic unit-based metrics; no LLM scoring is used in source_grounded_omission_audit.",
                "Cross-section relations are explicitly labeled via relation.properties.section_scope = 'cross_section_bridge'.",
            ],
        }
        return output

    def _aggregate(self, records: list[SectionAuditRecord], total_sections: int, audited_sections: int) -> dict[str, Any]:
        if not records:
            return {
                "scope": "source_grounded_omission_audit",
                "method": "deterministic_section_unit_audit_v2",
                "total_sections": total_sections,
                "audited_sections": audited_sections,
                "records": [],
                "summary": {},
            }

        def avg(key: str) -> float:
            vals = [float(r.output.get(key, 0.0) or 0.0) for r in records]
            return sum(vals) / len(vals) if vals else 0.0

        summary = {
            "avg_entity_unit_recall": avg("entity_unit_recall"),
            "avg_template_unit_recall": avg("template_unit_recall"),
            "avg_intra_section_relation_grounding": avg("intra_section_relation_grounding"),
            "avg_anchor_integrity_score": avg("anchor_integrity_score"),
            # backward-compatible aliases
            "avg_entity_coverage": avg("entity_unit_recall"),
            "avg_template_coverage": avg("template_unit_recall"),
            "avg_relation_coverage": avg("intra_section_relation_grounding"),
            "avg_anchor_integrity": avg("anchor_integrity_score"),
            "missing_entity_count": sum(len(r.output.get("missing_source_entity_units", [])) for r in records),
            "missing_template_count": sum(len(r.output.get("missing_source_template_units", [])) for r in records),
            "unsupported_relation_count": sum(len(r.output.get("unsupported_intra_section_relations", [])) for r in records),
            "invalid_anchor_item_count": sum(len(r.output.get("invalid_anchor_items", [])) for r in records),
            "unsupported_item_count": sum(len(r.output.get("unsupported_graph_items", [])) for r in records),
            "cross_section_bridge_count": sum(len(r.output.get("cross_section_bridges", [])) for r in records),
        }
        return {
            "scope": "source_grounded_omission_audit",
            "method": "deterministic_section_unit_audit_v2",
            "metric_definitions": {
                "entity_unit_recall": "Matched explicit source entity units divided by all extracted explicit source entity units for the audited section.",
                "template_unit_recall": "Matched explicit source template units divided by all extracted explicit source template units for the audited section.",
                "intra_section_relation_grounding": "Fraction of intra-section graph relations whose two endpoint nodes are both lexically supported by the source section.",
                "anchor_integrity_score": "Fraction of section-view items (anchored nodes + intra-section relations + cross-section bridges) that satisfy anchor and scope invariants.",
                "cross_section_bridge": "A non-structural relation whose endpoint section-anchor sets are disjoint; such relations are explicitly marked via relation.properties.section_scope = 'cross_section_bridge'.",
                "deprecated_aliases": {
                    "entity_coverage": "Use entity_unit_recall.",
                    "template_coverage": "Use template_unit_recall.",
                    "relation_coverage": "Use intra_section_relation_grounding.",
                    "anchor_integrity": "Use anchor_integrity_score.",
                },
            },
            "total_sections": total_sections,
            "audited_sections": audited_sections,
            "records": [
                {
                    "section_uid": r.section_uid,
                    "section_name": r.section_name,
                    "section_score": r.score,
                    **r.output,
                }
                for r in records
            ],
            "summary": summary,
        }

    def _write_report(self, report: dict[str, Any]) -> None:
        run_dir = _make_run_dir(Path(self.cfg.output_dir))
        base = run_dir / "audit_reports"
        base.mkdir(parents=True, exist_ok=True)
        (base / "source_grounded_omission_audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
