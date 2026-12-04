from __future__ import annotations

from collections import defaultdict
import re
from typing import Any, Iterable

from neo4j import GraphDatabase

from .config import RetrievalConfig
from .models import (
    EvidencePath,
    EvidenceSnippet,
    NeighborRef,
    PathHop,
    RetrievedItem,
    RetrievalBias,
    RetrievalBundle,
    RetrievalPlan,
    RetrievalSignals,
    SectionGroup,
    SourceRef,
    SourceSnippet,
)
from .planner import (
    LITERAL_TOKEN_PATTERN,
    STOPWORDS,
    is_comparison_question,
    is_technical_literal_token,
    literal_token_forms,
)
from .queries import (
    BATCH_SEARCHABLE_BY_SOURCE_UIDS,
    BATCH_SEARCHABLE_DETAIL_LOOKUP,
    BATCH_SOURCE_SNIPPET_LOOKUP,
    BATCH_SOURCE_TEXT_LOOKUP,
    BATCH_UID_LOOKUP,
    CONTENT_KINDS,
    ENTITY_SEARCH,
    EVIDENCE_NEIGHBOR_LOOKUP,
    MANUAL_SOURCE_VERSION_LOOKUP,
    ROUTE_TO_INDEX,
    ROUTE_TO_QUERY,
    SAME_SECTION_INPUT_EXAMPLE_LOOKUP,
    SAME_SECTION_SYNTAX_COMPONENT_LOOKUP,
    STRUCTURE_KINDS,
    STRUCTURE_SEARCH,
    SYNTAX_KINDS,
    TEMPLATE_KINDS,
    TROUBLESHOOT_KINDS,
    SEMANTIC_NEIGHBOR_LOOKUP,
    VERSION_CONTEXT_SEARCH,
    VERSION_EVIDENCE_FIELDS,
)


ROUTE_KIND_PREFERENCES: dict[str, set[str]] = {
    "navigation": set(STRUCTURE_KINDS),
    "content": set(CONTENT_KINDS),
    "syntax": set(SYNTAX_KINDS),
    "template": set(TEMPLATE_KINDS),
    "troubleshooting": set(TROUBLESHOOT_KINDS),
}

BRIDGE_FRIENDLY_ROUTES = {"content", "template", "troubleshooting"}

ROUTE_CONTEXT_LIMITS: dict[str, int] = {
    "navigation": 1,
    "content": 4,
    "syntax": 4,
    "template": 4,
    "troubleshooting": 5,
}

ROUTE_NEIGHBOR_KIND_BONUS: dict[str, set[str]] = {
    "navigation": set(),
    "content": set(CONTENT_KINDS) | set(TEMPLATE_KINDS) | {"Program"},
    "syntax": set(SYNTAX_KINDS) | {"Program", "EnvironmentVariable", "FileType"},
    "template": set(TEMPLATE_KINDS) | set(SYNTAX_KINDS) | {"Program", "WorkflowStep"},
    "troubleshooting": set(TROUBLESHOOT_KINDS) | {"SyntaxParameter", "Program", "EnvironmentVariable"},
}

ROUTE_RELATION_BONUS: dict[str, set[str]] = {
    "navigation": {"PART_OF", "BELONGS_TO_BLOCK", "DOCUMENTED_IN"},
    "content": {"SUPPORTS", "RECOMMENDS", "USES", "APPLIES_TO", "RELATED_TO"},
    "syntax": {"USES_PARAMETER", "HAS_PARAMETER", "HAS_OPTION", "SUPPORTED_BY_TEXT"},
    "template": {"HAS_VARIABLE", "USES_PARAMETER", "APPLIES_TO", "SUPPORTS"},
    "troubleshooting": {"HAS_SOLUTION", "SUGGESTS", "APPLIES_TO", "CAUSES", "SUPPORTS"},
}

ANY_NON_STRUCTURE_KINDS = set(CONTENT_KINDS) | set(SYNTAX_KINDS) | set(TEMPLATE_KINDS)
OTHER_KIND_FALLBACK = {'other'}
ROUTE_GROUP_PREFERENCES: dict[str, set[str]] = {
    'navigation': {'structure'},
    'content': {'content', 'other', 'template', 'syntax'},
    'syntax': {'syntax', 'other', 'content', 'template'},
    'template': {'template', 'other', 'content', 'syntax'},
    'troubleshooting': {'content', 'other', 'template'},
}

CONTROLLED_PATH_TEMPLATES: dict[str, list[dict[str, Any]]] = {
    "troubleshooting": [
        {
            "name": "problem_to_solution",
            "head_kinds": {"Problem"},
            "first_hop_kinds": {"Solution"},
            "first_rel_hints": {"HAS_SOLUTION", "SUGGESTS", "SUPPORTS", "APPLIES_TO", "RELATED_TO"},
            "second_hop_kinds": {"Recommendation", "WorkflowStep", "Program", "SyntaxParameter", "EnvironmentVariable", "FileType"},
            "second_rel_hints": {"APPLIES_TO", "USES_PARAMETER", "SUGGESTS", "SUPPORTS", "RELATED_TO", "CAUSES"},
            "allow_bridge": True,
        },
        {
            "name": "problem_to_recommendation",
            "head_kinds": {"Problem"},
            "first_hop_kinds": {"Recommendation", "Warning", "WorkflowStep"},
            "first_rel_hints": {"SUGGESTS", "RECOMMENDS", "APPLIES_TO", "SUPPORTS", "CAUSES"},
            "second_hop_kinds": {"Program", "SyntaxParameter", "EnvironmentVariable", "Solution"},
            "second_rel_hints": {"APPLIES_TO", "USES_PARAMETER", "SUPPORTED_BY_TEXT", "RELATED_TO", "SUPPORTS"},
            "allow_bridge": True,
        },
    ],
    "syntax": [
        {
            "name": "syntaxblock_to_parameter",
            "head_kinds": {"SyntaxBlock", "SyntaxCommand", "SyntaxKeyword", "SyntaxPattern"},
            "first_hop_kinds": {"SyntaxParameter", "SyntaxOption"},
            "first_rel_hints": {"HAS_PARAMETER", "HAS_OPTION", "USES_PARAMETER", "APPLIES_TO", "SUPPORTED_BY_TEXT"},
            "second_hop_kinds": {"Program", "ExampleTemplate", "TemplateVariable", "UseCase", "EnvironmentVariable", "FileType"},
            "second_rel_hints": {"APPLIES_TO", "SUPPORTED_BY_TEXT", "USES", "RELATED_TO", "HAS_VARIABLE"},
            "allow_bridge": False,
        },
        {
            "name": "syntax_to_program",
            "head_kinds": set(SYNTAX_KINDS),
            "first_hop_kinds": {"Program", "EnvironmentVariable", "FileType"},
            "first_rel_hints": {"USES", "APPLIES_TO", "SUPPORTED_BY_TEXT", "RELATED_TO"},
            "second_hop_kinds": {"SyntaxParameter", "ExampleTemplate", "UseCase"},
            "second_rel_hints": {"USES_PARAMETER", "SUPPORTED_BY_TEXT", "HAS_VARIABLE", "RELATED_TO"},
            "allow_bridge": False,
        },
    ],
    "template": [
        {
            "name": "template_to_variable",
            "head_kinds": {"ExampleTemplate", "UseCase"},
            "first_hop_kinds": {"TemplateVariable"},
            "first_rel_hints": {"HAS_VARIABLE", "USES_PARAMETER", "APPLIES_TO", "SUPPORTS"},
            "second_hop_kinds": {"SyntaxParameter", "SyntaxKeyword", "Program", "WorkflowStep"},
            "second_rel_hints": {"USES_PARAMETER", "APPLIES_TO", "RELATED_TO", "SUPPORTS"},
            "allow_bridge": True,
        },
        {
            "name": "template_to_syntax",
            "head_kinds": set(TEMPLATE_KINDS),
            "first_hop_kinds": {"SyntaxParameter", "SyntaxKeyword", "SyntaxBlock", "Program"},
            "first_rel_hints": {"USES_PARAMETER", "APPLIES_TO", "SUPPORTS", "RELATED_TO"},
            "second_hop_kinds": {"TemplateVariable", "UseCase", "WorkflowStep"},
            "second_rel_hints": {"HAS_VARIABLE", "APPLIES_TO", "RELATED_TO", "SUPPORTS"},
            "allow_bridge": True,
        },
    ],
    "content": [
        {
            "name": "content_cross_section_bridge",
            "head_kinds": set(CONTENT_KINDS) | set(TEMPLATE_KINDS),
            "first_hop_kinds": ANY_NON_STRUCTURE_KINDS,
            "first_rel_hints": {"SUPPORTS", "RECOMMENDS", "USES", "APPLIES_TO", "RELATED_TO"},
            "second_hop_kinds": ANY_NON_STRUCTURE_KINDS,
            "second_rel_hints": {"SUPPORTS", "RECOMMENDS", "USES", "APPLIES_TO", "RELATED_TO"},
            "allow_bridge": True,
            "require_bridge": True,
        },
        {
            "name": "content_local_enrichment",
            "head_kinds": set(CONTENT_KINDS),
            "first_hop_kinds": ANY_NON_STRUCTURE_KINDS,
            "first_rel_hints": {"SUPPORTS", "RECOMMENDS", "USES", "APPLIES_TO", "RELATED_TO"},
            "second_hop_kinds": {"WorkflowStep", "Recommendation", "Program", "TemplateVariable", "SyntaxParameter"},
            "second_rel_hints": {"SUPPORTS", "APPLIES_TO", "USES_PARAMETER", "RELATED_TO", "RECOMMENDS"},
            "allow_bridge": True,
        },
    ],
    "navigation": [
        {
            "name": "example_to_section",
            "head_kinds": {"ExampleTemplate", "Chunk", "Section"},
            "first_hop_kinds": set(STRUCTURE_KINDS),
            "first_rel_hints": {"DOCUMENTED_IN", "PART_OF", "BELONGS_TO_BLOCK", "HAS_ENTITY", "HAS_CHUNK", "HAS_SECTION"},
            "second_hop_kinds": set(),
            "second_rel_hints": set(),
            "allow_bridge": False,
        }
    ],
}


ROUTE_FALLBACK_ROUTES: dict[str, tuple[str, ...]] = {
    "syntax": ("troubleshooting", "content", "template"),
    "content": ("troubleshooting", "syntax", "template"),
    "template": ("syntax", "content", "troubleshooting"),
    "troubleshooting": ("syntax", "content", "template"),
    "navigation": ("content", "syntax"),
}

ROUTE_QUERY_HINTS: dict[str, tuple[str, ...]] = {
    "navigation": ("section", "chapter", "location"),
    "content": ("module", "program", "manual"),
    "syntax": ("keyword", "command", "parameter", "syntax", "usage", "example"),
    "template": ("template", "example", "variable", "usage"),
    "troubleshooting": ("error", "problem", "solution", "cause", "fix", "restart"),
}

TOKEN_PATTERN = re.compile(rf"{LITERAL_TOKEN_PATTERN.pattern}|[\u4e00-\u9fff]{{1,}}")


