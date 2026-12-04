from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from orca_kg.config import DemoConfig
from orca_kg.extractors.graph_adapter import repair_bidirectional_anchors
from orca_kg.extractors.pairwise_similarity import PairRelationCandidate, select_global_relation_candidates
from orca_kg.extractors.type_rules import (
    STRUCTURE_KINDS,
    SYNTAX_KINDS,
    TEMPLATE_KINDS,
    acceptable_multi_kind_set,
    normalize_lower,
)
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.schemas import GraphNode, KnowledgeGraph


@dataclass
class ConflictCandidate:
    uid: str
    kind: str
    name: str
    families: list[str]
    source_section: str
    description: str
    evidence: str
    neighbors: list[str] = field(default_factory=list)


@dataclass
class GlobalConflict:
    normalized_name: str
    issue_type: str
    candidates: list[ConflictCandidate]
    summary: str


@dataclass
class GlobalValidationResult:
    warnings: list[str]
    conflicts: list[GlobalConflict]


class GlobalValidator:
    def __init__(self, cfg: DemoConfig | None = None, llm_client: OpenAILLMClient | None = None) -> None:
        self.cfg = cfg
        self.llm_client = llm_client

    def collect_conflicts(self, graph: KnowledgeGraph, suppressed_names: set[str] | None = None) -> list[GlobalConflict]:
        suppressed_names = suppressed_names or set()
        # The agent already repairs anchors after pre-global build and after graph
        # mutations. Re-running full anchor repair at every screening entry is a
        # costly all-node pass, so keep it opt-in for defensive/debug runs.
        if self.cfg is not None and getattr(self.cfg, "enable_global_screening_anchor_repair", False):
            repair_bidirectional_anchors(graph, None)

        by_name: dict[str, list[GraphNode]] = {}
        for node in graph.nodes.values():
            norm = normalize_lower(node.name)
            if not norm or norm in suppressed_names:
                continue
            by_name.setdefault(norm, []).append(node)

        conflicts: list[GlobalConflict] = []
        neighbor_summary_map: dict[str, list[str]] | None = None

        def get_neighbor_summary_map() -> dict[str, list[str]]:
            nonlocal neighbor_summary_map
            if neighbor_summary_map is None:
                neighbor_summary_map = self._build_neighbor_summary_map(graph)
            return neighbor_summary_map

        for norm_name, nodes in by_name.items():
            kinds = {n.kind for n in nodes}
            if len(kinds) > 2 and not acceptable_multi_kind_set(kinds):
                conflicts.append(
                    self._build_conflict(
                        graph,
                        norm_name,
                        nodes,
                        "multi_kind_name",
                        f"same name spans multiple node types: {norm_name} -> {sorted(kinds)}",
                        neighbor_summary_map=get_neighbor_summary_map(),
                    )
                )
                continue

            semantic_nodes = [
                n for n in nodes
                if n.kind not in STRUCTURE_KINDS and n.kind not in TEMPLATE_KINDS and n.kind not in SYNTAX_KINDS
            ]
            if len(semantic_nodes) > 1:
                families = {fam for n in semantic_nodes for fam in n.families}
                if "content" in families and "template" in families:
                    conflicts.append(
                        self._build_conflict(
                            graph,
                            norm_name,
                            semantic_nodes,
                            "template_content_duplicate",
                            f"template/content duplicate semantic nodes remain: {norm_name}",
                            neighbor_summary_map=get_neighbor_summary_map(),
                        )
                    )
                    continue

            for node in nodes:
                lowered = normalize_lower(node.name)
                if node.kind == "Program" and any(token in lowered for token in ("forum", "repository")):
                    conflicts.append(
                        self._build_conflict(
                            graph,
                            norm_name,
                            [node],
                            "suspicious_program_type",
                            f"program-like typing may be wrong: {node.name}",
                            neighbor_summary_map=get_neighbor_summary_map(),
                        )
                    )
                    break
        return conflicts

    def collect_relation_candidates(
        self,
        graph: KnowledgeGraph,
        rejected_pairs: set[tuple[str, str]] | None = None,
        conflict_uids: set[str] | None = None,
    ) -> list[PairRelationCandidate]:
        if self.cfg is None or self.llm_client is None:
            return []
        if getattr(self.cfg, "enable_global_screening_anchor_repair", False):
            repair_bidirectional_anchors(graph, None)
        return select_global_relation_candidates(
            graph,
            self.llm_client,
            self.cfg,
            label="global",
            rejected_pairs=rejected_pairs,
            conflict_uids=conflict_uids,
        )

    def validate_graph(self, graph: KnowledgeGraph, suppressed_names: set[str] | None = None) -> GlobalValidationResult:
        conflicts = self.collect_conflicts(graph, suppressed_names=suppressed_names)
        warnings = [f"[GlobalValidator] {conflict.summary}" for conflict in conflicts]
        return GlobalValidationResult(warnings=warnings, conflicts=conflicts)

    def _build_conflict(
        self,
        graph: KnowledgeGraph,
        normalized_name: str,
        nodes: Iterable[GraphNode],
        issue_type: str,
        summary: str,
        neighbor_summary_map: dict[str, list[str]] | None = None,
    ) -> GlobalConflict:
        candidates: list[ConflictCandidate] = []
        for node in nodes:
            candidates.append(
                ConflictCandidate(
                    uid=node.uid,
                    kind=node.kind,
                    name=node.name,
                    families=sorted(node.families),
                    source_section=str(node.properties.get("source_section", "")),
                    description=str(node.properties.get("description", ""))[:220],
                    evidence=str(node.properties.get("evidence", ""))[:240],
                    neighbors=self._neighbor_summary(graph, node.uid, neighbor_summary_map=neighbor_summary_map),
                )
            )
        return GlobalConflict(normalized_name=normalized_name, issue_type=issue_type, candidates=candidates, summary=summary)

    def _build_neighbor_summary_map(self, graph: KnowledgeGraph, limit: int = 8) -> dict[str, list[str]]:
        """Build first-neighbor summaries once for conflict payloads.

        The previous conflict payload builder scanned all relations for each
        conflict node. On large pre-global graphs this can dominate the
        conflict scan stage when many duplicate names are present. This map
        preserves insertion-order semantics while doing one pass over relations.
        """
        out: dict[str, list[str]] = {}
        for rel in graph.relations.values():
            if rel.start_uid in graph.nodes and rel.end_uid in graph.nodes:
                start_lines = out.setdefault(rel.start_uid, [])
                if len(start_lines) < limit:
                    nbr = graph.nodes[rel.end_uid]
                    start_lines.append(f"{rel.rel_type} -> {nbr.kind}:{nbr.name}")
                end_lines = out.setdefault(rel.end_uid, [])
                if len(end_lines) < limit:
                    nbr = graph.nodes[rel.start_uid]
                    end_lines.append(f"{nbr.kind}:{nbr.name} -> {rel.rel_type}")
        return out

    def _neighbor_summary(self, graph: KnowledgeGraph, uid: str, neighbor_summary_map: dict[str, list[str]] | None = None) -> list[str]:
        if neighbor_summary_map is not None:
            return list(neighbor_summary_map.get(uid, [])[:8])
        lines: list[str] = []
        for rel in graph.relations.values():
            if rel.start_uid == uid and rel.end_uid in graph.nodes:
                nbr = graph.nodes[rel.end_uid]
                lines.append(f"{rel.rel_type} -> {nbr.kind}:{nbr.name}")
            elif rel.end_uid == uid and rel.start_uid in graph.nodes:
                nbr = graph.nodes[rel.start_uid]
                lines.append(f"{nbr.kind}:{nbr.name} -> {rel.rel_type}")
            if len(lines) >= 8:
                break
        return lines
