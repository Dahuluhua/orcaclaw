from __future__ import annotations

from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict

from orca_kg.config import DemoConfig
from orca_kg.extractors.base import ExtractionContext
from orca_kg.extractors.graph_adapter import anchor_subgraph, repair_bidirectional_anchors
from orca_kg.extractors.pairwise_similarity import select_local_relation_candidates
from orca_kg.extractors.type_rules import choose_canonical_node, guess_better_kind, normalize_lower
from orca_kg.extractors.relation_semantics import enrich_relation_label, normalize_relation_label
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.llm_schemas import PairRelationBatchOutput
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph


class FusionService:
    """Local section-level fusion with LLM-assisted relation augmentation."""

    def __init__(self, cfg: DemoConfig, llm_client: OpenAILLMClient | None) -> None:
        self.cfg = cfg
        self.llm_client = llm_client

    def merge(self, graphs: list[KnowledgeGraph], context: ExtractionContext | None = None) -> KnowledgeGraph:
        merged = KnowledgeGraph()
        for graph in graphs:
            merged.merge_graph(graph)
        self._canonicalize_alias_nodes(merged)
        self._normalize_kinds(merged)
        self._dedupe_cross_kind_duplicates(merged)
        self._cleanup_relations_conservatively(merged)
        self._add_cross_links(merged)
        if context is not None:
            anchor_subgraph(merged, context)
        self._augment_relations_with_llm(merged, context=context)
        if context is not None:
            anchor_subgraph(merged, context)
        repair_bidirectional_anchors(merged, context)
        self._cleanup_relations_conservatively(merged)
        return merged

    def _canonicalize_alias_nodes(self, graph: KnowledgeGraph) -> None:
        for node in graph.nodes.values():
            aliases = node.properties.get("aliases")
            if aliases is None:
                continue
            if isinstance(aliases, str):
                node.properties["aliases"] = [aliases]

    def _normalize_kinds(self, graph: KnowledgeGraph) -> None:
        old_to_new: dict[str, str] = {}
        new_nodes: dict[str, GraphNode] = {}

        for uid, node in list(graph.nodes.items()):
            decision = guess_better_kind(node)
            if not decision.keep:
                old_to_new[uid] = ""
                continue
            if decision.new_kind and decision.new_kind != node.kind:
                node.kind = decision.new_kind
                node.families.discard("syntax")
                node.families.discard("content")
                node.families.discard("template")
                if node.kind.startswith("Syntax"):
                    node.families.add("syntax")
                elif node.kind in {"ExampleTemplate", "TemplateVariable", "UseCase"}:
                    node.families.add("template")
                else:
                    node.families.add("content")
            if uid in new_nodes:
                new_nodes[uid].merge(node)
            else:
                new_nodes[uid] = node
            old_to_new[uid] = uid

        graph.nodes = {uid: node for uid, node in new_nodes.items() if old_to_new.get(uid, uid) != ""}

        new_rels: dict[tuple[str, str, str], GraphRelation] = {}
        for rel in graph.relations.values():
            if old_to_new.get(rel.start_uid, rel.start_uid) == "" or old_to_new.get(rel.end_uid, rel.end_uid) == "":
                continue
            rel.start_uid = old_to_new.get(rel.start_uid, rel.start_uid)
            rel.end_uid = old_to_new.get(rel.end_uid, rel.end_uid)
            if rel.start_uid not in graph.nodes or rel.end_uid not in graph.nodes:
                continue
            rel.rel_type = normalize_relation_label(rel.rel_type)
            new_rels[rel.dedup_key] = rel
        graph.relations = new_rels

    def _dedupe_cross_kind_duplicates(self, graph: KnowledgeGraph) -> None:
        by_name: dict[str, list[GraphNode]] = defaultdict(list)
        for node in graph.nodes.values():
            by_name[normalize_lower(node.name)].append(node)

        redirect: dict[str, str] = {}
        for _, nodes in by_name.items():
            if len(nodes) <= 1:
                continue
            canonical = choose_canonical_node(nodes)
            for node in nodes:
                if node.uid == canonical.uid:
                    continue
                if node.kind == canonical.kind:
                    redirect[node.uid] = canonical.uid
                elif node.kind == "Concept" and canonical.kind in {"EnvironmentVariable", "FileType", "Program", "Module"}:
                    redirect[node.uid] = canonical.uid
                elif canonical.kind == "Concept" and node.kind in {"EnvironmentVariable", "FileType", "Program", "Module"}:
                    redirect[canonical.uid] = node.uid
                elif node.kind.startswith("Syntax") and canonical.kind.startswith("Syntax"):
                    redirect[node.uid] = canonical.uid

        if not redirect:
            return

        for old_uid, new_uid in list(redirect.items()):
            if old_uid == new_uid or old_uid not in graph.nodes or new_uid not in graph.nodes:
                continue
            graph.nodes[new_uid].merge(graph.nodes[old_uid])
            del graph.nodes[old_uid]

        new_relations: dict[tuple[str, str, str], GraphRelation] = {}
        for rel in graph.relations.values():
            rel.start_uid = redirect.get(rel.start_uid, rel.start_uid)
            rel.end_uid = redirect.get(rel.end_uid, rel.end_uid)
            if rel.start_uid == rel.end_uid:
                continue
            if rel.start_uid not in graph.nodes or rel.end_uid not in graph.nodes:
                continue
            new_relations[rel.dedup_key] = rel
        graph.relations = new_relations

    def _cleanup_relations_conservatively(self, graph: KnowledgeGraph) -> None:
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

    def _add_cross_links(self, graph: KnowledgeGraph) -> None:
        section_examples: dict[str, set[str]] = defaultdict(set)
        section_entities: dict[str, set[str]] = defaultdict(set)
        example_targets: dict[str, set[str]] = defaultdict(set)

        for rel in graph.relations.values():
            if rel.rel_type == "HAS_EXAMPLE":
                section_examples[rel.start_uid].add(rel.end_uid)
            elif rel.rel_type in {
                "MENTIONS_CONCEPT", "DOCUMENTS", "REQUIRES_ENV", "SUPPORTED_ON",
                "DEPENDS_ON", "PART_OF_WORKFLOW", "SOLVED_BY", "RECOMMENDS",
                "WARNS_ABOUT", "CAUSES", "ASSOCIATED_WITH", "REFINES",
                "STRONGLY_ASSOCIATED_WITH", "RELATED_TO", "CO_OCCURS_WITH"
            }:
                section_entities[rel.start_uid].add(rel.end_uid)
            elif rel.rel_type in {"USES_COMMAND", "USES_OPTION", "USES_PARAMETER", "SHOWS_CONCEPT", "SUITABLE_FOR", "HAS_VARIABLE"}:
                example_targets[rel.start_uid].add(rel.end_uid)

        semantic_kinds = {"Concept", "Module", "Program", "Platform", "Problem", "Solution", "Recommendation", "Warning", "WorkflowStep", "FileType", "EnvironmentVariable", "UseCase"}
        syntax_kinds = {"SyntaxCommand", "SyntaxBlock", "SyntaxOption", "SyntaxParameter", "SyntaxPattern", "SyntaxKeyword"}

        for section_uid, examples in section_examples.items():
            entity_uids = section_entities.get(section_uid, set())
            for example_uid in examples:
                graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=section_uid, rel_type="ILLUSTRATES"))
                example_node = graph.nodes.get(example_uid)
                ex_text = ""
                if example_node is not None:
                    ex_text = " ".join(str(example_node.properties.get(k, "")) for k in ("raw_example", "template", "preview", "description"))
                    ex_text = ex_text.lower()

                for target_uid in entity_uids:
                    target = graph.nodes.get(target_uid)
                    if target is None:
                        continue
                    tname = normalize_lower(target.name)
                    if ex_text and tname and (tname in ex_text or any(tok in ex_text for tok in tname.split() if len(tok) >= 4)):
                        if target.kind in semantic_kinds:
                            graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=target_uid, rel_type="SHOWS_CONCEPT"))
                        elif target.kind == "TemplateVariable":
                            graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=target_uid, rel_type="HAS_VARIABLE"))
                        elif target.kind == "SyntaxCommand":
                            graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=target_uid, rel_type="USES_COMMAND"))
                        elif target.kind == "SyntaxOption":
                            graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=target_uid, rel_type="USES_OPTION"))
                        elif target.kind in syntax_kinds:
                            graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=target_uid, rel_type="USES_PARAMETER"))

                for target_uid in example_targets.get(example_uid, set()) & entity_uids:
                    target = graph.nodes.get(target_uid)
                    if target is None:
                        continue
                    if target.kind in semantic_kinds:
                        graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=target_uid, rel_type="SHOWS_CONCEPT"))

    def _augment_relations_with_llm(self, graph: KnowledgeGraph, context: ExtractionContext | None = None) -> None:
        if self.llm_client is None or not self.cfg.enable_local_relation_judge:
            return
        label = None
        if context is not None:
            label = getattr(context, "section_uid", None) or getattr(context, "section_name", None)
        if not label:
            # Fallback for safety: derive a stable local label from the graph itself.
            section_nodes = [n for n in graph.nodes.values() if n.kind == "Section"]
            if section_nodes:
                label = section_nodes[0].uid
            else:
                label = "local"
        candidates = select_local_relation_candidates(graph, self.llm_client, self.cfg, label=label)
        if not candidates:
            return
        batch_size = max(1, self.cfg.local_relation_batch_size)
        for start in range(0, len(candidates), batch_size):
            batch = candidates[start:start + batch_size]
            payload = {
                "scope": "local",
                "pairs": [c.as_payload() for c in batch],
                "instructions": {
                    "allow_free_relation_labels": True,
                    "prefer_graph_usefulness": True,
                },
            }
            try:
                output = self.llm_client.complete_structured("local_relation_judge", payload, PairRelationBatchOutput)
            except Exception:
                output = None
            if output is None:
                continue
            self._apply_relation_judgements(graph, output.judgements, {c.pair_id: c for c in batch}, scope="local")

    def _apply_relation_judgements(self, graph: KnowledgeGraph, judgements, pair_map: dict[str, object], scope: str) -> None:
        for judgement in judgements:
            pair = pair_map.get(judgement.pair_id)
            if pair is None:
                continue
            a_uid = pair.node_a["uid"]
            b_uid = pair.node_b["uid"]
            sim = pair.similarity
            reason = judgement.reason or ""
            if judgement.decision in {"a_to_b", "bidirectional"} and judgement.a_to_b_rel_type:
                graph.add_relation(GraphRelation(start_uid=a_uid, end_uid=b_uid, rel_type=enrich_relation_label(graph.nodes[a_uid], graph.nodes[b_uid], judgement.a_to_b_rel_type), properties={"via": f"{scope}_relation_judge", "similarity": sim, "reason": reason}))
            if judgement.decision in {"b_to_a", "bidirectional"} and judgement.b_to_a_rel_type:
                graph.add_relation(GraphRelation(start_uid=b_uid, end_uid=a_uid, rel_type=enrich_relation_label(graph.nodes[b_uid], graph.nodes[a_uid], judgement.b_to_a_rel_type), properties={"via": f"{scope}_relation_judge", "similarity": sim, "reason": reason}))