class Neo4jSearcher:
    def __init__(self, cfg: RetrievalConfig) -> None:
        self.cfg = cfg
        self.driver = GraphDatabase.driver(
            cfg.neo4j_uri,
            auth=(cfg.neo4j_user, cfg.neo4j_password),
        )

    def close(self) -> None:
        self.driver.close()

    def search(self, plan: RetrievalPlan) -> RetrievalBundle:
        grouped: dict[str, list[RetrievedItem]] = defaultdict(list)
        used_queries: dict[str, str] = {}
        comparison_terms = self._comparison_terms(plan)
        diagnostics: dict[str, Any] = {
            "raw_hits_per_route": {},
            "uid_source_lookup_used": self.cfg.enable_uid_source_lookup,
            "text_source_fallback_used": False,
            "semantic_neighbors_loaded": 0,
            "evidence_neighbors_loaded": 0,
            "bridge_signal_detected": False,
            "section_grouping_enabled": self.cfg.enable_section_grouping,
            "evidence_paths_enabled": self.cfg.enable_evidence_paths,
            "controlled_paths_enabled": self.cfg.enable_controlled_paths,
            "adaptive_expansion_enabled": self.cfg.enable_adaptive_expansion,
            "zero_hit_fallback_enabled": self.cfg.enable_zero_hit_fallback,
            "query_normalization_enabled": self.cfg.enable_query_normalization,
            "route_widening_enabled": self.cfg.enable_route_widening,
            "index_widening_enabled": self.cfg.enable_index_widening,
            "mention_backoff_enabled": self.cfg.enable_mention_backoff,
            "hybrid_recall_enabled": self.cfg.enable_hybrid_recall,
            "section_hybrid_recall_enabled": self.cfg.enable_section_hybrid_recall,
            "path_template_recall_enabled": self.cfg.enable_path_template_recall,
            "source_snippets_enabled": self.cfg.enable_source_snippets,
            "lexical_alias_resolution_enabled": self.cfg.enable_lexical_alias_resolution,
            "exact_canonical_lookup_enabled": self.cfg.enable_exact_canonical_lookup,
            "retrieval_bias": self._bias_to_dict(plan.retrieval_bias),
            "query_attempts": {},
            "route_fallbacks": {},
            "second_hop_seed_count": 0,
            "second_hop_lookup_count": 0,
            "adaptive_expansion_count": 0,
            "fallback_same_section_count": 0,
            "fallback_evidence_count": 0,
            "zero_hit_recovery_count": 0,
            "hybrid_section_recall_count": 0,
            "hybrid_path_recall_count": 0,
            "source_snippet_count": 0,
        }
        if comparison_terms:
            diagnostics["comparison_terms"] = comparison_terms
        if "syntax" in plan.routes:
            requested_literals = self._exact_literal_terms(plan)
            requested_identities = self._ordered_unique(
                self._literal_identity(term) for term in requested_literals
            )
            diagnostics["focused_syntax_identities"] = requested_identities
            diagnostics["requested_literal_identities"] = requested_identities

        with self.driver.session(database=self.cfg.neo4j_database) as session:
            exact_lookup_completed = False
            for route in plan.routes:
                route_items, primary_query, attempt_log, fallback_log = self._search_route_with_fallback(
                    session,
                    plan,
                    route,
                    diagnostics,
                    run_exact_lookup=route != "navigation" and not exact_lookup_completed,
                )
                if route != "navigation":
                    exact_lookup_completed = True
                grouped[route] = route_items
                used_queries[route] = primary_query
                diagnostics["raw_hits_per_route"][route] = len(route_items)
                diagnostics["query_attempts"][route] = attempt_log
                diagnostics["route_fallbacks"][route] = fallback_log
                if fallback_log.get("recovered_from_low_hit"):
                    diagnostics["zero_hit_recovery_count"] += 1

            if self.cfg.enable_hybrid_recall and self.cfg.enable_section_hybrid_recall:
                for route in plan.routes:
                    hybrid_section_items = self._run_section_hybrid_recall(
                        session,
                        plan=plan,
                        route=route,
                        grouped=grouped,
                        diagnostics=diagnostics,
                    )
                    if hybrid_section_items:
                        grouped[route] = self._merge_route_item_lists(grouped.get(route, []), hybrid_section_items)

            if "syntax" in plan.routes:
                same_section_candidates: dict[str, RetrievedItem] = {}
                for item in [
                    *grouped.get("syntax", []),
                    *grouped.get("template", []),
                ]:
                    same_section_candidates.setdefault(item.uid, item)
                same_section_example = self._recall_same_section_syntax_example(
                    session,
                    plan,
                    list(same_section_candidates.values()),
                    diagnostics,
                )
                if same_section_example:
                    grouped["syntax"] = self._merge_route_item_lists(
                        grouped.get("syntax", []),
                        same_section_example,
                    )

            items = [item for route_items in grouped.values() for item in route_items]
            self._hydrate_sources(session, items, diagnostics)
            self._hydrate_neighbors(session, items, diagnostics)

            if self.cfg.enable_hybrid_recall and self.cfg.enable_path_template_recall:
                path_recall_items = self._run_path_template_recall(session, plan, grouped, diagnostics)
                for route, promoted_items in path_recall_items.items():
                    if promoted_items:
                        grouped[route] = self._merge_route_item_lists(grouped.get(route, []), promoted_items)
                items = [item for route_items in grouped.values() for item in route_items]
                self._hydrate_sources(session, items, diagnostics)
                self._hydrate_neighbors(session, items, diagnostics)

            if self.cfg.enable_source_snippets or plan.retrieval_bias.require_original_snippets:
                self._hydrate_source_snippets(session, items, diagnostics)

            merged = self._merge_and_rerank(grouped, plan.retrieval_bias)
            version_evidence = self._recall_version_evidence(
                session,
                plan,
                merged,
                diagnostics,
            )
            manual_source_versions = self._lookup_manual_source_versions(
                session,
                [*merged, *version_evidence],
            )
            section_groups = self._build_section_groups(merged) if self.cfg.enable_section_grouping else []
            evidence_paths = (
                self._build_evidence_paths(session, merged, section_groups, diagnostics, plan.retrieval_bias)
                if self.cfg.enable_evidence_paths
                else []
            )

        diagnostics["merged_items"] = len(merged)
        diagnostics["section_group_count"] = len(section_groups)
        diagnostics["evidence_path_count"] = len(evidence_paths)
        diagnostics["top_item_uids"] = [item.uid for item in merged[:5]]
        diagnostics["top_section_names"] = [group.section_name for group in section_groups[:3]]
        diagnostics["top_path_ids"] = [path.path_id for path in evidence_paths[:5]]
        literal_match = self._literal_match_summary(diagnostics)
        if literal_match:
            diagnostics["literal_match"] = literal_match

        return RetrievalBundle(
            plan=plan,
            items=merged,
            grouped=dict(grouped),
            used_queries=used_queries,
            diagnostics=diagnostics,
            evidence_paths=evidence_paths,
            section_groups=section_groups,
            manual_source_versions=manual_source_versions,
            version_evidence=[
                {
                    "uid": item.uid,
                    "name": item.name,
                    "kind": item.kind,
                    "statement": item.evidence,
                    "source_section": item.source_section,
                    "source_version": item.title_text,
                    "version_fields": item.raw.get("version_fields", []),
                }
                for item in version_evidence
            ],
        )

    def _compose_query_text(self, plan: RetrievalPlan, route: str) -> str:
        chunks: list[str] = []
        if plan.entities:
            chunks.extend(plan.entities[:25])
        chunks.extend(plan.keywords[: self.cfg.keyword_limit])
        has_command_marker = any(token.startswith(("!", "%")) for token in chunks)
        text = " ".join(
            self._ordered_unique(
                escaped
                for escaped in (self._escape_lucene_term(token) for token in chunks)
                if escaped
            )
        )
        if route == "syntax" and not has_command_marker:
            text = f"{text} keyword parameter syntax"
        if route == "template":
            text = f"{text} example template case"
        if route == "troubleshooting":
            text = f"{text} error problem solution"
        return text.strip()

    def _source_recall_query_terms(self, plan: RetrievalPlan) -> list[str]:
        terms: list[str] = []
        ignored_intent_terms = {
            "explain", "explanation", "meaning", "including", "whether",
        }
        question_tokens: list[str] = []
        for matched_token in TOKEN_PATTERN.findall(plan.question):
            question_tokens.extend(literal_token_forms(matched_token))
        for token in self._expand_query_tokens(
            [*plan.entities, *plan.keywords, *question_tokens]
        ):
            clean = token.strip().strip("'\"`[]{}:;,\\").rstrip(".").casefold()
            clean = clean.lstrip("!%")
            if (
                len(clean) < 2
                or len(clean) > 80
                or clean in STOPWORDS
                or clean in ignored_intent_terms
                or clean in {"and", "or", "not", "orca"}
            ):
                continue
            terms.append(clean)
        return self._ordered_unique(terms)[:12]

    @staticmethod
    def _preferred_source_group(route: str) -> str:
        return route if route in {"content", "syntax", "template"} else "content"

    def _bias_to_dict(self, bias: RetrievalBias) -> dict[str, Any]:
        return {
            "prefer_local_section": bias.prefer_local_section,
            "prefer_troubleshooting_pattern": bias.prefer_troubleshooting_pattern,
            "prefer_template_examples": bias.prefer_template_examples,
            "allow_cross_section": bias.allow_cross_section,
            "require_original_snippets": bias.require_original_snippets,
            "enable_deeper_expansion": bias.enable_deeper_expansion,
            "section_recall_weight": bias.section_recall_weight,
            "path_recall_weight": bias.path_recall_weight,
            "max_hops": bias.max_hops,
            "notes": bias.notes,
        }

    def _merge_route_item_lists(self, base: list[RetrievedItem], extra: list[RetrievedItem]) -> list[RetrievedItem]:
        merged: dict[str, RetrievedItem] = {}
        self._merge_candidates(merged, base)
        self._merge_candidates(merged, extra)
        ranked = sorted(merged.values(), key=lambda item: item.score, reverse=True)
        return self._bounded_with_comparison_coverage(ranked, self.cfg.max_context_items)

    def _run_section_hybrid_recall(
        self,
        session: Any,
        *,
        plan: RetrievalPlan,
        route: str,
        grouped: dict[str, list[RetrievedItem]],
        diagnostics: dict[str, Any],
    ) -> list[RetrievedItem]:
        if not self.cfg.enable_section_hybrid_recall:
            return []
        query_variants = self._build_query_variants(plan, route)
        structure_hits = self._run_attempt_bundle(
            session,
            original_route=route,
            search_route="navigation",
            cypher=STRUCTURE_SEARCH,
            index_name=self.cfg.fulltext_index_structure,
            query_variants=query_variants,
            limit=self.cfg.section_recall_top_k,
            score_scale=0.55 + min(0.2, plan.retrieval_bias.section_recall_weight),
            strategy="hybrid_section_recall::structure_seed",
            attempt_log=diagnostics.setdefault("hybrid_section_attempts", []),
        )
        source_uids = self._ordered_unique(item.uid for item in structure_hits if item.uid)[: self.cfg.section_recall_top_k]
        if not source_uids:
            return []
        query_terms = self._source_recall_query_terms(plan)
        rows = session.run(
            BATCH_SEARCHABLE_BY_SOURCE_UIDS,
            {
                "source_uids": source_uids,
                "per_source_limit": self.cfg.section_recall_item_limit,
                "query_terms": query_terms,
                "preferred_group": self._preferred_source_group(route),
                "graph_namespace": self.cfg.graph_namespace,
                "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
            },
        ).data()
        diagnostics["hybrid_section_recall_count"] += sum(len(row.get("items", []) or []) for row in rows)
        merged: dict[str, RetrievedItem] = {}
        for row in rows:
            source_uid = row.get("lookup_key", "") or ""
            for item_row in row.get("items", []) or []:
                item = self._row_to_item(
                    route,
                    item_row,
                    score_scale=0.52 + min(0.24, plan.retrieval_bias.section_recall_weight),
                    retrieval_strategy="hybrid_section_recall::anchored_item",
                    search_route=route,
                    query_text=source_uid,
                )
                item.score += self._mention_overlap_bonus(item, query_terms)
                self._merge_candidates(merged, [item])
        return sorted(merged.values(), key=lambda item: item.score, reverse=True)[: self.cfg.top_k_per_route]

    def _recall_same_section_syntax_example(
        self,
        session: Any,
        plan: RetrievalPlan,
        syntax_items: list[RetrievedItem],
        diagnostics: dict[str, Any],
    ) -> list[RetrievedItem]:
        """Recall one complete example, or honest syntax fragments, from the top section."""
        section_scores: dict[str, float] = defaultdict(float)
        section_top_scores: dict[str, float] = defaultdict(float)
        section_order: list[str] = []
        for item in syntax_items:
            section_uid = item.source_section_uid
            if not section_uid:
                continue
            if section_uid not in section_scores:
                section_order.append(section_uid)
            section_scores[section_uid] += max(0.0, float(item.score or 0.0))
            section_top_scores[section_uid] = max(
                section_top_scores[section_uid],
                float(item.score or 0.0),
            )
        if not section_order:
            return []

        ranked_section_uids = sorted(
            section_order,
            key=lambda uid: (section_scores[uid], section_top_scores[uid]),
            reverse=True,
        )
        top_section_uid = ranked_section_uids[0]
        anchor_names = self._ordered_unique(
            item.name
            for item in syntax_items
            if item.source_section_uid == top_section_uid and item.name
        )
        lookup_params = {
            "section_uids": [top_section_uid],
            "anchor_names": anchor_names[:8],
            "limit": 8,
            "graph_namespace": self.cfg.graph_namespace,
            "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
        }
        rows = session.run(
            SAME_SECTION_INPUT_EXAMPLE_LOOKUP,
            lookup_params,
        ).data()
        if not rows:
            component_rows = session.run(
                SAME_SECTION_SYNTAX_COMPONENT_LOOKUP,
                {**lookup_params, "limit": 32},
            ).data()
            component_text, component_uids = self._render_same_section_syntax_components(
                plan,
                component_rows,
            )
            if not component_text:
                return []
            section_item = next(
                (item for item in syntax_items if item.source_section_uid == top_section_uid),
                None,
            )
            item = RetrievedItem(
                uid=top_section_uid,
                name="Same-section syntax evidence",
                kind="Section",
                score=section_top_scores[top_section_uid] + 0.01,
                route="syntax",
                retrieval_group="syntax",
                evidence=(
                    "No complete input template is stored for this section; the following are "
                    "literal, same-section fragments and must not be treated as a complete input.\n\n"
                    + component_text
                ),
                source_section=section_item.source_section if section_item else "",
                source_section_uid=top_section_uid,
                source_chunk_uid=section_item.source_chunk_uid if section_item else "",
                title_text=section_item.title_text if section_item else "",
                raw={
                    "same_section_syntax_bundle": True,
                    "component_uids": component_uids,
                },
            )
            diagnostics["same_section_syntax_bundle_uid"] = item.uid
            return [item]

        focus_identities = self._syntax_focus_identities(plan)

        def structural_relevance(result_row: dict[str, Any]) -> int:
            section_identity = self._topic_identity(
                str(result_row.get("source_section") or "")
            )
            component_identities = [
                self._topic_identity(str(name))
                for name in (result_row.get("input_component_names") or [])
            ]
            return sum(
                identity in section_identity
                or any(identity in component for component in component_identities)
                for identity in focus_identities
            )

        if focus_identities:
            relevant_rows = [row for row in rows if structural_relevance(row) > 0]
            if not relevant_rows:
                diagnostics["same_section_input_example_rejected"] = (
                    "no direct section or input-component match"
                )
                return []
            rows = relevant_rows

        query_terms = self._ordered_unique(
            term.casefold()
            for term in [*plan.entities, *plan.keywords]
            if len(term) > 1
        )

        def example_rank(result_row: dict[str, Any]) -> tuple[int, int, int, int]:
            text = " ".join(
                str(result_row.get(field) or "")
                for field in ("name", "description", "evidence")
            ).casefold()
            return (
                structural_relevance(result_row) + sum(term in text for term in query_terms),
                int(str(result_row.get("name") or "") in anchor_names),
                int(result_row.get("kind") == "ExampleTemplate"),
                len(str(result_row.get("evidence") or "")),
            )

        row = dict(max(rows, key=example_rank))
        recalled_section_uid = str(row.get("source_section_uid") or "")
        row["score"] = section_top_scores.get(
            recalled_section_uid,
            section_top_scores[ranked_section_uids[0]],
        ) + 0.01
        item = self._row_to_item(
            "syntax",
            row,
            retrieval_strategy="same_section_input_example",
            search_route="syntax",
            query_text=recalled_section_uid,
        )
        item.raw["same_section_input_example"] = True
        diagnostics["same_section_input_example_uid"] = item.uid
        return [item]

    def _render_same_section_syntax_components(
        self,
        plan: RetrievalPlan,
        rows: list[dict[str, Any]],
    ) -> tuple[str, list[str]]:
        """Select a small, source-faithful workflow/options bundle without inventing nesting."""
        candidates = [
            self._row_to_item(
                "syntax",
                row,
                retrieval_strategy="same_section_syntax_component",
                search_route="syntax",
                query_text=str(row.get("source_section_uid") or ""),
            )
            for row in rows
        ]
        query_terms = self._ordered_unique(
            term.casefold()
            for term in [*plan.entities, *plan.keywords]
            if len(term) > 1
        )
        focused_identities = [
            re.sub(r"[^a-z0-9]+", "", terms[0].casefold())
            for terms in self._focused_syntax_groups(plan)
            if terms
        ]
        syntax_priority = {
            "SyntaxOption": 4,
            "SyntaxBlock": 3,
            "SyntaxKeyword": 3,
            "SyntaxCommand": 2,
            "SyntaxParameter": 2,
            "TemplateVariable": 1,
            "SyntaxPattern": 0,
        }

        def relevance(item: RetrievedItem) -> tuple[int, int, int, int, int]:
            haystack = " ".join((item.name, item.description, item.evidence)).casefold()
            overlap = sum(term in haystack for term in query_terms)
            literal = int(any(
                identity in re.sub(r"[^a-z0-9]+", "", haystack)
                for identity in focused_identities
            ))
            complete = int("..." not in item.evidence and "..." not in item.name)
            return (
                literal,
                overlap,
                syntax_priority.get(item.kind, 0),
                complete,
                len(item.evidence),
            )

        workflow_candidates = [
            item for item in candidates if item.kind in {"UseCase", "WorkflowStep"}
        ]
        syntax_candidates = [
            item for item in candidates
            if item.kind not in {"UseCase", "WorkflowStep"}
        ]
        workflow_candidates.sort(key=relevance, reverse=True)
        syntax_candidates.sort(key=relevance, reverse=True)

        selected: list[RetrievedItem] = workflow_candidates[:1]
        option_candidates = [
            item for item in syntax_candidates
            if item.kind in {"SyntaxOption", "SyntaxKeyword"}
        ]
        structural_candidates = [
            item for item in syntax_candidates
            if item.kind in {"SyntaxBlock", "SyntaxCommand"}
        ]
        parameter_candidates = [
            item for item in syntax_candidates
            if item.kind in {"SyntaxParameter", "TemplateVariable"}
        ]
        selected.extend(option_candidates[:5])
        selected.extend(structural_candidates[:1])
        selected.extend(parameter_candidates[:1])
        for candidate in syntax_candidates:
            if len(selected) >= 8:
                break
            if candidate not in selected:
                selected.append(candidate)

        # If an option names its enclosing block, retain that block token too.
        block_names = {
            str(item.raw.get("block_name") or "").casefold()
            for item in selected
            if item.raw.get("block_name")
        }
        for candidate in syntax_candidates:
            if candidate in selected:
                continue
            if candidate.name.casefold() in block_names:
                selected.insert(1 if workflow_candidates else 0, candidate)

        lines: list[str] = []
        uids: list[str] = []
        seen_evidence: set[str] = set()
        for item in selected:
            evidence = item.evidence.strip()
            evidence_key = " ".join(evidence.split()).casefold()
            if not evidence or evidence_key in seen_evidence:
                continue
            seen_evidence.add(evidence_key)
            label = "workflow" if item.kind in {"UseCase", "WorkflowStep"} else item.kind
            lines.append(f"- [{label}] {item.name}: {evidence[:500]}")
            uids.append(item.uid)
            if len(lines) == 8:
                break
        return "\n".join(lines), uids

    def _recall_version_evidence(
        self,
        session: Any,
        plan: RetrievalPlan,
        items: list[RetrievedItem],
        diagnostics: dict[str, Any],
    ) -> list[RetrievedItem]:
        """Retrieve a few explicit version notes without deciding compatibility."""
        if not items or not ({"syntax", "template"} & set(plan.routes)):
            return []

        params = {
            "index_name": self.cfg.fulltext_index_entity,
            "candidate_limit": 40,
            "limit": 8,
            "version_fields": list(VERSION_EVIDENCE_FIELDS),
            "graph_namespace": self.cfg.graph_namespace,
            "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
        }
        topic_identities = self._version_topic_identities(plan, items)
        direct_topic_identities = self._version_direct_topic_identities(plan, items)
        direct_section_terms = self._direct_section_topic_terms(plan, items)
        section_query = " ".join(
            term
            for term in (
                self._escape_lucene_term(value)
                for value in direct_section_terms[:4]
            )
            if term
        )
        query_variants = self._ordered_unique([
            section_query,
            *self._build_query_variants(plan, "content")[:2],
        ])
        rows: list[dict[str, Any]] = []
        for query_text in query_variants:
            if not query_text:
                continue
            rows = session.run(
                VERSION_CONTEXT_SEARCH,
                {**params, "query": query_text},
            ).data()
            if rows:
                diagnostics["version_evidence_query"] = query_text
                break

        def row_topic_overlap(row: dict[str, Any]) -> int:
            text_identity = self._topic_identity(" ".join(
                str(row.get(field) or "")
                for field in ("name", "description", "evidence")
            ))
            return sum(term in text_identity for term in topic_identities)

        def row_rank(row: dict[str, Any]) -> tuple[int, int, int, float]:
            grounded = int(bool(row.get("version_fields") and row.get("evidence_contains_version")))
            complete = int("..." not in str(row.get("evidence") or ""))
            return grounded, complete, row_topic_overlap(row), float(row.get("score") or 0.0)

        if direct_topic_identities:
            rows = [
                row for row in rows
                if self._row_matches_topic_identity(row, direct_topic_identities)
            ]
        elif topic_identities:
            rows = [row for row in rows if row_topic_overlap(row) > 0]
        rows.sort(key=row_rank, reverse=True)
        complete_rows = [
            row for row in rows if "..." not in str(row.get("evidence") or "")
        ]
        if complete_rows:
            rows = complete_rows

        recalled: list[RetrievedItem] = []
        seen_uids: set[str] = set()
        seen_statements: list[str] = []
        for result_row in rows:
            row = dict(result_row)
            uid = str(row.get("uid") or "")
            if not uid or uid in seen_uids:
                continue
            statement_key = re.sub(
                r"\W+",
                " ",
                str(row.get("evidence") or "").replace("...", "").casefold(),
            ).strip()
            if statement_key and any(
                statement_key in seen or seen in statement_key
                for seen in seen_statements
            ):
                continue
            seen_uids.add(uid)
            if statement_key:
                seen_statements.append(statement_key)
            row["title_text"] = str(row.get("source_document") or "")
            if not str(row.get("evidence") or "").strip():
                row["evidence"] = str(row.get("description") or "")
            item = self._row_to_item(
                "content",
                row,
                retrieval_strategy="version_context",
                search_route="content",
                query_text=str(diagnostics.get("version_evidence_query") or ""),
            )
            item.raw["version_evidence"] = True
            recalled.append(item)
            if len(recalled) == 3:
                break
        diagnostics["version_evidence_count"] = len(recalled)
        return recalled

    @staticmethod
    def _topic_identity(value: str) -> str:
        return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", value.casefold().lstrip("!%"))

    def _syntax_focus_identities(self, plan: RetrievalPlan) -> list[str]:
        identities = [
            self._topic_identity(group[0])
            for group in self._focused_syntax_groups(plan)
            if group
        ]
        identities = self._ordered_unique(
            identity for identity in identities if len(identity) >= 3
        )
        return [identity for identity in identities if identity != "orca"] or identities

    def _direct_section_topic_terms(
        self,
        plan: RetrievalPlan,
        items: list[RetrievedItem],
    ) -> list[str]:
        question_topics = self._version_question_topic_identities(plan)
        ignored = {
            "ab", "and", "chapter", "complete", "description", "essential",
            "general", "guide", "incomplete", "manual", "model", "models",
            "orca", "the", "with",
        }
        terms: list[str] = []
        for item in items[:10]:
            section = item.source_section
            section_identity = self._topic_identity(section)
            if not section or not any(topic in section_identity for topic in question_topics):
                continue
            section_parts = [part.strip() for part in section.split("/")]
            leaf = section_parts[-2] if len(section_parts) > 1 else section_parts[-1]
            terms.extend(
                token
                for token in re.findall(r"[A-Za-z][A-Za-z0-9_-]*", leaf)
                if len(token) >= 3 and token.casefold() not in ignored
            )
        return self._ordered_unique(terms)

    def _version_question_topic_identities(self, plan: RetrievalPlan) -> list[str]:
        ignored = {
            "block", "complete", "example", "exact", "give", "how", "input",
            "keyword", "keywords", "orca", "parameter", "parameters", "since",
            "syntax", "version", "which",
        }
        return self._ordered_unique(
            identity
            for identity in (
                self._topic_identity(str(term))
                for term in [*plan.entities, *plan.keywords]
            )
            if len(identity) >= 3 and identity not in ignored
        )

    def _version_topic_identities(
        self,
        plan: RetrievalPlan,
        items: list[RetrievedItem],
    ) -> list[str]:
        return self._ordered_unique([
            *self._version_question_topic_identities(plan),
            *(self._topic_identity(term) for term in self._direct_section_topic_terms(plan, items)),
        ])

    def _version_direct_topic_identities(
        self,
        plan: RetrievalPlan,
        items: list[RetrievedItem],
    ) -> list[str]:
        """Return explicit query identities plus source-grounded acronym aliases."""
        explicit = self._ordered_unique(
            identity
            for token in self._extract_query_tokens(plan)
            if self._looks_like_literal_token(token)
            for identity in [self._topic_identity(token)]
            if len(identity) >= 3 and identity != "orca" and not identity.isdigit()
        )
        if not explicit:
            explicit = self._version_question_topic_identities(plan)
        explicit = explicit[:1]
        direct = list(explicit)
        for item in items[:10]:
            section_parts = [part.strip() for part in item.source_section.split("/")]
            leaf = section_parts[-2] if len(section_parts) > 1 else (section_parts[-1] if section_parts else "")
            leaf_identity = self._topic_identity(leaf)
            for identity in explicit:
                if identity not in leaf_identity:
                    continue
                words = re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", leaf)
                explicit_index = next(
                    (
                        index
                        for index, word in enumerate(words)
                        if self._topic_identity(word) == identity
                    ),
                    len(words),
                )
                prefix_words = words[:explicit_index]
                for start in range(len(prefix_words)):
                    components = []
                    for word in prefix_words[start:]:
                        plain = word.replace("-", "")
                        components.append(
                            plain if plain.isupper() else plain[:1]
                        )
                    acronym = self._topic_identity("".join(components))
                    if (
                        3 <= len(acronym) < len(identity)
                        and identity.endswith(acronym)
                    ):
                        direct.append(acronym)
        return self._ordered_unique(direct)

    def _row_matches_topic_identity(
        self,
        row: dict[str, Any],
        identities: list[str],
    ) -> bool:
        text = " ".join(
            str(row.get(field) or "")
            for field in ("name", "description", "evidence")
        )
        tokens = [
            self._topic_identity(token)
            for token in re.findall(r"[!%]?[A-Za-z0-9]+(?:[-_/][A-Za-z0-9]+)*", text)
        ]
        return any(
            token == identity or token.startswith(identity) or token.endswith(identity)
            for identity in identities
            for token in tokens
            if token
        )

    def _lookup_manual_source_versions(
        self,
        session: Any,
        items: list[RetrievedItem],
    ) -> list[str]:
        versions = self._ordered_unique(
            value
            for item in items
            for value in [
                item.title_text,
                str(item.raw.get("source_document") or ""),
                *(snippet.title for snippet in item.source_snippets),
            ]
            if value
        )
        source_uids = self._ordered_unique(
            uid
            for item in items
            for uid in (item.source_section_uid, item.source_chunk_uid)
            if uid
        )
        if source_uids:
            rows = session.run(
                MANUAL_SOURCE_VERSION_LOOKUP,
                {
                    "uids": source_uids,
                    "graph_namespace": self.cfg.graph_namespace,
                    "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
                },
            ).data()
            versions = self._ordered_unique([
                *versions,
                *(str(row.get("source_version") or "") for row in rows),
            ])
        return versions[:4]

    def _run_path_template_recall(
        self,
        session: Any,
        plan: RetrievalPlan,
        grouped: dict[str, list[RetrievedItem]],
        diagnostics: dict[str, Any],
    ) -> dict[str, list[RetrievedItem]]:
        if not self.cfg.enable_path_template_recall:
            return {}
        promoted_by_route: dict[str, list[RetrievedItem]] = defaultdict(list)
        detail_cache: dict[str, dict[str, Any]] = {}
        for route, route_items in grouped.items():
            promoted_specs: list[tuple[str, float, str, str]] = []
            for item in route_items[: max(1, self.cfg.max_controlled_paths_per_item + 1)]:
                templates = self._templates_for_item(item)
                for spec in self._select_first_hop_candidates(item, templates)[: self.cfg.max_controlled_paths_per_item]:
                    neighbor = spec["neighbor"]
                    promoted_specs.append((neighbor.uid, item.score * (0.62 + min(0.18, plan.retrieval_bias.path_recall_weight)), route, f"first_hop::{item.uid}"))
                    if plan.retrieval_bias.enable_deeper_expansion:
                        second_candidates = self._fetch_semantic_neighbors_for_uid(session, neighbor.uid, self.cfg.second_hop_neighbor_limit)
                        second = self._select_second_hop(item, neighbor, spec["template"], second_candidates, plan.retrieval_bias)
                        if second is not None:
                            promoted_specs.append((second.uid, item.score * (0.48 + min(0.14, plan.retrieval_bias.path_recall_weight)), route, f"second_hop::{item.uid}"))
            if not promoted_specs:
                continue
            detail_rows = self._lookup_searchable_details(session, [uid for uid, _, _, _ in promoted_specs])
            detail_cache.update(detail_rows)
            merged: dict[str, RetrievedItem] = {}
            for uid, score, target_route, strategy in promoted_specs:
                row = detail_cache.get(uid)
                if not row:
                    continue
                item = self._row_to_item(
                    target_route,
                    {**row, "score": score},
                    score_scale=1.0,
                    retrieval_strategy=f"hybrid_path_recall::{strategy}",
                    search_route=target_route,
                    query_text=uid,
                )
                self._merge_candidates(merged, [item])
            promoted = sorted(merged.values(), key=lambda item: item.score, reverse=True)[: self.cfg.promoted_path_item_limit]
            diagnostics["hybrid_path_recall_count"] += len(promoted)
            if promoted:
                promoted_by_route[route] = promoted
        return promoted_by_route

    def _lookup_searchable_details(self, session: Any, uids: Iterable[str]) -> dict[str, dict[str, Any]]:
        lookup_uids = [uid for uid in self._ordered_unique(uids) if uid]
        if not lookup_uids:
            return {}
        rows = session.run(
            BATCH_SEARCHABLE_DETAIL_LOOKUP,
            {
                "uids": lookup_uids,
                "graph_namespace": self.cfg.graph_namespace,
                "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
            },
        ).data()
        return {row.get("lookup_key", "") or row.get("uid", ""): row for row in rows}

    def _hydrate_source_snippets(self, session: Any, items: list[RetrievedItem], diagnostics: dict[str, Any]) -> None:
        if not items:
            return
        lookup_uids = self._ordered_unique(
            uid
            for item in items
            for uid in [item.source_chunk_uid, item.source_section_uid, *[ref.source_uid for ref in item.source_chunks], *[ref.source_uid for ref in item.source_sections]]
            if uid
        )
        if not lookup_uids:
            return
        rows = session.run(
            BATCH_SOURCE_SNIPPET_LOOKUP,
            {
                "uids": lookup_uids,
                "graph_namespace": self.cfg.graph_namespace,
                "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
            },
        ).data()
        snippet_lookup: dict[str, SourceSnippet] = {}
        for row in rows:
            snippet_lookup[row.get("lookup_key", "") or row.get("source_uid", "")] = SourceSnippet(
                source_uid=row.get("source_uid", "") or "",
                source_name=row.get("source_name", "") or "",
                source_kind=row.get("source_kind", "") or "",
                title=row.get("title", "") or "",
                path_text=row.get("path_text", "") or "",
                snippet_text=self._truncate_text(row.get("snippet_text", "") or "", self.cfg.snippet_char_limit),
            )
        count = 0
        for item in items:
            ordered = []
            for uid in [item.source_chunk_uid, item.source_section_uid, *[ref.source_uid for ref in item.source_chunks], *[ref.source_uid for ref in item.source_sections]]:
                if uid and uid in snippet_lookup and uid not in {s.source_uid for s in ordered}:
                    ordered.append(snippet_lookup[uid])
            item.source_snippets = ordered[: self.cfg.max_source_snippets_per_item]
            count += len(item.source_snippets)
        diagnostics["source_snippet_count"] = count

    def _truncate_text(self, text: str, limit: int) -> str:
        clean = " ".join((text or "").split())
        return clean[:limit] + ("..." if len(clean) > limit else "")

    def _fetch_semantic_neighbors_for_uid(self, session: Any, uid: str, limit: int) -> list[NeighborRef]:
        if not uid:
            return []
        rows = session.run(
            SEMANTIC_NEIGHBOR_LOOKUP,
            {
                "uids": [uid],
                "graph_namespace": self.cfg.graph_namespace,
                "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
                "limit": limit,
            },
        ).data()
        for row in rows:
            if (row.get("uid", "") or "") == uid:
                return [self._neighbor_from_row(rec) for rec in (row.get("neighbors", []) or [])]
        return []

    def _search_route_with_fallback(
        self,
        session: Any,
        plan: RetrievalPlan,
        route: str,
        diagnostics: dict[str, Any],
        *,
        run_exact_lookup: bool = True,
    ) -> tuple[list[RetrievedItem], str, list[dict[str, Any]], dict[str, Any]]:
        query_variants = self._build_query_variants(plan, route)
        primary_query = query_variants[0] if query_variants else self._compose_query_text(plan, route)
        attempt_log: list[dict[str, Any]] = []
        fallback_log: dict[str, Any] = {
            "route": route,
            "recovered_from_low_hit": False,
            "route_widening_used": False,
            "index_widening_used": False,
            "mention_backoff_used": False,
        }

        merged: dict[str, RetrievedItem] = {}
        lexical_terms = self._build_lexical_terms(plan, route)
        fallback_log["lexical_exact_used"] = False
        fallback_log["lexical_terms"] = lexical_terms
        if (
            run_exact_lookup
            and self.cfg.enable_lexical_alias_resolution
            and self.cfg.enable_exact_canonical_lookup
            and lexical_terms
        ):
            exact_terms = (
                self._exact_literal_terms(plan)
                if "syntax" in plan.routes
                else [term for term in lexical_terms if self._looks_like_literal_token(term)]
            )
            exact_items = self._run_exact_lexical_bundle(
                session,
                original_route=route,
                query_terms=exact_terms,
                attempt_log=attempt_log,
            )
            self._merge_candidates(merged, exact_items)
            if exact_items:
                fallback_log["lexical_exact_used"] = True
        comparison_terms = self._comparison_terms(plan) if route == "content" else []
        if comparison_terms:
            primary_items = self._run_comparison_concept_bundle(
                session,
                route=route,
                question=plan.question,
                comparison_terms=comparison_terms,
                attempt_log=attempt_log,
            )
        else:
            primary_items = self._run_attempt_bundle(
                session,
                original_route=route,
                search_route=route,
                cypher=ROUTE_TO_QUERY[route],
                index_name=ROUTE_TO_INDEX[route],
                query_variants=query_variants,
                limit=self.cfg.top_k_per_route,
                score_scale=1.0,
                strategy="primary",
                attempt_log=attempt_log,
                minimum_attempts=(
                    min(
                        3,
                        max(2, len(self._focused_syntax_groups(plan))),
                    )
                    if route == "syntax" and self._syntax_intent_term(plan.question)
                    else 1
                ),
                preserve_attempt_representatives=(
                    route == "syntax" and bool(self._syntax_intent_term(plan.question))
                ),
            )
        self._merge_candidates(merged, primary_items)

        if not self.cfg.enable_zero_hit_fallback or len(merged) >= self.cfg.min_route_hits_before_fallback:
            return self._finalize_route_items(merged), primary_query, attempt_log, fallback_log

        fallback_log["recovered_from_low_hit"] = True

        if self.cfg.enable_route_widening:
            for fallback_route in ROUTE_FALLBACK_ROUTES.get(route, ()):
                widened_variants = self._build_query_variants(plan, fallback_route)
                widened_items = self._run_attempt_bundle(
                    session,
                    original_route=route,
                    search_route=fallback_route,
                    cypher=ROUTE_TO_QUERY[fallback_route],
                    index_name=ROUTE_TO_INDEX[fallback_route],
                    query_variants=widened_variants,
                    limit=self.cfg.top_k_per_route,
                    score_scale=0.92,
                    strategy=f"route_widen::{fallback_route}",
                    attempt_log=attempt_log,
                )
                self._merge_candidates(merged, widened_items)
                if widened_items:
                    fallback_log["route_widening_used"] = True
                if len(merged) >= self.cfg.min_route_hits_before_fallback:
                    break

        if len(merged) < self.cfg.min_route_hits_before_fallback and self.cfg.enable_index_widening:
            ascii_variants = self._build_query_variants(plan, route, ascii_bias=True)
            widened_specs = [
                (ENTITY_SEARCH, self.cfg.fulltext_index_entity, 0.88, "index_widen::entity"),
                (ENTITY_SEARCH, self.cfg.fulltext_index_other, 0.82, "index_widen::other"),
                (STRUCTURE_SEARCH, self.cfg.fulltext_index_structure, 0.8, "index_widen::structure"),
            ]
            for cypher, index_name, score_scale, strategy in widened_specs:
                widened_items = self._run_attempt_bundle(
                    session,
                    original_route=route,
                    search_route=route,
                    cypher=cypher,
                    index_name=index_name,
                    query_variants=ascii_variants or query_variants,
                    limit=max(self.cfg.top_k_per_route, self.cfg.mention_backoff_source_limit),
                    score_scale=score_scale,
                    strategy=strategy,
                    attempt_log=attempt_log,
                )
                self._merge_candidates(merged, widened_items)
                if widened_items:
                    fallback_log["index_widening_used"] = True
                if len(merged) >= self.cfg.min_route_hits_before_fallback:
                    break

        if len(merged) < self.cfg.min_route_hits_before_fallback and self.cfg.enable_mention_backoff:
            mention_items = self._run_mention_backoff(
                session,
                plan=plan,
                route=route,
                query_variants=self._build_query_variants(plan, route, ascii_bias=True),
                attempt_log=attempt_log,
            )
            self._merge_candidates(merged, mention_items)
            if mention_items:
                fallback_log["mention_backoff_used"] = True

        return self._finalize_route_items(merged), primary_query, attempt_log, fallback_log

    def _comparison_terms(self, plan: RetrievalPlan) -> list[str]:
        if not is_comparison_question(plan.question):
            return []
        candidates = [
            *plan.entities,
            *[
                token
                for token in self._extract_query_tokens(plan)
                if self._looks_like_literal_token(token)
            ],
        ]
        terms: list[str] = []
        identities: set[str] = set()
        for token in candidates:
            identity = re.sub(
                r"[^A-Za-z0-9]+",
                "",
                self._strip_lexical_token(token),
            ).casefold()
            if not identity or identity == "orca" or identity in identities:
                continue
            identities.add(identity)
            terms.append(token)
            if len(terms) == 3:
                break
        return terms

    def _run_comparison_concept_bundle(
        self,
        session: Any,
        *,
        route: str,
        question: str,
        comparison_terms: list[str],
        attempt_log: list[dict[str, Any]],
    ) -> list[RetrievedItem]:
        """Retrieve bounded evidence for each side of a comparison separately."""
        merged: dict[str, RetrievedItem] = {}
        reserved_uids: set[str] = set()
        # A few extra candidates let us prefer an explanatory node over a
        # higher-scoring configuration-token node without adding DB queries.
        per_term_limit = 12
        for order, term in enumerate(comparison_terms):
            escaped = self._escape_lucene_term(term)
            separatorless = self._escape_lucene_term(
                re.sub(r"[^A-Za-z0-9]+", "", self._strip_lexical_token(term))
            )
            alternatives = self._ordered_unique(
                value for value in (escaped, separatorless) if value
            )
            if not alternatives:
                continue
            query_text = (
                alternatives[0]
                if len(alternatives) == 1
                else f"({' OR '.join(alternatives)})"
            )
            rows = session.run(
                ENTITY_SEARCH,
                {
                    "query": query_text,
                    "limit": per_term_limit,
                    "index_name": self.cfg.fulltext_index_entity,
                    "graph_namespace": self.cfg.graph_namespace,
                    "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
                },
            ).data()
            attempt_log.append({
                "strategy": "comparison_concept",
                "search_route": route,
                "index_name": self.cfg.fulltext_index_entity,
                "query": query_text,
                "term": term,
                "hit_count": len(rows),
            })
            items = [
                self._row_to_item(
                    route,
                    row,
                    retrieval_strategy="comparison_concept",
                    search_route=route,
                    query_text=query_text,
                )
                for row in rows
            ]
            representative = self._select_comparison_representative(
                items,
                term=term,
                question=question,
                excluded_uids=reserved_uids,
            )
            if representative is not None:
                reserved_uids.add(representative.uid)
                representative.raw["comparison_terms"] = [term]
                representative.raw["comparison_order"] = order
            self._merge_candidates(merged, items)
        return self._finalize_route_items(merged)

    def _select_comparison_representative(
        self,
        items: list[RetrievedItem],
        *,
        term: str,
        question: str,
        excluded_uids: set[str] | None = None,
    ) -> RetrievedItem | None:
        """Choose a useful explanation node, not merely the top token match."""
        excluded_uids = excluded_uids or set()
        candidates = [
            item for item in items
            if item.uid and item.uid not in excluded_uids
        ]
        if not candidates:
            return None
        return max(
            candidates,
            key=lambda item: self._comparison_representative_key(
                item,
                term=term,
                question=question,
            ),
        )

    def _comparison_representative_key(
        self,
        item: RetrievedItem,
        *,
        term: str,
        question: str,
    ) -> tuple[int, int, int, int, int, int, int, int, float]:
        low_information_kinds = {
            "EnvironmentVariable",
            "TemplateVariable",
            "SyntaxParameter",
        }
        explanatory_kinds = {
            "Concept",
            "Module",
            "Program",
            "Content",
            "Recommendation",
            "UseCase",
            "WorkflowStep",
        }
        if item.kind in low_information_kinds:
            kind_priority = 0
        elif item.kind in explanatory_kinds:
            kind_priority = 2
        else:
            kind_priority = 1

        clean_term = self._strip_lexical_token(term)
        term_identity = re.sub(r"[^A-Za-z0-9]+", "", clean_term).casefold()
        name_identity = re.sub(r"[^A-Za-z0-9]+", "", item.name).casefold()
        exact_name = int(bool(term_identity) and name_identity == term_identity)

        term_pattern = re.escape(clean_term)
        standalone_name = int(bool(clean_term) and bool(re.search(
            rf"(?<![A-Za-z0-9]){term_pattern}(?![A-Za-z0-9])",
            item.name,
            re.IGNORECASE,
        )))
        acronym_expansion = int(
            clean_term.isalnum()
            and clean_term.upper() == clean_term
            and bool(re.search(rf"\({term_pattern}\)", item.name, re.IGNORECASE))
        )
        specialized_name = int(bool(clean_term) and bool(re.search(
            rf"(?:[/\-]{term_pattern}|{term_pattern}[/\-])",
            item.name,
            re.IGNORECASE,
        )))

        def word_identity(token: str) -> str:
            lowered = token.casefold()
            return lowered[:-1] if len(lowered) > 4 and lowered.endswith("s") else lowered

        context_terms = {
            word_identity(token)
            for token in re.findall(r"[A-Za-z][A-Za-z0-9_-]{2,}", question or "")
            if token.casefold() not in {
                "and", "are", "compare", "comparison", "differ", "differs",
                "difference", "different", "each", "explain", "for", "from",
                "how", "into", "orca", "should", "than", "the", "their",
                "them", "these", "this", "used", "using", "versus", "what",
                "when", "where", "which", "with",
            }
            and re.sub(r"[^a-z0-9]+", "", token.casefold()) != term_identity
        }
        name_words = {
            word_identity(token)
            for token in re.findall(r"[A-Za-z][A-Za-z0-9_-]{2,}", item.name)
        }
        context_overlap = len(context_terms & name_words)

        explanation = " ".join(
            part.strip() for part in (item.description, item.evidence) if part.strip()
        )
        has_explanation = int(
            len(re.sub(r"\s+", " ", explanation))
            > len(re.sub(r"\s+", " ", item.name)) + 12
        )
        descriptive_words = min(6, len(re.findall(r"[A-Za-z]{2,}", item.name)))
        return (
            kind_priority,
            context_overlap,
            exact_name,
            acronym_expansion,
            standalone_name,
            1 - specialized_name,
            has_explanation,
            descriptive_words,
            item.score,
        )

    def _bounded_with_comparison_coverage(
        self,
        ranked_items: list[RetrievedItem],
        limit: int,
    ) -> list[RetrievedItem]:
        if limit <= 0:
            return []
        literal_representatives: dict[str, RetrievedItem] = {}
        for item in ranked_items:
            for identity in item.raw.get("exact_literal_identities") or []:
                literal_representatives.setdefault(str(identity), item)
        selected: list[RetrievedItem] = []
        selected_uids: set[str] = set()
        for item in literal_representatives.values():
            if item.uid not in selected_uids:
                selected.append(item)
                selected_uids.add(item.uid)
        representatives: dict[int, RetrievedItem] = {}
        for item in ranked_items:
            order = item.raw.get("comparison_order")
            if isinstance(order, int) and order not in representatives:
                representatives[order] = item
        for key in sorted(representatives):
            item = representatives[key]
            if item.uid not in selected_uids:
                selected.append(item)
                selected_uids.add(item.uid)
        query_representatives: dict[int, RetrievedItem] = {}
        for item in ranked_items:
            for order in item.raw.get("query_variant_orders") or []:
                if isinstance(order, int) and order not in query_representatives:
                    query_representatives[order] = item
        for key in sorted(query_representatives):
            item = query_representatives[key]
            if item.uid not in selected_uids:
                selected.append(item)
                selected_uids.add(item.uid)
        selected.extend(item for item in ranked_items if item.uid not in selected_uids)
        return selected[:limit]

    def _build_lexical_terms(self, plan: RetrievalPlan, route: str) -> list[str]:
        if not self.cfg.enable_lexical_alias_resolution:
            return []
        tokens = self._extract_query_tokens(plan)
        technical_tokens = [token for token in tokens if self._looks_like_literal_token(token)]
        other_tokens = [token for token in tokens if not self._looks_like_literal_token(token)]
        families = [
            self._lexical_family_for_token(token, route)
            for token in [*technical_tokens, *other_tokens]
        ]
        ordered: list[str] = []
        for family in families:
            if family:
                ordered.append(family[0])
        for family in families:
            ordered.extend(family[1:])
        return self._ordered_unique(term for term in ordered if term)[: self.cfg.lexical_family_limit]

    def _lexical_family_for_token(self, token: str, route: str) -> list[str]:
        clean = (token or '').strip()
        if not clean:
            return []
        stripped = self._strip_lexical_token(clean)
        lowered = stripped.lower()
        family: list[str] = []

        def add(value: str) -> None:
            if value and value not in family:
                family.append(value)

        looks_literal = self._looks_like_literal_token(clean)
        if looks_literal:
            add(clean)
            add(stripped)
            lowered_stripped = stripped.lower()
            if lowered_stripped and lowered_stripped != stripped:
                add(lowered_stripped)
            separatorless = re.sub(r"[^a-z0-9]+", "", lowered_stripped)
            if separatorless and separatorless != lowered_stripped:
                add(separatorless)
            if stripped and any(ch.isalpha() for ch in stripped):
                add(stripped.upper())
                add(stripped.capitalize())
                title_like = stripped[:1].upper() + stripped[1:].lower() if len(stripped) > 1 else stripped.upper()
                add(title_like)
                if clean.startswith(('!', '%')):
                    add(f'!{stripped}')
                    add(f'%{stripped}')
                else:
                    add(f'!{stripped}')
                    add(f'%{stripped}')
        else:
            add(clean)
            if stripped != clean:
                add(stripped)
        if route in {'syntax', 'troubleshooting'} and stripped:
            add(stripped.lower())
        return family

    def _looks_like_literal_token(self, token: str) -> bool:
        return is_technical_literal_token(token)

    def _strip_lexical_token(self, token: str) -> str:
        clean = re.sub(r"[^A-Za-z0-9_./()\-]+", "", re.sub(r"^[!%]+", "", token or ""))
        return clean.strip(".-")

    def _literal_identity(self, token: str) -> str:
        return re.sub(
            r"[^a-z0-9]+",
            "",
            self._strip_lexical_token(token).casefold(),
        )

    def _exact_literal_terms(self, plan: RetrievalPlan) -> list[str]:
        """Return explicit canonical identifiers requested by a syntax query."""
        terms_by_identity: dict[str, str] = {}
        source_terms = list(plan.entities)
        if not source_terms:
            source_terms = [
                token
                for token in self._extract_query_tokens(plan)
                if self._looks_like_literal_token(token)
                and self._literal_identity(token) != "orca"
            ]
        for term in source_terms:
            identity = self._literal_identity(term)
            if identity and identity not in terms_by_identity:
                terms_by_identity[identity] = term
        return list(terms_by_identity.values())

    def _escape_lucene_term(self, token: str) -> str:
        clean = (token or "").strip().strip("'\"`[]{}:;,\\").rstrip(".")
        clean = re.sub(r"^[!%]+", "", clean)
        if not clean or clean.casefold() in {"and", "or", "not"}:
            return ""
        return re.sub(
            r"(&&|\|\||[+\-!(){}\[\]^\"~*?:\\/])",
            lambda match: "\\" + match.group(0),
            clean,
        )

    def _focused_syntax_groups(self, plan: RetrievalPlan) -> list[list[str]]:
        groups: dict[str, dict[str, Any]] = {}
        exact_identities = {
            self._literal_identity(term) for term in self._exact_literal_terms(plan)
        }
        for position, token in enumerate(self._extract_query_tokens(plan)):
            if (
                not self._looks_like_literal_token(token)
                and self._literal_identity(token) not in exact_identities
            ):
                continue
            stripped = self._strip_lexical_token(token)
            identity = self._literal_identity(stripped)
            escaped = self._escape_lucene_term(stripped)
            if not identity or not escaped:
                continue
            explicit_syntax_form = token.startswith(("!", "%")) or any(
                separator in stripped for separator in ("_", ".", "/", "(")
            )
            letters = [char for char in stripped if char.isalpha()]
            mixed_case_identifier = (
                not any(char.isdigit() for char in stripped)
                and "-" not in stripped
                and any(char.isupper() for char in stripped[1:])
                and not all(char.isupper() for char in letters)
            )
            structured_form = any(char.isdigit() for char in stripped) or "-" in stripped
            if explicit_syntax_form:
                priority = 0
            elif mixed_case_identifier:
                priority = 1
            elif structured_form:
                priority = 2
            else:
                priority = 3
            group = groups.setdefault(
                identity,
                {"position": position, "priority": priority, "terms": []},
            )
            group["priority"] = min(group["priority"], priority)
            if all(existing.casefold() != escaped.casefold() for existing in group["terms"]):
                group["terms"].append(escaped)
            separatorless = self._escape_lucene_term(re.sub(r"[^A-Za-z0-9]+", "", stripped))
            if separatorless and all(
                existing.casefold() != separatorless.casefold()
                for existing in group["terms"]
            ):
                group["terms"].append(separatorless)
        candidates = list(groups.values())
        if len(candidates) > 1:
            candidates = [
                group
                for identity, group in groups.items()
                if identity != "orca"
            ] or candidates
        ordered = sorted(candidates, key=lambda group: (group["priority"], group["position"]))
        selected = ordered[:3]
        if ordered:
            last_mentioned = max(ordered, key=lambda group: group["position"])
            if last_mentioned not in selected:
                selected.append(last_mentioned)
        for group in ordered:
            if len(selected) == 4:
                break
            if group not in selected:
                selected.append(group)
        return [group["terms"][:2] for group in selected]

    def _syntax_intent_term(self, question: str) -> str:
        words = {token.casefold() for token in TOKEN_PATTERN.findall(question or "")}
        for term in ("input", "example", "template", "keyword", "keywords", "syntax", "block", "command", "parameter", "parameters"):
            if term in words:
                return term
        return ""

    def _run_exact_lexical_bundle(
        self,
        session: Any,
        *,
        original_route: str,
        query_terms: list[str],
        attempt_log: list[dict[str, Any]],
    ) -> list[RetrievedItem]:
        escaped_terms: list[str] = []
        escaped_keys: set[str] = set()
        for term in query_terms:
            escaped = self._escape_lucene_term(term)
            if escaped and escaped.casefold() not in escaped_keys:
                escaped_keys.add(escaped.casefold())
                escaped_terms.append(escaped)
        if not escaped_terms:
            return []
        candidate_query = " OR ".join(escaped_terms)
        candidate_limit = max(self.cfg.lexical_exact_limit * 3, self.cfg.top_k_per_route)
        rows = session.run(
            ENTITY_SEARCH,
            {
                'query': candidate_query,
                'limit': candidate_limit,
                'index_name': self.cfg.fulltext_index_entity,
                'graph_namespace': self.cfg.graph_namespace,
                'use_namespace_filter': self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
            },
        ).data()
        requested_identities = self._ordered_unique(
            self._literal_identity(term) for term in query_terms
        )
        identity_set = set(requested_identities)
        exact_rows = []
        for row in rows:
            primary_values = [row.get("name", ""), row.get("uid", "")]
            alias_values = row.get("aliases") or []
            if not isinstance(alias_values, (list, tuple, set)):
                alias_values = [alias_values]
            primary_identities = {
                self._literal_identity(str(value)) for value in primary_values
            }
            alias_identities = {
                self._literal_identity(str(value)) for value in alias_values
            }
            matched_identities = [
                identity
                for identity in requested_identities
                if identity in primary_identities or identity in alias_identities
            ]
            if matched_identities:
                ranked_row = dict(row)
                ranked_row["fulltext_score"] = row.get("score", 0.0)
                ranked_row["score"] = (
                    5.2
                    if any(identity in primary_identities for identity in matched_identities)
                    else 4.9
                )
                ranked_row["exact_literal_identities"] = matched_identities
                exact_rows.append(ranked_row)
        exact_rows.sort(
            key=lambda row: (float(row.get("score", 0.0)), float(row.get("fulltext_score", 0.0))),
            reverse=True,
        )
        attempt_log.append({
            'strategy': 'lexical_exact',
            'search_route': original_route,
            'index_name': self.cfg.fulltext_index_entity,
            'query': candidate_query,
            'candidate_count': len(rows),
            'hit_count': len(exact_rows),
            'requested_identities': requested_identities[:8],
            'matched_identities': self._ordered_unique(
                identity
                for row in exact_rows
                for identity in row.get("exact_literal_identities", [])
                if identity in identity_set
            )[:8],
            'item_matches': [
                {
                    'uid': str(row.get('uid') or '')[:128],
                    'identities': list(row.get('exact_literal_identities') or [])[:8],
                }
                for row in exact_rows[:8]
            ],
        })
        merged: dict[str, RetrievedItem] = {}
        for row in exact_rows[: self.cfg.lexical_exact_limit]:
            item = self._row_to_item(
                original_route,
                row,
                score_scale=self.cfg.lexical_exact_score_scale,
                retrieval_strategy='lexical_exact',
                search_route=original_route,
                query_text=candidate_query,
            )
            item.raw['literal_seed'] = True
            item.raw['literal_seed_terms'] = query_terms[:6]
            self._merge_candidates(merged, [item])
        return self._finalize_route_items(merged)

    def _literal_match_summary(self, diagnostics: dict[str, Any]) -> dict[str, Any]:
        """Summarize exact canonical-name coverage without judging answer quality."""
        requested = self._ordered_unique(
            str(identity)
            for identity in diagnostics.get("requested_literal_identities", [])
            if identity
        )[:8]
        if not requested:
            return {}
        matched: list[str] = []
        item_matches: list[set[str]] = []
        for attempts in (diagnostics.get("query_attempts") or {}).values():
            for attempt in attempts or []:
                if attempt.get("strategy") != "lexical_exact":
                    continue
                matched.extend(
                    str(identity)
                    for identity in attempt.get("matched_identities", [])
                    if identity
                )
                item_matches.extend(
                    {
                        str(identity)
                        for identity in row.get("identities", [])
                        if identity
                    }
                    for row in attempt.get("item_matches", [])
                    if isinstance(row, dict)
                )
        matched = [
            identity
            for identity in self._ordered_unique(matched)
            if identity in requested
        ][:8]
        missing = [identity for identity in requested if identity not in matched]
        one_item_covers_request = any(
            set(requested).issubset(identities) for identities in item_matches
        )
        status = (
            "direct"
            if not missing and one_item_covers_request
            else ("partial" if matched else "missing")
        )
        if status == "direct":
            reason = "one_item_covers_all_requested_literals"
        elif matched and not missing:
            reason = "requested_literals_only_match_across_separate_items"
        elif matched:
            reason = "some_requested_literals_are_missing"
        else:
            reason = "no_requested_literal_has_an_exact_canonical_match"
        return {
            "status": status,
            "reason": reason,
            "basis": "exact_canonical_literal_identity",
            "requested": requested,
            "matched": matched,
            "missing": missing,
            "boundary": (
                "Direct requires one canonical graph item to cover every requested literal; "
                "matches from separate items are not combined. This does not certify that "
                "the synthesized answer or input is complete or correct."
            ),
        }

    def _build_query_variants(
        self,
        plan: RetrievalPlan,
        route: str,
        *,
        ascii_bias: bool = False,
    ) -> list[str]:
        base = self._compose_query_text(plan, route)
        if not self.cfg.enable_query_normalization:
            return [base] if base else []
        raw_tokens = self._extract_query_tokens(plan)
        raw_expanded_tokens = self._expand_query_tokens(raw_tokens)
        if ascii_bias:
            raw_expanded_tokens = [
                token for token in raw_expanded_tokens if all(ord(char) < 128 for char in token)
            ]

        expanded_tokens = self._ordered_unique(
            escaped
            for escaped in (
                self._escape_lucene_term(token) for token in raw_expanded_tokens
            )
            if escaped
        )

        route_hints = list(ROUTE_QUERY_HINTS.get(route, ()))
        core_tokens = expanded_tokens[: self.cfg.keyword_limit]
        ascii_tokens = self._ordered_unique(
            escaped
            for escaped in (
                self._escape_lucene_term(token)
                for token in raw_expanded_tokens
                if all(ord(char) < 128 for char in token)
            )
            if escaped
        )
        stripped_special = self._ordered_unique(
            escaped
            for escaped in (
                self._escape_lucene_term(token.lstrip("!%"))
                for token in raw_tokens
                if token.startswith(("!", "%")) and token.lstrip("!%")
            )
            if escaped
        )
        lexical_variants = self._ordered_unique(
            escaped
            for escaped in (
                self._escape_lucene_term(token)
                for token in self._build_lexical_terms(plan, route)
            )
            if escaped
        )[: min(4, self.cfg.keyword_limit)]
        variants: list[str] = []

        def add_variant(parts: list[str]) -> None:
            candidate = " ".join(self._ordered_unique(part for part in parts if part)).strip()
            if candidate and candidate not in variants:
                variants.append(candidate)

        if route == "syntax":
            focused_groups = self._focused_syntax_groups(plan)
            focused_expressions = [
                terms[0] if len(terms) == 1 else f"({' OR '.join(terms)})"
                for terms in focused_groups
            ]
            if focused_expressions:
                if len(focused_expressions) == 1:
                    add_variant(focused_expressions)
                else:
                    add_variant([" AND ".join(focused_expressions[:2])])
                intent_term = self._syntax_intent_term(plan.question)
                if intent_term:
                    intent_terms = ["input"]
                    if intent_term != "input":
                        intent_terms.append(intent_term)
                    intent_expression = (
                        intent_terms[0]
                        if len(intent_terms) == 1
                        else f"({' OR '.join(intent_terms)})"
                    )
                    first_terms = focused_groups[0]
                    first_expression = (
                        first_terms[0]
                        if len(first_terms) == 1
                        else f"({' OR '.join(first_terms)})"
                    )
                    add_variant([f"{first_expression} AND {intent_expression}"])
                    if len(focused_groups) > 1:
                        last_terms = focused_groups[-1]
                        last_expression = (
                            last_terms[0]
                            if len(last_terms) == 1
                            else f"({' OR '.join(last_terms)})"
                        )
                        add_variant([f"{last_expression} AND {intent_expression}"])
                    alternatives = [term for terms in focused_groups for term in terms]
                    add_variant([f"({' OR '.join(alternatives)}) AND {intent_expression}"])
        add_variant([base])
        if lexical_variants:
            add_variant(lexical_variants)
            add_variant(lexical_variants + route_hints[:3])
        add_variant(core_tokens + route_hints[:3])
        if ascii_tokens:
            add_variant(ascii_tokens[: self.cfg.keyword_limit] + route_hints[:4])
        if stripped_special:
            add_variant(self._ordered_unique(stripped_special)[:3] + route_hints[:4])
            if route in {"syntax", "troubleshooting"}:
                add_variant(self._ordered_unique(stripped_special)[:3] + ["usage", "parameter", "example"] + route_hints[:3])

        for token in raw_tokens[:2]:
            if token.startswith(("!", "%")):
                escaped = self._escape_lucene_term(token.lstrip("!%"))
                if escaped:
                    add_variant([escaped, *route_hints[:4]])

        return variants[: self.cfg.max_query_variants_per_route]

    def _extract_query_tokens(self, plan: RetrievalPlan) -> list[str]:
        candidates: list[str] = []
        for matched_token in TOKEN_PATTERN.findall(plan.question):
            candidates.extend(literal_token_forms(matched_token))
        candidates.extend(plan.entities)
        candidates.extend(plan.keywords)
        return self._ordered_unique(token for token in candidates if token)

    def _expand_query_tokens(self, tokens: list[str]) -> list[str]:
        expanded: list[str] = []
        for token in tokens:
            clean = token.strip()
            if not clean:
                continue
            expanded.append(clean)
            stripped = clean.lstrip("!%")
            stripped = stripped.strip("'\"`[]{}:;,.\\")
            if stripped and stripped != clean:
                expanded.append(stripped)
            alnum = re.sub(r"^[!%]+", "", clean)
            alnum = re.sub(r"[^A-Za-z0-9_.-]+", "", alnum)
            if alnum and alnum not in {clean, stripped}:
                expanded.append(alnum)
        return self._ordered_unique(expanded)

    def _run_attempt_bundle(
        self,
        session: Any,
        *,
        original_route: str,
        search_route: str,
        cypher: str,
        index_name: str,
        query_variants: list[str],
        limit: int,
        score_scale: float,
        strategy: str,
        attempt_log: list[dict[str, Any]],
        minimum_attempts: int = 1,
        preserve_attempt_representatives: bool = False,
    ) -> list[RetrievedItem]:
        merged: dict[str, RetrievedItem] = {}
        for attempt_index, query_text in enumerate(query_variants, start=1):
            rows = session.run(
                cypher,
                {
                    "query": query_text,
                    "limit": limit,
                    "index_name": index_name,
                    "graph_namespace": self.cfg.graph_namespace,
                    "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
                },
            ).data()
            attempt_log.append({
                "strategy": strategy,
                "search_route": search_route,
                "index_name": index_name,
                "query": query_text,
                "hit_count": len(rows),
            })
            items = [
                self._row_to_item(
                    original_route,
                    row,
                    score_scale=score_scale,
                    retrieval_strategy=strategy,
                    search_route=search_route,
                    query_text=query_text,
                )
                for row in rows
            ]
            if preserve_attempt_representatives and items:
                items[0].raw["query_variant_orders"] = [attempt_index - 1]
            self._merge_candidates(merged, items)
            if (
                attempt_index >= max(1, minimum_attempts)
                and len(merged) >= self.cfg.min_route_hits_before_fallback
            ):
                break
        ranked = sorted(merged.values(), key=lambda item: item.score, reverse=True)
        return self._bounded_with_comparison_coverage(ranked, self.cfg.top_k_per_route)

    def _run_mention_backoff(
        self,
        session: Any,
        *,
        plan: RetrievalPlan,
        route: str,
        query_variants: list[str],
        attempt_log: list[dict[str, Any]],
    ) -> list[RetrievedItem]:
        structure_hits = self._run_attempt_bundle(
            session,
            original_route=route,
            search_route="navigation",
            cypher=STRUCTURE_SEARCH,
            index_name=self.cfg.fulltext_index_structure,
            query_variants=query_variants,
            limit=self.cfg.mention_backoff_source_limit,
            score_scale=0.76,
            strategy="mention_backoff::structure_seed",
            attempt_log=attempt_log,
        )
        source_uids = self._ordered_unique(item.uid for item in structure_hits if item.uid)[: self.cfg.mention_backoff_source_limit]
        if not source_uids:
            return structure_hits[: self.cfg.top_k_per_route]

        query_terms = self._source_recall_query_terms(plan)
        rows = session.run(
            BATCH_SEARCHABLE_BY_SOURCE_UIDS,
            {
                "source_uids": source_uids,
                "per_source_limit": self.cfg.mention_backoff_item_limit_per_source,
                "query_terms": query_terms,
                "preferred_group": self._preferred_source_group(route),
                "graph_namespace": self.cfg.graph_namespace,
                "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
            },
        ).data()
        attempt_log.append({
            "strategy": "mention_backoff::source_recall",
            "search_route": route,
            "index_name": "source_uid_recall",
            "query": ", ".join(source_uids),
            "hit_count": sum(len(row.get("items", []) or []) for row in rows),
        })
        recalled: list[RetrievedItem] = []
        for row in rows:
            source_uid = row.get("lookup_key", "") or ""
            for item_row in row.get("items", []) or []:
                item = self._row_to_item(
                    route,
                    item_row,
                    score_scale=0.74,
                    retrieval_strategy="mention_backoff::anchored_item",
                    search_route=route,
                    query_text=source_uid,
                )
                item.score += self._mention_overlap_bonus(item, query_terms)
                recalled.append(item)

        merged: dict[str, RetrievedItem] = {}
        self._merge_candidates(merged, recalled)
        self._merge_candidates(merged, structure_hits)
        return self._finalize_route_items(merged)

    def _mention_overlap_bonus(self, item: RetrievedItem, query_terms: list[str]) -> float:
        haystack = " ".join(
            [
                item.name,
                item.description,
                item.evidence,
                item.path_text,
                item.title_text,
                item.source_section,
                item.source_section_uid,
                item.source_chunk_uid,
            ]
        ).lower()
        score = 0.0
        for term in query_terms:
            lowered = term.lower()
            if len(lowered) <= 1:
                continue
            if lowered in haystack:
                score += 0.04 if all(ord(ch) < 128 for ch in lowered) else 0.02
        return min(score, 0.18)

    def _merge_candidates(self, target: dict[str, RetrievedItem], items: list[RetrievedItem]) -> None:
        for item in items:
            if not item.uid:
                continue
            if item.uid not in target:
                target[item.uid] = item
            else:
                target[item.uid] = self._merge_items(target[item.uid], item)

    def _finalize_route_items(self, items: dict[str, RetrievedItem]) -> list[RetrievedItem]:
        ranked = sorted(items.values(), key=lambda item: item.score, reverse=True)
        return self._bounded_with_comparison_coverage(ranked, self.cfg.top_k_per_route)

    def _row_to_item(
        self,
        route: str,
        row: dict[str, Any],
        *,
        score_scale: float = 1.0,
        retrieval_strategy: str = "primary",
        search_route: str | None = None,
        query_text: str = "",
    ) -> RetrievedItem:
        item = RetrievedItem(
            uid=row.get("uid", ""),
            name=row.get("name", ""),
            kind=row.get("kind", ""),
            score=float(row.get("score", 0.0) or 0.0) * score_scale,
            route=route,
            retrieval_group=row.get("retrieval_group", "other") or "other",
            is_noncanonical_kind=bool(row.get("is_noncanonical_kind", False)),
            description=row.get("description", "") or "",
            evidence=row.get("evidence", "") or "",
            source_section=row.get("source_section", "") or "",
            source_section_uid=row.get("source_section_uid", "") or "",
            source_chunk_uid=row.get("source_chunk_uid", "") or "",
            path_text=row.get("path_text", "") or "",
            title_text=row.get("title_text", "") or "",
            raw=dict(row),
        )
        item.raw["retrieval_strategy"] = retrieval_strategy
        item.raw["search_route"] = search_route or route
        item.raw["query_text"] = query_text
        item.raw["all_text"] = " ".join(
            part for part in [
                item.name, item.description, item.evidence, item.path_text, item.title_text, item.source_section
            ] if part
        )
        return item

    def _hydrate_sources(self, session: Any, items: list[RetrievedItem], diagnostics: dict[str, Any]) -> None:
        if not items:
            return

        params = {
            "graph_namespace": self.cfg.graph_namespace,
            "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
        }

        uid_to_ref: dict[str, SourceRef] = {}
        if self.cfg.enable_uid_source_lookup:
            lookup_uids = sorted(
                {
                    uid
                    for item in items
                    for uid in (item.source_section_uid, item.source_chunk_uid)
                    if uid
                }
            )
            if lookup_uids:
                rows = session.run(BATCH_UID_LOOKUP, {**params, "uids": lookup_uids}).data()
                for row in rows:
                    uid_to_ref[row["lookup_key"]] = SourceRef(
                        source_uid=row.get("source_uid", "") or "",
                        source_name=row.get("source_name", "") or "",
                        source_kind=row.get("source_kind", "") or "",
                    )

        fallback_map: dict[str, SourceRef] = {}
        if self.cfg.fallback_to_text_source_match:
            unresolved_names = sorted(
                {
                    item.source_section
                    for item in items
                    if item.source_section
                    and not item.source_section_uid
                    and item.source_section not in fallback_map
                }
            )
            if unresolved_names:
                rows = session.run(BATCH_SOURCE_TEXT_LOOKUP, {**params, "source_names": unresolved_names}).data()
                for row in rows:
                    fallback_map[row["lookup_key"]] = SourceRef(
                        source_uid=row.get("source_uid", "") or "",
                        source_name=row.get("source_name_resolved", "") or "",
                        source_kind=row.get("source_kind", "") or "",
                    )
                diagnostics["text_source_fallback_used"] = True

        for item in items:
            section_refs: list[SourceRef] = []
            chunk_refs: list[SourceRef] = []
            if item.source_section_uid and item.source_section_uid in uid_to_ref:
                section_ref = uid_to_ref[item.source_section_uid]
                section_refs.append(
                    SourceRef(
                        source_uid=section_ref.source_uid,
                        source_name=section_ref.source_name,
                        source_kind=section_ref.source_kind,
                        source_role="section",
                    )
                )
                if not item.source_section:
                    item.source_section = section_ref.source_name
            elif item.source_section and item.source_section in fallback_map:
                section_ref = fallback_map[item.source_section]
                section_refs.append(
                    SourceRef(
                        source_uid=section_ref.source_uid,
                        source_name=section_ref.source_name,
                        source_kind=section_ref.source_kind,
                        source_role="section",
                    )
                )

            if item.source_chunk_uid and item.source_chunk_uid in uid_to_ref:
                chunk_ref = uid_to_ref[item.source_chunk_uid]
                chunk_refs.append(
                    SourceRef(
                        source_uid=chunk_ref.source_uid,
                        source_name=chunk_ref.source_name,
                        source_kind=chunk_ref.source_kind,
                        source_role="chunk",
                    )
                )

            item.source_sections = self._dedupe_sources(section_refs)
            item.source_chunks = self._dedupe_sources(chunk_refs)
            item.sources = [
                self._source_ref_to_dict(source_ref)
                for source_ref in (item.source_sections + item.source_chunks)
            ]

    def _hydrate_neighbors(self, session: Any, items: list[RetrievedItem], diagnostics: dict[str, Any]) -> None:
        item_uids = [item.uid for item in items if item.uid]
        if not item_uids:
            return

        params = {
            "uids": item_uids,
            "graph_namespace": self.cfg.graph_namespace,
            "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
        }

        semantic_rows = session.run(
            SEMANTIC_NEIGHBOR_LOOKUP,
            {**params, "limit": self.cfg.semantic_neighbor_limit},
        ).data()
        evidence_rows = session.run(
            EVIDENCE_NEIGHBOR_LOOKUP,
            {**params, "limit": self.cfg.evidence_neighbor_limit},
        ).data()

        semantic_map = {row["uid"]: row.get("neighbors", []) or [] for row in semantic_rows}
        evidence_map = {row["uid"]: row.get("neighbors", []) or [] for row in evidence_rows}

        for item in items:
            item.semantic_neighbors = [self._neighbor_from_row(row) for row in semantic_map.get(item.uid, [])]
            item.evidence_neighbors = [self._neighbor_from_row(row) for row in evidence_map.get(item.uid, [])]
            item.neighbors = [
                self._neighbor_to_dict(neighbor)
                for neighbor in (item.semantic_neighbors + item.evidence_neighbors)
            ]
            diagnostics["semantic_neighbors_loaded"] += len(item.semantic_neighbors)
            diagnostics["evidence_neighbors_loaded"] += len(item.evidence_neighbors)
            if any(neighbor.is_cross_section_bridge for neighbor in item.semantic_neighbors):
                diagnostics["bridge_signal_detected"] = True

    def _merge_and_rerank(self, grouped: dict[str, list[RetrievedItem]], bias: RetrievalBias | None = None) -> list[RetrievedItem]:
        merged: dict[str, RetrievedItem] = {}
        matched_routes: dict[str, set[str]] = defaultdict(set)

        for route, items in grouped.items():
            for idx, item in enumerate(items):
                item.retrieval_signals = self._build_signals(item=item, route=route, rank_index=idx, bias=bias)
                item.score = item.retrieval_signals.total_score
                matched_routes[item.uid].add(route)

                if item.uid not in merged:
                    merged[item.uid] = item
                else:
                    merged[item.uid] = self._merge_items(merged[item.uid], item)

        for uid, item in merged.items():
            route_count = len(matched_routes[uid])
            item.retrieval_signals.matched_route_count = route_count
            item.retrieval_signals.duplicate_bonus = 0.02 * max(route_count - 1, 0)
            item.retrieval_signals.total_score += item.retrieval_signals.duplicate_bonus
            item.score = item.retrieval_signals.total_score
            item.raw["matched_routes"] = sorted(matched_routes[uid])

        items = sorted(merged.values(), key=lambda x: x.score, reverse=True)
        return self._bounded_with_comparison_coverage(items, self.cfg.max_context_items)

    def _build_signals(self, *, item: RetrievedItem, route: str, rank_index: int, bias: RetrievalBias | None = None) -> RetrievalSignals:
        bias = bias or RetrievalBias()
        signals = RetrievalSignals(base_score=float(item.score or 0.0))
        signals.route_bonus = {
            "content": 0.06,
            "syntax": 0.06,
            "template": 0.05,
            "troubleshooting": 0.05,
            "navigation": 0.02,
        }.get(route, 0.0)

        strategy = str(item.raw.get('retrieval_strategy', ''))
        if item.kind in ROUTE_KIND_PREFERENCES.get(route, set()):
            signals.kind_bonus = 0.05
        elif route == "content" and item.kind not in STRUCTURE_KINDS:
            signals.kind_bonus = 0.02

        signals.semantic_neighbor_count = len(item.semantic_neighbors)
        signals.evidence_neighbor_count = len(item.evidence_neighbors)
        signals.source_count = len(item.source_sections) + len(item.source_chunks)

        if strategy.startswith('lexical_exact'):
            signals.judge_bonus += 0.16
            signals.notes.append('lexical_exact')
        elif strategy.startswith('mention_backoff'):
            signals.reason_bonus += 0.02
            signals.notes.append('mention_backoff')

        if signals.semantic_neighbor_count:
            signals.semantic_neighbor_bonus = min(0.08, 0.015 * signals.semantic_neighbor_count)
        if signals.source_count or signals.evidence_neighbor_count:
            signals.evidence_grounding_bonus = 0.03
        if item.source_sections:
            signals.same_section_bonus = 0.03 if bias.prefer_local_section else 0.02
            if bias.prefer_local_section:
                signals.notes.append("prefer_local_section")
        if item.source_snippets:
            signals.evidence_grounding_bonus += 0.01
            signals.notes.append("has_source_snippet")

        if self.cfg.enable_bridge_rerank and route in BRIDGE_FRIENDLY_ROUTES:
            bridge_count = sum(1 for neighbor in item.semantic_neighbors if neighbor.is_cross_section_bridge)
            if bridge_count and bias.allow_cross_section:
                signals.cross_section_bridge_bonus = min(0.08, 0.025 * bridge_count)
                signals.notes.append("cross_section_bridge")
            elif bridge_count and not bias.allow_cross_section:
                signals.cross_section_bridge_bonus = -0.02
                signals.notes.append("bridge_penalized")

        if bias.prefer_troubleshooting_pattern and route == "troubleshooting":
            signals.route_bonus += 0.03
            signals.notes.append("troubleshooting_bias")
        if bias.prefer_template_examples and route == "template":
            signals.route_bonus += 0.02
            signals.notes.append("template_bias")

        if signals.evidence_neighbor_count > max(2, signals.semantic_neighbor_count * 2) and not signals.semantic_neighbor_count:
            signals.anchor_penalty = -0.03
            signals.notes.append("anchor_heavy")

        decay = 0.01 * rank_index
        if item.raw.get('literal_seed'):
            signals.judge_bonus += 0.08
            signals.notes.append('literal_seed')

        signals.total_score = (
            signals.base_score
            + signals.route_bonus
            + signals.kind_bonus
            + signals.judge_bonus
            + signals.reason_bonus
            + signals.path_bonus
            + signals.semantic_neighbor_bonus
            + signals.evidence_grounding_bonus
            + signals.same_section_bonus
            + signals.cross_section_bridge_bonus
            + signals.anchor_penalty
            - decay
        )
        return signals

    def _build_section_groups(self, items: list[RetrievedItem]) -> list[SectionGroup]:
        grouped: dict[str, list[RetrievedItem]] = defaultdict(list)
        meta: dict[str, tuple[str, str, str]] = {}

        for item in items:
            section_uid, section_name, section_kind = self._primary_section_info(item)
            if not section_uid and not section_name:
                continue
            key = section_uid or f"name::{section_name}"
            grouped[key].append(item)
            meta[key] = (section_uid or "", section_name or "", section_kind or "Section")

        section_groups: list[SectionGroup] = []
        for key, members in grouped.items():
            members = sorted(members, key=lambda x: x.score, reverse=True)
            section_uid, section_name, section_kind = meta[key]
            source_snippets = []
            seen_snippet_uids: set[str] = set()
            for member in members:
                for snippet in member.source_snippets:
                    if snippet.source_uid not in seen_snippet_uids:
                        seen_snippet_uids.add(snippet.source_uid)
                        source_snippets.append(snippet)
            section_groups.append(
                SectionGroup(
                    section_uid=section_uid,
                    section_name=section_name,
                    section_kind=section_kind,
                    total_score=round(sum(item.score for item in members), 4),
                    item_count=len(members),
                    routes=self._ordered_unique(item.route for item in members),
                    kinds=self._ordered_unique(item.kind for item in members),
                    retrieval_groups=self._ordered_unique(item.retrieval_group for item in members),
                    member_uids=[item.uid for item in members],
                    highlights=[self._item_to_snippet(item) for item in members[:3]],
                    source_snippets=source_snippets[: self.cfg.max_source_snippets_per_item],
                )
            )

        section_groups.sort(key=lambda group: (group.total_score, group.item_count), reverse=True)
        return section_groups[: self.cfg.section_group_limit]

    def _build_evidence_paths(
        self,
        session: Any,
        items: list[RetrievedItem],
        section_groups: list[SectionGroup],
        diagnostics: dict[str, Any],
        bias: RetrievalBias | None = None,
    ) -> list[EvidencePath]:
        if not items:
            return []

        if not self.cfg.enable_controlled_paths:
            return self._build_linear_evidence_paths(items)

        section_to_members: dict[str, list[RetrievedItem]] = defaultdict(list)
        for item in items:
            section_key = self._section_lookup_key(item)
            if section_key:
                section_to_members[section_key].append(item)

        candidate_specs: list[dict[str, Any]] = []
        second_hop_seed_uids: set[str] = set()

        for item in items[: self.cfg.max_context_items]:
            templates = self._templates_for_item(item)
            first_candidates = self._select_first_hop_candidates(item, templates)
            if not first_candidates:
                candidate_specs.append({
                    "item": item,
                    "template": None,
                    "first_hop": None,
                    "supporting_items": self._supporting_items_for_item(item, section_to_members),
                })
                continue

            for spec in first_candidates[: self.cfg.max_controlled_paths_per_item]:
                supporting_items = self._supporting_items_for_item(item, section_to_members)
                candidate_specs.append(
                    {
                        "item": item,
                        "template": spec["template"],
                        "first_hop": spec["neighbor"],
                        "first_score": spec["score"],
                        "supporting_items": supporting_items,
                    }
                )
                if self._should_expand_to_second_hop(
                    item=item,
                    first_hop=spec["neighbor"],
                    template=spec["template"],
                    selected_first_hop_count=len(first_candidates),
                    supporting_items=supporting_items,
                ):
                    second_hop_seed_uids.add(spec["neighbor"].uid)

        diagnostics["second_hop_seed_count"] = len(second_hop_seed_uids)
        second_hop_map = self._fetch_second_hop_map(session, second_hop_seed_uids, diagnostics)

        evidence_paths: list[EvidencePath] = []
        seen_path_keys: set[tuple[str, str, str, str]] = set()
        for spec in candidate_specs:
            path = self._materialize_controlled_path(spec, second_hop_map, diagnostics, session, bias or RetrievalBias())
            path_key = (
                path.head_uid,
                path.template_name,
                path.path_hops[0].uid if path.path_hops else "",
                path.path_hops[1].uid if len(path.path_hops) > 1 else "",
            )
            if path_key in seen_path_keys:
                continue
            seen_path_keys.add(path_key)
            evidence_paths.append(path)

        if not evidence_paths:
            return self._build_linear_evidence_paths(items)

        evidence_paths.sort(key=lambda path: path.score, reverse=True)
        return evidence_paths[: self.cfg.max_evidence_paths]

    def _build_linear_evidence_paths(self, items: list[RetrievedItem]) -> list[EvidencePath]:
        evidence_paths: list[EvidencePath] = []
        section_to_members: dict[str, list[RetrievedItem]] = defaultdict(list)
        for item in items:
            section_key = self._section_lookup_key(item)
            if section_key:
                section_to_members[section_key].append(item)

        for item in items[: self.cfg.max_context_items]:
            section_uid, section_name, _ = self._primary_section_info(item)
            chunk_uid, chunk_name = self._primary_chunk_info(item)
            supporting_items = self._supporting_items_for_item(item, section_to_members)
            shaped_semantic = self._select_route_semantic_neighbors(item)
            shaped_evidence = self._select_route_evidence_neighbors(item)
            summary = self._build_path_summary(item, [], supporting_items)
            evidence_paths.append(
                EvidencePath(
                    path_id=f"path::{item.uid}",
                    route=item.route,
                    head_uid=item.uid,
                    head_name=item.name,
                    head_kind=item.kind,
                    score=round(item.score, 4),
                    summary=summary,
                    section_uid=section_uid,
                    section_name=section_name,
                    chunk_uid=chunk_uid,
                    chunk_name=chunk_name,
                    semantic_hops=shaped_semantic,
                    evidence_neighbors=shaped_evidence,
                    source_refs=item.source_sections + item.source_chunks,
                    source_snippets=item.source_snippets[: self.cfg.max_source_snippets_per_item],
                    supporting_items=supporting_items,
                    tags=[item.route, item.kind, "linear_fallback"],
                    template_name="linear_fallback",
                    expansion_reason="fallback_without_controlled_path",
                    hop_count=len(shaped_semantic),
                    adaptive_actions=["fallback_linear_path"],
                )
            )
        evidence_paths.sort(key=lambda path: path.score, reverse=True)
        return evidence_paths[: self.cfg.max_evidence_paths]

    def _templates_for_item(self, item: RetrievedItem) -> list[dict[str, Any]]:
        templates = []
        for template in CONTROLLED_PATH_TEMPLATES.get(item.route, []):
            head_kinds = template.get("head_kinds") or set()
            if not head_kinds or item.kind in head_kinds:
                templates.append(template)
        if templates:
            return templates
        return [
            {
                "name": f"generic_{item.route}",
                "head_kinds": {item.kind},
                "first_hop_kinds": ROUTE_NEIGHBOR_KIND_BONUS.get(item.route, set()) or ANY_NON_STRUCTURE_KINDS,
                "first_rel_hints": ROUTE_RELATION_BONUS.get(item.route, set()),
                "second_hop_kinds": ROUTE_NEIGHBOR_KIND_BONUS.get(item.route, set()),
                "second_rel_hints": ROUTE_RELATION_BONUS.get(item.route, set()),
                "allow_bridge": item.route in BRIDGE_FRIENDLY_ROUTES,
            }
        ]

    def _select_first_hop_candidates(self, item: RetrievedItem, templates: list[dict[str, Any]]) -> list[dict[str, Any]]:
        candidates: list[dict[str, Any]] = []
        for neighbor in self._select_route_semantic_neighbors(item):
            best_template: dict[str, Any] | None = None
            best_score = 0.0
            for template in templates:
                score = self._template_hop_score(
                    route=item.route,
                    neighbor=neighbor,
                    allowed_kinds=template.get("first_hop_kinds", set()),
                    rel_hints=template.get("first_rel_hints", set()),
                    allow_bridge=template.get("allow_bridge", False),
                    require_bridge=template.get("require_bridge", False),
                )
                if score > best_score:
                    best_score = score
                    best_template = template
            if best_template and best_score > 0:
                candidates.append({"neighbor": neighbor, "template": best_template, "score": best_score})

        candidates.sort(key=lambda spec: (spec["score"], spec["neighbor"].name), reverse=True)
        deduped: list[dict[str, Any]] = []
        seen_uids: set[str] = set()
        for spec in candidates:
            uid = spec["neighbor"].uid
            if uid and uid not in seen_uids:
                seen_uids.add(uid)
                deduped.append(spec)
        return deduped

    def _should_expand_to_second_hop(
        self,
        *,
        item: RetrievedItem,
        first_hop: NeighborRef,
        template: dict[str, Any] | None,
        selected_first_hop_count: int,
        supporting_items: list[EvidenceSnippet],
    ) -> bool:
        if not self.cfg.enable_adaptive_expansion or not template:
            return False
        if not template.get("second_hop_kinds"):
            return False
        if item.route == "navigation":
            return False
        if selected_first_hop_count < self.cfg.adaptive_second_hop_min_first_hops:
            return True
        if first_hop.is_cross_section_bridge and item.route in BRIDGE_FRIENDLY_ROUTES:
            return True
        if item.kind in {"Problem", "SyntaxBlock", "SyntaxCommand", "SyntaxKeyword", "ExampleTemplate", "UseCase", "TemplateVariable"}:
            return True
        if not supporting_items:
            return True
        return False

    def _fetch_second_hop_map(
        self,
        session: Any,
        seed_uids: Iterable[str],
        diagnostics: dict[str, Any],
    ) -> dict[str, list[NeighborRef]]:
        seeds = [uid for uid in self._ordered_unique(seed_uids) if uid]
        if not seeds:
            return {}
        params = {
            "uids": seeds,
            "graph_namespace": self.cfg.graph_namespace,
            "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
            "limit": self.cfg.second_hop_neighbor_limit,
        }
        rows = session.run(SEMANTIC_NEIGHBOR_LOOKUP, params).data()
        diagnostics["second_hop_lookup_count"] = len(rows)
        second_hop_map: dict[str, list[NeighborRef]] = {}
        for row in rows:
            second_hop_map[row["uid"]] = [self._neighbor_from_row(rec) for rec in (row.get("neighbors", []) or [])]
        return second_hop_map

    def _materialize_controlled_path(
        self,
        spec: dict[str, Any],
        second_hop_map: dict[str, list[NeighborRef]],
        diagnostics: dict[str, Any],
        session: Any,
        bias: RetrievalBias,
    ) -> EvidencePath:
        item: RetrievedItem = spec["item"]
        template: dict[str, Any] | None = spec.get("template")
        first_hop: NeighborRef | None = spec.get("first_hop")
        supporting_items: list[EvidenceSnippet] = spec.get("supporting_items", [])

        section_uid, section_name, _ = self._primary_section_info(item)
        chunk_uid, chunk_name = self._primary_chunk_info(item)
        shaped_evidence = self._select_route_evidence_neighbors(item)
        adaptive_actions: list[str] = []
        path_hops: list[PathHop] = []
        semantic_chain: list[NeighborRef] = []
        score = float(item.score)

        if first_hop is not None:
            semantic_chain.append(first_hop)
            path_hops.append(
                PathHop(
                    step_index=1,
                    from_uid=item.uid,
                    from_name=item.name,
                    from_kind=item.kind,
                    rel=first_hop.rel,
                    uid=first_hop.uid,
                    name=first_hop.name,
                    kind=first_hop.kind,
                    section_scope=first_hop.section_scope,
                    is_cross_section_bridge=first_hop.is_cross_section_bridge,
                    role="first_hop",
                )
            )
            score += 0.03

            second_hop = self._select_second_hop(item, first_hop, template, second_hop_map.get(first_hop.uid, []), bias)
            if second_hop is not None:
                semantic_chain.append(second_hop)
                path_hops.append(
                    PathHop(
                        step_index=2,
                        from_uid=first_hop.uid,
                        from_name=first_hop.name,
                        from_kind=first_hop.kind,
                        rel=second_hop.rel,
                        uid=second_hop.uid,
                        name=second_hop.name,
                        kind=second_hop.kind,
                        section_scope=second_hop.section_scope,
                        is_cross_section_bridge=second_hop.is_cross_section_bridge,
                        role="second_hop",
                    )
                )
                score += 0.02
                adaptive_actions.append("expanded_to_second_hop")
                diagnostics["adaptive_expansion_count"] += 1
                current_parent = second_hop
                current_step = 2
                max_hops = max(1, min(self.cfg.max_controlled_hops, bias.max_hops))
                while bias.enable_deeper_expansion and current_step < max_hops:
                    follow_candidates = self._fetch_semantic_neighbors_for_uid(session, current_parent.uid, self.cfg.second_hop_neighbor_limit)
                    follow_hop = self._select_follow_on_hop(
                        item=item,
                        current_parent=current_parent,
                        template=template,
                        candidates=follow_candidates,
                        excluded_uids={item.uid, *[hop.uid for hop in path_hops]},
                        bias=bias,
                    )
                    if follow_hop is None:
                        break
                    current_step += 1
                    semantic_chain.append(follow_hop)
                    path_hops.append(
                        PathHop(
                            step_index=current_step,
                            from_uid=current_parent.uid,
                            from_name=current_parent.name,
                            from_kind=current_parent.kind,
                            rel=follow_hop.rel,
                            uid=follow_hop.uid,
                            name=follow_hop.name,
                            kind=follow_hop.kind,
                            section_scope=follow_hop.section_scope,
                            is_cross_section_bridge=follow_hop.is_cross_section_bridge,
                            role=f"hop_{current_step}",
                        )
                    )
                    current_parent = follow_hop
                    score += 0.015
                    if "expanded_deeper_path" not in adaptive_actions:
                        adaptive_actions.append("expanded_deeper_path")
                    diagnostics["adaptive_expansion_count"] += 1
            elif supporting_items:
                adaptive_actions.append("fallback_same_section_support")
                diagnostics["fallback_same_section_count"] += 1
            elif shaped_evidence:
                adaptive_actions.append("fallback_evidence_neighbors")
                diagnostics["fallback_evidence_count"] += 1
        else:
            if supporting_items:
                adaptive_actions.append("fallback_same_section_support")
                diagnostics["fallback_same_section_count"] += 1
            elif shaped_evidence:
                adaptive_actions.append("fallback_evidence_neighbors")
                diagnostics["fallback_evidence_count"] += 1
            else:
                adaptive_actions.append("head_only")

        template_name = (template or {}).get("name", "head_only")
        expansion_reason = ", ".join(adaptive_actions) if adaptive_actions else "stop_after_first_hop"
        tags = [item.route, item.kind, template_name]
        if any(hop.is_cross_section_bridge for hop in semantic_chain):
            tags.append("cross_section_bridge")
        if len(path_hops) >= 2:
            tags.append("two_hop")
        elif len(path_hops) == 1:
            tags.append("one_hop")
        else:
            tags.append("zero_hop")
        if supporting_items:
            tags.append("section_cluster")

        summary = self._build_path_summary(item, path_hops, supporting_items)
        path_suffix = ":".join(hop.uid for hop in path_hops) if path_hops else "head"
        return EvidencePath(
            path_id=f"path::{item.uid}::{template_name}::{path_suffix}",
            route=item.route,
            head_uid=item.uid,
            head_name=item.name,
            head_kind=item.kind,
            score=round(score, 4),
            summary=summary,
            section_uid=section_uid,
            section_name=section_name,
            chunk_uid=chunk_uid,
            chunk_name=chunk_name,
            semantic_hops=semantic_chain,
            evidence_neighbors=shaped_evidence,
            source_refs=item.source_sections + item.source_chunks,
            source_snippets=item.source_snippets[: self.cfg.max_source_snippets_per_item],
            supporting_items=supporting_items,
            tags=tags,
            path_hops=path_hops,
            template_name=template_name,
            expansion_reason=expansion_reason,
            hop_count=len(path_hops),
            adaptive_actions=adaptive_actions,
        )

    def _select_second_hop(
        self,
        item: RetrievedItem,
        first_hop: NeighborRef,
        template: dict[str, Any] | None,
        second_hop_candidates: list[NeighborRef],
        bias: RetrievalBias | None = None,
    ) -> NeighborRef | None:
        if not template or not second_hop_candidates:
            return None
        allowed_kinds = template.get("second_hop_kinds", set())
        rel_hints = template.get("second_rel_hints", set())
        allow_bridge = template.get("allow_bridge", False) and ((bias.allow_cross_section) if bias else True)

        best_neighbor: NeighborRef | None = None
        best_score = 0.0
        for neighbor in second_hop_candidates:
            if neighbor.uid in {item.uid, first_hop.uid}:
                continue
            score = self._template_hop_score(
                route=item.route,
                neighbor=neighbor,
                allowed_kinds=allowed_kinds,
                rel_hints=rel_hints,
                allow_bridge=allow_bridge,
                require_bridge=False,
            )
            if score > best_score:
                best_score = score
                best_neighbor = neighbor
        return best_neighbor if best_score > 0 else None

    def _select_follow_on_hop(
        self,
        *,
        item: RetrievedItem,
        current_parent: NeighborRef,
        template: dict[str, Any] | None,
        candidates: list[NeighborRef],
        excluded_uids: set[str],
        bias: RetrievalBias,
    ) -> NeighborRef | None:
        if not template or not candidates:
            return None
        allowed_kinds = template.get("second_hop_kinds", set())
        rel_hints = template.get("second_rel_hints", set())
        allow_bridge = template.get("allow_bridge", False) and bias.allow_cross_section
        best_neighbor: NeighborRef | None = None
        best_score = 0.0
        for neighbor in candidates:
            if neighbor.uid in excluded_uids:
                continue
            score = self._template_hop_score(
                route=item.route,
                neighbor=neighbor,
                allowed_kinds=allowed_kinds,
                rel_hints=rel_hints,
                allow_bridge=allow_bridge,
                require_bridge=False,
            )
            if score > best_score:
                best_score = score
                best_neighbor = neighbor
        return best_neighbor if best_score > 0 else None

    def _template_hop_score(
        self,
        *,
        route: str,
        neighbor: NeighborRef,
        allowed_kinds: set[str],
        rel_hints: set[str],
        allow_bridge: bool,
        require_bridge: bool,
    ) -> float:
        if require_bridge and not neighbor.is_cross_section_bridge:
            return 0.0
        if neighbor.kind in STRUCTURE_KINDS:
            return 0.0

        score = 0.0
        if not allowed_kinds or neighbor.kind in allowed_kinds:
            score += 5.0
        elif allowed_kinds:
            score += 0.5

        if neighbor.rel in rel_hints:
            score += 3.0
        score += self._neighbor_route_numeric_score(route, neighbor)

        if neighbor.is_cross_section_bridge and allow_bridge:
            score += 2.0
        elif neighbor.is_cross_section_bridge and not allow_bridge:
            score -= 0.5

        if neighbor.section_scope:
            score += 0.5
        return score

    def _select_route_semantic_neighbors(self, item: RetrievedItem) -> list[NeighborRef]:
        if item.route == "navigation":
            return item.semantic_neighbors[: min(4, self.cfg.semantic_neighbor_limit)]

        limit = min(self.cfg.semantic_neighbor_limit, max(4, ROUTE_CONTEXT_LIMITS.get(item.route, 4) + 2))
        scored = sorted(
            item.semantic_neighbors,
            key=lambda neighbor: self._neighbor_route_score(item.route, neighbor),
            reverse=True,
        )
        return scored[:limit]

    def _select_route_evidence_neighbors(self, item: RetrievedItem) -> list[NeighborRef]:
        if item.route == "navigation":
            return item.evidence_neighbors[: min(3, self.cfg.evidence_neighbor_limit)]

        evidence = sorted(
            item.evidence_neighbors,
            key=lambda neighbor: self._evidence_neighbor_score(item.route, neighbor),
            reverse=True,
        )
        max_items = 2 if item.route in {"content", "template"} else 3
        return evidence[: max_items]

    def _neighbor_route_numeric_score(self, route: str, neighbor: NeighborRef) -> float:
        score = 0.0
        if neighbor.kind in ROUTE_NEIGHBOR_KIND_BONUS.get(route, set()):
            score += 1.6
        if neighbor.retrieval_group in ROUTE_GROUP_PREFERENCES.get(route, set()):
            score += 1.0
        if neighbor.rel in ROUTE_RELATION_BONUS.get(route, set()):
            score += 0.8
        if route in BRIDGE_FRIENDLY_ROUTES and neighbor.is_cross_section_bridge:
            score += 1.0
        if neighbor.via in {"global_relation_judge", "local_relation_judge"}:
            score += 0.8
        if neighbor.reason:
            score += 0.4
        if neighbor.similarity:
            score += min(0.4, max(0.0, float(neighbor.similarity)) * 0.4)
        if neighbor.section_scope == 'intra_section':
            score += 0.4
        elif neighbor.section_scope == 'cross_section_bridge':
            score += 0.5
        if neighbor.kind in STRUCTURE_KINDS:
            score -= 0.5
        if neighbor.is_noncanonical_kind:
            score -= 0.05
        return score

    def _neighbor_route_score(self, route: str, neighbor: NeighborRef) -> tuple[int, int, int, str]:
        score = int(self._neighbor_route_numeric_score(route, neighbor) * 2)
        return (score, int(neighbor.is_cross_section_bridge), int(bool(neighbor.section_scope)), neighbor.name)

    def _evidence_neighbor_score(self, route: str, neighbor: NeighborRef) -> tuple[int, int, int, str]:
        score = 0
        if neighbor.kind in STRUCTURE_KINDS:
            score += 3
        if neighbor.rel in {"DOCUMENTED_IN", "SUPPORTED_BY_TEXT", "HAS_ENTITY", "SUPPORTS_ENTITY"}:
            score += 2
        if neighbor.source_chunk_uid or neighbor.source_section_uid:
            score += 1
        if neighbor.via in {"global_relation_judge", "local_relation_judge"}:
            score += 1
        return (score, int(neighbor.is_cross_section_bridge), int(bool(neighbor.reason)), neighbor.name)

    def _build_path_summary(
        self,
        item: RetrievedItem,
        path_hops: list[PathHop],
        supporting_items: list[EvidenceSnippet],
    ) -> str:
        parts: list[str] = []
        base_text = item.description or item.evidence or item.name
        if base_text:
            parts.append(base_text.strip().replace("\n", " "))

        if path_hops:
            hop_text = " ; ".join(
                f"{hop.from_name} -[{hop.rel}]-> {hop.name} ({hop.kind})"
                + (" [bridge]" if hop.is_cross_section_bridge else "")
                for hop in path_hops[:3]
            )
            parts.append(f"path: {hop_text}")

        if supporting_items:
            support_text = "; ".join(f"{snippet.name} ({snippet.kind})" for snippet in supporting_items[:2])
            parts.append(f"same section also has: {support_text}")
        if item.source_snippets:
            parts.append(f"source excerpt: {self._truncate_text(item.source_snippets[0].snippet_text, 160)}")

        summary = " | ".join(part for part in parts if part)
        return summary[:700]

    def _merge_items(self, existing: RetrievedItem, incoming: RetrievedItem) -> RetrievedItem:
        if incoming.score > existing.score:
            winner, other = incoming, existing
        else:
            winner, other = existing, incoming

        winner.source_sections = self._dedupe_sources(winner.source_sections + other.source_sections)
        winner.source_chunks = self._dedupe_sources(winner.source_chunks + other.source_chunks)
        winner.sources = [
            self._source_ref_to_dict(source_ref)
            for source_ref in (winner.source_sections + winner.source_chunks)
        ]
        winner.semantic_neighbors = self._dedupe_neighbors(winner.semantic_neighbors + other.semantic_neighbors)
        winner.evidence_neighbors = self._dedupe_neighbors(winner.evidence_neighbors + other.evidence_neighbors)
        winner.source_snippets = self._dedupe_source_snippets(winner.source_snippets + other.source_snippets)[: self.cfg.max_source_snippets_per_item]
        winner.neighbors = [
            self._neighbor_to_dict(neighbor)
            for neighbor in (winner.semantic_neighbors + winner.evidence_neighbors)
        ]
        if not winner.source_section:
            winner.source_section = other.source_section
        if not winner.source_section_uid:
            winner.source_section_uid = other.source_section_uid
        if not winner.source_chunk_uid:
            winner.source_chunk_uid = other.source_chunk_uid
        if not winner.description:
            winner.description = other.description
        if not winner.evidence:
            winner.evidence = other.evidence
        if winner.retrieval_group == "other" and other.retrieval_group != "other":
            winner.retrieval_group = other.retrieval_group
        winner.is_noncanonical_kind = winner.is_noncanonical_kind and other.is_noncanonical_kind
        if not winner.path_text:
            winner.path_text = other.path_text
        if not winner.title_text:
            winner.title_text = other.title_text
        comparison_terms = self._ordered_unique([
            *(winner.raw.get("comparison_terms") or []),
            *(other.raw.get("comparison_terms") or []),
        ])
        if comparison_terms:
            winner.raw["comparison_terms"] = comparison_terms
            comparison_orders = [
                value
                for value in (
                    winner.raw.get("comparison_order"),
                    other.raw.get("comparison_order"),
                )
                if isinstance(value, int)
            ]
            if comparison_orders:
                winner.raw["comparison_order"] = min(comparison_orders)
        query_variant_orders = sorted({
            value
            for value in [
                *(winner.raw.get("query_variant_orders") or []),
                *(other.raw.get("query_variant_orders") or []),
            ]
            if isinstance(value, int)
        })
        if query_variant_orders:
            winner.raw["query_variant_orders"] = query_variant_orders
        exact_literal_identities = self._ordered_unique([
            *(winner.raw.get("exact_literal_identities") or []),
            *(other.raw.get("exact_literal_identities") or []),
        ])
        if exact_literal_identities:
            winner.raw["exact_literal_identities"] = exact_literal_identities
            winner.raw["literal_seed"] = True
            literal_seed_terms = self._ordered_unique([
                *(winner.raw.get("literal_seed_terms") or []),
                *(other.raw.get("literal_seed_terms") or []),
            ])
            if literal_seed_terms:
                winner.raw["literal_seed_terms"] = literal_seed_terms[:8]
        return winner

    def _primary_section_info(self, item: RetrievedItem) -> tuple[str, str, str]:
        if item.source_sections:
            ref = item.source_sections[0]
            return ref.source_uid, ref.source_name, ref.source_kind
        if item.source_section_uid or item.source_section:
            return item.source_section_uid, item.source_section, "Section"
        return "", "", ""

    def _primary_chunk_info(self, item: RetrievedItem) -> tuple[str, str]:
        if item.source_chunks:
            ref = item.source_chunks[0]
            return ref.source_uid, ref.source_name
        return item.source_chunk_uid, ""

    def _section_lookup_key(self, item: RetrievedItem) -> str:
        section_uid, section_name, _ = self._primary_section_info(item)
        if section_uid:
            return f"uid::{section_uid}"
        if section_name:
            return f"name::{section_name}"
        return ""

    def _supporting_items_for_item(
        self,
        item: RetrievedItem,
        section_to_members: dict[str, list[RetrievedItem]],
    ) -> list[EvidenceSnippet]:
        section_key = self._section_lookup_key(item)
        return [
            self._item_to_snippet(sibling, note="same_section")
            for sibling in section_to_members.get(section_key, [])
            if sibling.uid != item.uid
        ][:2]

    def _ordered_unique(self, values: Iterable[str]) -> list[str]:
        seen: set[str] = set()
        ordered: list[str] = []
        for value in values:
            if value and value not in seen:
                seen.add(value)
                ordered.append(value)
        return ordered

    def _item_to_snippet(self, item: RetrievedItem, note: str = "") -> EvidenceSnippet:
        excerpt = ""
        if item.source_snippets:
            excerpt = item.source_snippets[0].snippet_text
        elif item.evidence:
            excerpt = self._truncate_text(item.evidence, 160)
        elif item.description:
            excerpt = self._truncate_text(item.description, 160)
        elif item.path_text:
            excerpt = self._truncate_text(item.path_text, 160)
        return EvidenceSnippet(
            uid=item.uid,
            name=item.name,
            kind=item.kind,
            route=item.route,
            score=round(item.score, 4),
            note=note,
            excerpt=excerpt,
        )

    def _dedupe_sources(self, refs: Iterable[SourceRef]) -> list[SourceRef]:
        deduped: dict[tuple[str, str], SourceRef] = {}
        for ref in refs:
            key = (ref.source_uid, ref.source_role)
            if key not in deduped:
                deduped[key] = ref
        return list(deduped.values())

    def _dedupe_source_snippets(self, refs: Iterable[SourceSnippet]) -> list[SourceSnippet]:
        deduped: dict[tuple[str, str], SourceSnippet] = {}
        for ref in refs:
            key = (ref.source_uid, ref.source_role)
            if key not in deduped:
                deduped[key] = ref
        return list(deduped.values())

    def _dedupe_neighbors(self, refs: Iterable[NeighborRef]) -> list[NeighborRef]:
        deduped: dict[tuple[str, str], NeighborRef] = {}
        for ref in refs:
            key = (ref.uid, ref.rel)
            if key not in deduped:
                deduped[key] = ref
        return list(deduped.values())

    def _source_ref_to_dict(self, ref: SourceRef) -> dict[str, Any]:
        return {
            "source_uid": ref.source_uid,
            "source_name": ref.source_name,
            "source_kind": ref.source_kind,
            "source_role": ref.source_role,
        }

    def _neighbor_from_row(self, row: dict[str, Any]) -> NeighborRef:
        return NeighborRef(
            rel=row.get("rel", "") or "",
            uid=row.get("uid", "") or "",
            name=row.get("name", "") or "",
            kind=row.get("kind", "") or "",
            retrieval_group=row.get("retrieval_group", "other") or "other",
            is_noncanonical_kind=bool(row.get("is_noncanonical_kind", False)),
            direction=row.get("direction", "undirected") or "undirected",
            section_scope=row.get("section_scope", "") or "",
            is_cross_section_bridge=bool(row.get("is_cross_section_bridge", False)),
            via=row.get("via", "") or "",
            reason=row.get("reason", "") or "",
            similarity=float(row.get("similarity", 0.0) or 0.0),
            source_section_uid=row.get("source_section_uid", "") or "",
            source_chunk_uid=row.get("source_chunk_uid", "") or "",
        )

    def _neighbor_to_dict(self, ref: NeighborRef) -> dict[str, Any]:
        return {
            "rel": ref.rel,
            "uid": ref.uid,
            "name": ref.name,
            "kind": ref.kind,
            "retrieval_group": ref.retrieval_group,
            "is_noncanonical_kind": ref.is_noncanonical_kind,
            "direction": ref.direction,
            "section_scope": ref.section_scope,
            "is_cross_section_bridge": ref.is_cross_section_bridge,
            "via": ref.via,
            "reason": ref.reason,
            "similarity": ref.similarity,
            "source_section_uid": ref.source_section_uid,
            "source_chunk_uid": ref.source_chunk_uid,
        }
