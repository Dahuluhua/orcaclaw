from __future__ import annotations

from collections import defaultdict

from orca_kg.extractors.graph_adapter import repair_bidirectional_anchors
from orca_kg.extractors.relation_semantics import enrich_relation_label, normalize_relation_label
from orca_kg.extractors.type_rules import (
    SYNTAX_KINDS,
    TEMPLATE_KINDS,
    choose_canonical_node,
    guess_better_kind,
    is_file_like,
    is_placeholder,
    normalize_lower,
    syntax_kind_priority,
)
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph


STRUCTURE_KINDS = {"Manual", "Chapter", "Section", "Chunk"}


class GlobalFusionService:
    """Conservative global fusion.

    This service should only do low-risk global cleanup:
    - obvious type normalization
    - deterministic duplicate merges
    - redirect relations when merging
    - remove dangling/self-loop/exact duplicate relations

    It should NOT aggressively judge semantic relation correctness.
    Unclear semantic conflicts are left to the global LLM judge.
    """

    def __init__(self) -> None:
        # Maps merged source UIDs to their surviving canonical UID when one is
        # known. Relation judgements are produced from a pre-merge candidate
        # snapshot, so first-round conflict resolution can otherwise make
        # accepted relation endpoints appear as missing.
        self._canonical_uid_map: dict[str, str] = {}

    @staticmethod
    def _split_pair_id(pair_id: str) -> tuple[str, str] | None:
        parts = [p.strip() for p in str(pair_id or "").split("||") if p.strip()]
        if len(parts) != 2:
            return None
        return parts[0], parts[1]

    def _record_uid_mapping(self, source_uid: str, target_uid: str) -> None:
        source_uid = str(source_uid or "").strip()
        target_uid = str(target_uid or "").strip()
        if not source_uid or not target_uid or source_uid == target_uid:
            return
        self._canonical_uid_map[source_uid] = target_uid

    def canonicalize_uid(self, graph: KnowledgeGraph, uid: str) -> str:
        """Return the current surviving UID for a possibly merged endpoint."""
        current = str(uid or "").strip()
        seen: set[str] = set()
        for _ in range(32):
            if not current or current in seen:
                break
            if current in graph.nodes:
                return current
            seen.add(current)
            nxt = self._canonical_uid_map.get(current)
            if not nxt or nxt == current:
                break
            current = nxt
        return current

    def consolidate(self, graph: KnowledgeGraph, *, repair_anchors: bool = True) -> dict[str, int | bool]:
        """Run deterministic global cleanup.

        The old implementation redirected relations inside every single UID merge,
        which made this stage O(number_of_merges * number_of_relations).  The
        merge-heavy passes below now collect merge pairs and redirect relations
        once per pass.  The returned stats are used only for logging/diagnostics.
        """
        stats: dict[str, int | bool] = {}
        stats["nodes_before"] = len(graph.nodes)
        stats["rels_before"] = len(graph.relations)
        stats["kind_changes_or_drops"] = self._normalize_kinds(graph)
        stats["placeholder_merges"] = self._resolve_placeholder_conflicts(graph)
        stats["syntax_merges"] = self._resolve_obvious_syntax_conflicts(graph)
        stats["template_context_edges"] = self._merge_template_semantic_duplicates(graph)
        stats["same_kind_merges"] = self._merge_exact_same_kind_duplicates(graph)
        self._cleanup_relation_duplicates_only(graph)
        if repair_anchors:
            repair_bidirectional_anchors(graph, None)
        stats["anchor_repair"] = bool(repair_anchors)
        stats["nodes_after"] = len(graph.nodes)
        stats["rels_after"] = len(graph.relations)
        return stats

    def finalize(self, graph: KnowledgeGraph, *, repair_anchors: bool = True) -> dict[str, int | bool]:
        stats: dict[str, int | bool] = {"rels_before": len(graph.relations)}
        self._cleanup_relation_duplicates_only(graph)
        if repair_anchors:
            repair_bidirectional_anchors(graph, None)
        stats["anchor_repair"] = bool(repair_anchors)
        stats["rels_after"] = len(graph.relations)
        return stats

    def apply_judge_resolutions(self, graph: KnowledgeGraph, resolutions: list[dict]) -> tuple[bool, set[str]]:
        changed = False
        suppress: set[str] = set()
        for item in resolutions:
            normalized_name = item.get("normalized_name", "")
            decision = item.get("decision", "")
            if decision in {"keep_separate", "suppress_warning"}:
                if normalized_name:
                    suppress.add(normalized_name)
                continue

            for retype in item.get("retypes", []):
                uid = retype.get("uid")
                new_kind = retype.get("new_kind")
                if uid in graph.nodes and new_kind and graph.nodes[uid].kind != new_kind:
                    graph.nodes[uid].kind = new_kind
                    changed = True

            canonical_uid = item.get("canonical_uid")
            canonical_kind = item.get("canonical_kind")
            if canonical_uid and canonical_uid in graph.nodes and canonical_kind:
                if graph.nodes[canonical_uid].kind != canonical_kind:
                    graph.nodes[canonical_uid].kind = canonical_kind
                    changed = True

            for drop_uid in item.get("drop_uids", []):
                if drop_uid in graph.nodes:
                    self._drop_uid(graph, drop_uid)
                    changed = True

            if canonical_uid and canonical_uid in graph.nodes:
                for merge_uid in item.get("merge_uids", []):
                    if merge_uid in graph.nodes and merge_uid != canonical_uid:
                        self._merge_uid(graph, merge_uid, canonical_uid)
                        changed = True

        if changed:
            self.consolidate(graph)
        return changed, suppress


    def apply_relation_judgements(self, graph: KnowledgeGraph, judgements: list[dict]) -> bool:
        changed, _stats = self.apply_relation_judgements_with_stats(graph, judgements)
        return changed

    def apply_relation_judgements_with_stats(self, graph: KnowledgeGraph, judgements: list[dict]) -> tuple[bool, dict[str, int]]:
        stats: dict[str, int] = {
            "input_judgements": len(judgements or []),
            "none": 0,
            "accepted_decisions": 0,
            "relations_added": 0,
            "a_to_b_added": 0,
            "b_to_a_added": 0,
            "already_existing": 0,
            "directional_without_reltype": 0,
            "invalid_pair_id": 0,
            "missing_nodes": 0,
            "invalid_decision": 0,
            "canonicalized_endpoints": 0,
            "self_after_canonicalization": 0,
        }
        changed = False
        existing_keys = set(graph.relations.keys())

        def add_edge(start_uid: str, end_uid: str, raw_rel_type: str | None, reason: str, direction_key: str) -> None:
            nonlocal changed
            if not raw_rel_type:
                stats["directional_without_reltype"] += 1
                return
            rel_type = enrich_relation_label(graph.nodes[start_uid], graph.nodes[end_uid], raw_rel_type)
            rel = GraphRelation(
                start_uid=start_uid,
                end_uid=end_uid,
                rel_type=rel_type,
                properties={"via": "global_relation_judge", "reason": reason},
            )
            if rel.dedup_key in existing_keys:
                stats["already_existing"] += 1
                graph.add_relation(rel)
                return
            graph.add_relation(rel)
            existing_keys.add(rel.dedup_key)
            stats["relations_added"] += 1
            stats[direction_key] += 1
            changed = True

        for item in judgements or []:
            parsed = self._split_pair_id(str(item.get("pair_id", "")))
            if parsed is None:
                stats["invalid_pair_id"] += 1
                continue
            raw_a_uid, raw_b_uid = parsed
            decision = str(item.get("decision", "none") or "none")
            if decision == "none":
                stats["none"] += 1
                continue
            if decision not in {"a_to_b", "b_to_a", "bidirectional"}:
                stats["invalid_decision"] += 1
                continue

            a_uid = self.canonicalize_uid(graph, raw_a_uid)
            b_uid = self.canonicalize_uid(graph, raw_b_uid)
            if a_uid != raw_a_uid:
                stats["canonicalized_endpoints"] += 1
            if b_uid != raw_b_uid:
                stats["canonicalized_endpoints"] += 1
            if not a_uid or not b_uid or a_uid not in graph.nodes or b_uid not in graph.nodes:
                stats["missing_nodes"] += 1
                continue
            if a_uid == b_uid:
                stats["self_after_canonicalization"] += 1
                continue

            stats["accepted_decisions"] += 1
            reason = str(item.get("reason", "") or "")
            if decision in {"a_to_b", "bidirectional"}:
                add_edge(a_uid, b_uid, item.get("a_to_b_rel_type"), reason, "a_to_b_added")
            if decision in {"b_to_a", "bidirectional"}:
                add_edge(b_uid, a_uid, item.get("b_to_a_rel_type"), reason, "b_to_a_added")

        if changed:
            self._cleanup_relation_duplicates_only(graph)
        return changed, stats

    def _normalize_kinds(self, graph: KnowledgeGraph) -> int:
        changed = 0
        for node in list(graph.nodes.values()):
            decision = guess_better_kind(node)
            if not decision.keep:
                self._drop_uid(graph, node.uid)
                changed += 1
                continue
            if decision.new_kind and decision.new_kind != node.kind:
                node.kind = decision.new_kind
                node.families.add(decision.new_kind.lower().replace("syntax", "syntax"))
                changed += 1
        return changed

    def _resolve_placeholder_conflicts(self, graph: KnowledgeGraph) -> int:
        groups = self._group_nodes(graph)
        merge_pairs: list[tuple[str, str]] = []
        for _, nodes in groups.items():
            if not nodes or not is_placeholder(nodes[0].name):
                continue
            canonical = next((n for n in nodes if n.kind == "TemplateVariable"), None)
            if canonical is None:
                canonical = choose_canonical_node(nodes)
                canonical.kind = "TemplateVariable"
            for node in list(nodes):
                if node.uid == canonical.uid:
                    continue
                if node.kind in {"SyntaxParameter", "Concept", "TemplateVariable"}:
                    merge_pairs.append((node.uid, canonical.uid))
        return self._merge_pairs_batch(graph, merge_pairs)

    def _resolve_obvious_syntax_conflicts(self, graph: KnowledgeGraph) -> int:
        groups = self._group_nodes(graph)
        merge_pairs: list[tuple[str, str]] = []
        for norm_name, nodes in groups.items():
            syntax_nodes = [n for n in nodes if n.kind in SYNTAX_KINDS]
            if not syntax_nodes:
                continue

            priority = syntax_kind_priority(norm_name)
            if priority and priority[0] == "DROP":
                # remove purely noisy punctuation-like nodes such as bare '*'
                for node in list(syntax_nodes):
                    self._drop_uid(graph, node.uid)
                continue

            canonical = None
            target_kind = None
            for preferred in priority:
                found = next((n for n in syntax_nodes if n.kind == preferred), None)
                if found is not None:
                    canonical = found
                    target_kind = preferred
                    break
            if canonical is None:
                canonical = choose_canonical_node(syntax_nodes)
                target_kind = canonical.kind

            # Very obvious file-like names should not stay as syntax main nodes.
            if is_file_like(norm_name):
                file_node = next((n for n in nodes if n.kind == "FileType"), None)
                if file_node is None:
                    canonical.kind = "FileType"
                    file_node = canonical
                for node in list(nodes):
                    if node.uid != file_node.uid and node.kind in SYNTAX_KINDS:
                        merge_pairs.append((node.uid, file_node.uid))
                continue

            canonical.kind = target_kind
            for node in list(nodes):
                if node.uid == canonical.uid:
                    continue
                if node.kind in SYNTAX_KINDS:
                    merge_pairs.append((node.uid, canonical.uid))
        return self._merge_pairs_batch(graph, merge_pairs)

    def _merge_template_semantic_duplicates(self, graph: KnowledgeGraph) -> int:
        groups = self._group_nodes(graph)
        added = 0
        for _, nodes in groups.items():
            semantic_nodes = [
                n for n in nodes
                if n.kind not in TEMPLATE_KINDS and n.kind not in SYNTAX_KINDS and n.kind not in STRUCTURE_KINDS
            ]
            if len(semantic_nodes) <= 1:
                continue
            contentish = [n for n in semantic_nodes if "content" in n.families]
            templateish = [n for n in semantic_nodes if "template" in n.families]
            if contentish and templateish:
                canonical = choose_canonical_node(contentish)
                for node in list(templateish):
                    if node.uid == canonical.uid:
                        continue
                    # Preserve template/content dual views when they carry different explanatory roles.
                    before = len(graph.relations)
                    graph.add_relation(GraphRelation(start_uid=node.uid, end_uid=canonical.uid, rel_type="SHARES_TEMPLATE_CONTEXT"))
                    if len(graph.relations) > before:
                        added += 1
        return added

    def _merge_exact_same_kind_duplicates(self, graph: KnowledgeGraph) -> int:
        groups = defaultdict(list)
        for node in graph.nodes.values():
            groups[(normalize_lower(node.name), node.kind)].append(node)
        merge_pairs: list[tuple[str, str]] = []
        for nodes in groups.values():
            if len(nodes) <= 1:
                continue
            canonical = choose_canonical_node(nodes)
            for node in list(nodes):
                if node.uid != canonical.uid:
                    merge_pairs.append((node.uid, canonical.uid))
        return self._merge_pairs_batch(graph, merge_pairs)

    def _cleanup_relation_duplicates_only(self, graph: KnowledgeGraph) -> None:
        kept: dict[tuple[str, str, str], GraphRelation] = {}
        for rel in graph.relations.values():
            start = graph.nodes.get(rel.start_uid)
            end = graph.nodes.get(rel.end_uid)
            if not start or not end:
                continue
            if rel.start_uid == rel.end_uid:
                continue
            rel.rel_type = normalize_relation_label(rel.rel_type)
            kept[rel.dedup_key] = rel
        graph.relations = kept

    def _group_nodes(self, graph: KnowledgeGraph) -> dict[str, list[GraphNode]]:
        groups: dict[str, list[GraphNode]] = defaultdict(list)
        for node in graph.nodes.values():
            groups[normalize_lower(node.name)].append(node)
        return groups

    def _merge_pairs_batch(self, graph: KnowledgeGraph, merge_pairs: list[tuple[str, str]]) -> int:
        """Merge many source UIDs into canonical targets with one relation rewrite.

        This avoids the old O(number_of_merges * number_of_relations) behavior.
        The function is intentionally conservative: invalid pairs and pairs whose
        target has already disappeared are ignored.
        """
        if not merge_pairs:
            return 0
        mapping: dict[str, str] = {}
        merged = 0
        for source_uid, target_uid in merge_pairs:
            if source_uid == target_uid:
                continue
            if source_uid in mapping:
                continue
            source = graph.nodes.get(source_uid)
            target = graph.nodes.get(target_uid)
            if not source or not target:
                continue
            target.merge(source)
            del graph.nodes[source_uid]
            mapping[source_uid] = target_uid
            self._record_uid_mapping(source_uid, target_uid)
            merged += 1
        if not mapping:
            return 0
        new_relations: dict[tuple[str, str, str], GraphRelation] = {}
        for rel in graph.relations.values():
            rel.start_uid = mapping.get(rel.start_uid, rel.start_uid)
            rel.end_uid = mapping.get(rel.end_uid, rel.end_uid)
            if rel.start_uid == rel.end_uid:
                continue
            if rel.start_uid not in graph.nodes or rel.end_uid not in graph.nodes:
                continue
            new_relations[rel.dedup_key] = rel
        graph.relations = new_relations
        return merged

    def _merge_uid(self, graph: KnowledgeGraph, source_uid: str, target_uid: str) -> None:
        if source_uid == target_uid:
            return
        source = graph.nodes.get(source_uid)
        target = graph.nodes.get(target_uid)
        if not source or not target:
            return
        target.merge(source)
        del graph.nodes[source_uid]
        self._record_uid_mapping(source_uid, target_uid)
        new_relations: dict[tuple[str, str, str], GraphRelation] = {}
        for rel in graph.relations.values():
            if rel.start_uid == source_uid:
                rel.start_uid = target_uid
            if rel.end_uid == source_uid:
                rel.end_uid = target_uid
            if rel.start_uid == rel.end_uid:
                continue
            if rel.start_uid not in graph.nodes or rel.end_uid not in graph.nodes:
                continue
            new_relations[rel.dedup_key] = rel
        graph.relations = new_relations

    def _drop_uid(self, graph: KnowledgeGraph, uid: str) -> None:
        if uid not in graph.nodes:
            return
        del graph.nodes[uid]
        graph.relations = {
            key: rel for key, rel in graph.relations.items()
            if rel.start_uid != uid and rel.end_uid != uid
        }
