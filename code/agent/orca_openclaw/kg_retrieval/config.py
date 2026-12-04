from __future__ import annotations

import os
import json
from dataclasses import dataclass, field
from pathlib import Path


_PACKAGE_PROMPT_DIR = Path(__file__).resolve().parent / "prompts"


def _as_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def _default_prompt_dir() -> str:
    return str(_PACKAGE_PROMPT_DIR)


def _resolve_prompt_dir(explicit_prompt_dir: str | None = None) -> str:
    if explicit_prompt_dir:
        candidate = Path(explicit_prompt_dir).expanduser().resolve()
        if candidate.is_dir():
            return str(candidate)

        legacy_candidate = candidate.parent / "retrieval_prompts"
        if legacy_candidate.is_dir():
            return str(legacy_candidate)

    return _default_prompt_dir()


@dataclass
class RetrievalConfig:
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "password"
    neo4j_database: str = "chemcompute"

    use_llm: bool = False
    llm_provider: str = "openai"
    llm_model: str = "gpt-5.4-mini"
    openai_api_key: str = ""
    llm_base_url: str = ""
    llm_timeout_seconds: int = 300

    top_k_per_route: int = 6
    max_neighbors: int = 12
    semantic_neighbor_limit: int = 8
    evidence_neighbor_limit: int = 6
    max_context_items: int = 16
    max_evidence_paths: int = 10
    section_group_limit: int = 6
    keyword_limit: int = 8

    enable_planner: bool = True
    enable_answer_synthesis: bool = True
    enable_multi_route: bool = True
    enable_uid_source_lookup: bool = True
    fallback_to_text_source_match: bool = True
    enable_bridge_rerank: bool = True
    enable_section_grouping: bool = True
    enable_evidence_paths: bool = True
    enable_controlled_paths: bool = True
    enable_adaptive_expansion: bool = True
    enable_zero_hit_fallback: bool = True
    enable_query_normalization: bool = True
    enable_route_widening: bool = True
    enable_index_widening: bool = True
    enable_mention_backoff: bool = True
    max_controlled_paths_per_item: int = 2
    second_hop_neighbor_limit: int = 5
    adaptive_second_hop_min_first_hops: int = 2
    min_route_hits_before_fallback: int = 2
    max_query_variants_per_route: int = 6
    mention_backoff_source_limit: int = 4
    mention_backoff_item_limit_per_source: int = 6
    enable_hybrid_recall: bool = True
    enable_section_hybrid_recall: bool = True
    enable_path_template_recall: bool = True
    enable_source_snippets: bool = True
    section_recall_top_k: int = 4
    section_recall_item_limit: int = 5
    max_source_snippets_per_item: int = 3
    snippet_char_limit: int = 320
    max_controlled_hops: int = 4
    promoted_path_item_limit: int = 8
    enable_lexical_alias_resolution: bool = True
    enable_exact_canonical_lookup: bool = True
    lexical_exact_limit: int = 8
    lexical_family_limit: int = 12
    lexical_exact_score_scale: float = 1.18
    debug: bool = False

    prompt_dir: str = field(default_factory=_default_prompt_dir)
    fulltext_index_entity: str = "kg_entity_ft"
    fulltext_index_structure: str = "kg_structure_ft"
    fulltext_index_syntax: str = "kg_syntax_ft"
    fulltext_index_template: str = "kg_template_ft"
    fulltext_index_other: str = "kg_other_ft"

    graph_namespace: str = "orca_manual"
    enable_namespace_filter: bool = True
    rebuild_fulltext_indexes: bool = False

    forced_routes: tuple[str, ...] = field(default_factory=tuple)

    @classmethod
    def from_env(cls) -> "RetrievalConfig":
        max_neighbors = int(os.getenv("RETRIEVAL_MAX_NEIGHBORS", "12") or "12")
        return cls(
            neo4j_uri=os.getenv("NEO4J_URI", "bolt://localhost:7687"),
            neo4j_user=os.getenv("NEO4J_USER", "neo4j"),
            neo4j_password=os.getenv("NEO4J_PASSWORD", "password"),
            neo4j_database=os.getenv("NEO4J_DATABASE", "chemcompute"),
            use_llm=_as_bool(os.getenv("USE_LLM"), False),
            llm_provider=os.getenv("LLM_PROVIDER", "openai"),
            llm_model=os.getenv("LLM_MODEL", "gpt-5.4-mini"),
            openai_api_key=os.getenv("OPENAI_API_KEY", ""),
            llm_base_url=os.getenv("OPENAI_BASE_URL", ""),
            llm_timeout_seconds=int(os.getenv("LLM_TIMEOUT_SECONDS", "300") or "300"),
            top_k_per_route=int(os.getenv("RETRIEVAL_TOP_K_PER_ROUTE", "6") or "6"),
            max_neighbors=max_neighbors,
            semantic_neighbor_limit=int(os.getenv("RETRIEVAL_SEMANTIC_NEIGHBOR_LIMIT", str(max(1, min(max_neighbors, 8)))) or str(max(1, min(max_neighbors, 8)))),
            evidence_neighbor_limit=int(os.getenv("RETRIEVAL_EVIDENCE_NEIGHBOR_LIMIT", str(max(1, min(max_neighbors, 6)))) or str(max(1, min(max_neighbors, 6)))),
            max_context_items=int(os.getenv("RETRIEVAL_MAX_CONTEXT_ITEMS", "16") or "16"),
            max_evidence_paths=int(os.getenv("RETRIEVAL_MAX_EVIDENCE_PATHS", "10") or "10"),
            section_group_limit=int(os.getenv("RETRIEVAL_SECTION_GROUP_LIMIT", "6") or "6"),
            keyword_limit=int(os.getenv("RETRIEVAL_KEYWORD_LIMIT", "8") or "8"),
            enable_planner=_as_bool(os.getenv("ENABLE_RETRIEVAL_PLANNER"), True),
            enable_answer_synthesis=_as_bool(os.getenv("ENABLE_RETRIEVAL_ANSWER_SYNTHESIS"), True),
            enable_multi_route=_as_bool(os.getenv("ENABLE_RETRIEVAL_MULTI_ROUTE"), True),
            enable_uid_source_lookup=_as_bool(os.getenv("ENABLE_RETRIEVAL_UID_SOURCE_LOOKUP"), True),
            fallback_to_text_source_match=_as_bool(os.getenv("ENABLE_RETRIEVAL_TEXT_SOURCE_FALLBACK"), True),
            enable_bridge_rerank=_as_bool(os.getenv("ENABLE_RETRIEVAL_BRIDGE_RERANK"), True),
            enable_section_grouping=_as_bool(os.getenv("ENABLE_RETRIEVAL_SECTION_GROUPING"), True),
            enable_evidence_paths=_as_bool(os.getenv("ENABLE_RETRIEVAL_EVIDENCE_PATHS"), True),
            enable_controlled_paths=_as_bool(os.getenv("ENABLE_RETRIEVAL_CONTROLLED_PATHS"), True),
            enable_adaptive_expansion=_as_bool(os.getenv("ENABLE_RETRIEVAL_ADAPTIVE_EXPANSION"), True),
            enable_zero_hit_fallback=_as_bool(os.getenv("ENABLE_RETRIEVAL_ZERO_HIT_FALLBACK"), True),
            enable_query_normalization=_as_bool(os.getenv("ENABLE_RETRIEVAL_QUERY_NORMALIZATION"), True),
            enable_route_widening=_as_bool(os.getenv("ENABLE_RETRIEVAL_ROUTE_WIDENING"), True),
            enable_index_widening=_as_bool(os.getenv("ENABLE_RETRIEVAL_INDEX_WIDENING"), True),
            enable_mention_backoff=_as_bool(os.getenv("ENABLE_RETRIEVAL_MENTION_BACKOFF"), True),
            max_controlled_paths_per_item=int(os.getenv("RETRIEVAL_MAX_CONTROLLED_PATHS_PER_ITEM", "2") or "2"),
            second_hop_neighbor_limit=int(os.getenv("RETRIEVAL_SECOND_HOP_NEIGHBOR_LIMIT", "5") or "5"),
            adaptive_second_hop_min_first_hops=int(os.getenv("RETRIEVAL_ADAPTIVE_SECOND_HOP_MIN_FIRST_HOPS", "2") or "2"),
            min_route_hits_before_fallback=int(os.getenv("RETRIEVAL_MIN_ROUTE_HITS_BEFORE_FALLBACK", "2") or "2"),
            max_query_variants_per_route=int(os.getenv("RETRIEVAL_MAX_QUERY_VARIANTS_PER_ROUTE", "6") or "6"),
            mention_backoff_source_limit=int(os.getenv("RETRIEVAL_MENTION_BACKOFF_SOURCE_LIMIT", "4") or "4"),
            mention_backoff_item_limit_per_source=int(os.getenv("RETRIEVAL_MENTION_BACKOFF_ITEM_LIMIT_PER_SOURCE", "6") or "6"),
            enable_hybrid_recall=_as_bool(os.getenv("ENABLE_RETRIEVAL_HYBRID_RECALL"), True),
            enable_section_hybrid_recall=_as_bool(os.getenv("ENABLE_RETRIEVAL_SECTION_HYBRID_RECALL"), True),
            enable_path_template_recall=_as_bool(os.getenv("ENABLE_RETRIEVAL_PATH_TEMPLATE_RECALL"), True),
            enable_source_snippets=_as_bool(os.getenv("ENABLE_RETRIEVAL_SOURCE_SNIPPETS"), True),
            section_recall_top_k=int(os.getenv("RETRIEVAL_SECTION_RECALL_TOP_K", "4") or "4"),
            section_recall_item_limit=int(os.getenv("RETRIEVAL_SECTION_RECALL_ITEM_LIMIT", "5") or "5"),
            max_source_snippets_per_item=int(os.getenv("RETRIEVAL_MAX_SOURCE_SNIPPETS_PER_ITEM", "3") or "3"),
            snippet_char_limit=int(os.getenv("RETRIEVAL_SNIPPET_CHAR_LIMIT", "320") or "320"),
            max_controlled_hops=int(os.getenv("RETRIEVAL_MAX_CONTROLLED_HOPS", "4") or "4"),
            promoted_path_item_limit=int(os.getenv("RETRIEVAL_PROMOTED_PATH_ITEM_LIMIT", "8") or "8"),
            enable_lexical_alias_resolution=_as_bool(os.getenv("ENABLE_RETRIEVAL_LEXICAL_ALIAS_RESOLUTION"), True),
            enable_exact_canonical_lookup=_as_bool(os.getenv("ENABLE_RETRIEVAL_EXACT_CANONICAL_LOOKUP"), True),
            lexical_exact_limit=int(os.getenv("RETRIEVAL_LEXICAL_EXACT_LIMIT", "8") or "8"),
            lexical_family_limit=int(os.getenv("RETRIEVAL_LEXICAL_FAMILY_LIMIT", "12") or "12"),
            lexical_exact_score_scale=float(os.getenv("RETRIEVAL_LEXICAL_EXACT_SCORE_SCALE", "1.18") or "1.18"),
            debug=_as_bool(os.getenv("RETRIEVAL_DEBUG"), False),
            prompt_dir=_resolve_prompt_dir(os.getenv("RETRIEVAL_PROMPT_DIR")),
            graph_namespace=os.getenv("GRAPH_NAMESPACE", os.getenv("RETRIEVAL_GRAPH_NAMESPACE", "orca_manual")),
            enable_namespace_filter=_as_bool(os.getenv("ENABLE_RETRIEVAL_NAMESPACE_FILTER"), True),
            rebuild_fulltext_indexes=_as_bool(os.getenv("RETRIEVAL_REBUILD_FULLTEXT_INDEXES"), False),
            fulltext_index_other=os.getenv("RETRIEVAL_FULLTEXT_INDEX_OTHER", "kg_other_ft"),
        )

    @classmethod
    def from_demo_config(cls, demo_cfg: object) -> "RetrievalConfig":
        max_neighbors = int(getattr(demo_cfg, "max_neighbors", 12) or 12)
        return cls(
            neo4j_uri=getattr(demo_cfg, "neo4j_uri", "bolt://localhost:7687"),
            neo4j_user=getattr(demo_cfg, "neo4j_user", "neo4j"),
            neo4j_password=getattr(demo_cfg, "neo4j_password", "neo4j"),
            neo4j_database=getattr(demo_cfg, "neo4j_database", "chemcompute"),
            use_llm=getattr(demo_cfg, "use_llm", False),
            llm_provider=getattr(demo_cfg, "llm_provider", "openai"),
            llm_model=getattr(demo_cfg, "llm_model", "gpt-5.4-mini"),
            openai_api_key=getattr(demo_cfg, "openai_api_key", ""),
            llm_base_url=getattr(demo_cfg, "llm_base_url", ""),
            llm_timeout_seconds=int(getattr(demo_cfg, "llm_timeout_seconds", 300) or 300),
            top_k_per_route=int(getattr(demo_cfg, "top_k_per_route", 6) or 6),
            max_neighbors=max_neighbors,
            semantic_neighbor_limit=int(getattr(demo_cfg, "semantic_neighbor_limit", max(1, min(max_neighbors, 8))) or max(1, min(max_neighbors, 8))),
            evidence_neighbor_limit=int(getattr(demo_cfg, "evidence_neighbor_limit", max(1, min(max_neighbors, 6))) or max(1, min(max_neighbors, 6))),
            max_context_items=int(getattr(demo_cfg, "max_context_items", 16) or 16),
            max_evidence_paths=int(getattr(demo_cfg, "max_evidence_paths", 10) or 10),
            section_group_limit=int(getattr(demo_cfg, "section_group_limit", 6) or 6),
            keyword_limit=int(getattr(demo_cfg, "keyword_limit", 8) or 8),
            enable_planner=getattr(demo_cfg, "enable_planner", True),
            enable_answer_synthesis=getattr(demo_cfg, "enable_answer_synthesis", True),
            enable_multi_route=getattr(demo_cfg, "enable_multi_route", True),
            enable_uid_source_lookup=getattr(demo_cfg, "enable_uid_source_lookup", True),
            fallback_to_text_source_match=getattr(demo_cfg, "fallback_to_text_source_match", True),
            enable_bridge_rerank=getattr(demo_cfg, "enable_bridge_rerank", True),
            enable_section_grouping=getattr(demo_cfg, "enable_section_grouping", True),
            enable_evidence_paths=getattr(demo_cfg, "enable_evidence_paths", True),
            enable_controlled_paths=getattr(demo_cfg, "enable_controlled_paths", True),
            enable_adaptive_expansion=getattr(demo_cfg, "enable_adaptive_expansion", True),
            enable_zero_hit_fallback=getattr(demo_cfg, "enable_zero_hit_fallback", True),
            enable_query_normalization=getattr(demo_cfg, "enable_query_normalization", True),
            enable_route_widening=getattr(demo_cfg, "enable_route_widening", True),
            enable_index_widening=getattr(demo_cfg, "enable_index_widening", True),
            enable_mention_backoff=getattr(demo_cfg, "enable_mention_backoff", True),
            max_controlled_paths_per_item=int(getattr(demo_cfg, "max_controlled_paths_per_item", 2) or 2),
            second_hop_neighbor_limit=int(getattr(demo_cfg, "second_hop_neighbor_limit", 5) or 5),
            adaptive_second_hop_min_first_hops=int(getattr(demo_cfg, "adaptive_second_hop_min_first_hops", 2) or 2),
            min_route_hits_before_fallback=int(getattr(demo_cfg, "min_route_hits_before_fallback", 2) or 2),
            max_query_variants_per_route=int(getattr(demo_cfg, "max_query_variants_per_route", 6) or 6),
            mention_backoff_source_limit=int(getattr(demo_cfg, "mention_backoff_source_limit", 4) or 4),
            mention_backoff_item_limit_per_source=int(getattr(demo_cfg, "mention_backoff_item_limit_per_source", 6) or 6),
            enable_hybrid_recall=getattr(demo_cfg, "enable_hybrid_recall", True),
            enable_section_hybrid_recall=getattr(demo_cfg, "enable_section_hybrid_recall", True),
            enable_path_template_recall=getattr(demo_cfg, "enable_path_template_recall", True),
            enable_source_snippets=getattr(demo_cfg, "enable_source_snippets", True),
            section_recall_top_k=int(getattr(demo_cfg, "section_recall_top_k", 4) or 4),
            section_recall_item_limit=int(getattr(demo_cfg, "section_recall_item_limit", 5) or 5),
            max_source_snippets_per_item=int(getattr(demo_cfg, "max_source_snippets_per_item", 3) or 3),
            snippet_char_limit=int(getattr(demo_cfg, "snippet_char_limit", 320) or 320),
            max_controlled_hops=int(getattr(demo_cfg, "max_controlled_hops", 4) or 4),
            promoted_path_item_limit=int(getattr(demo_cfg, "promoted_path_item_limit", 8) or 8),
            debug=getattr(demo_cfg, "debug", False),
            prompt_dir=_resolve_prompt_dir(getattr(demo_cfg, "prompt_dir", "")),
            graph_namespace=getattr(demo_cfg, "graph_namespace", "orca_manual"),
            enable_namespace_filter=getattr(demo_cfg, "enable_namespace_filter", True),
            rebuild_fulltext_indexes=getattr(demo_cfg, "rebuild_fulltext_indexes", False),
            fulltext_index_other=getattr(demo_cfg, "fulltext_index_other", "kg_other_ft"),
            forced_routes=tuple(getattr(demo_cfg, "forced_routes", ()) or ()),
        )



def _cfg_get(data: dict, path: str, default=None):
    cur = data
    for part in path.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return default
        cur = cur[part]
    return cur


def _cfg_bool(value, default: bool = False) -> bool:
    if value is None:
        return default
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return bool(value)
    return str(value).strip().lower() in {"1", "true", "yes", "y", "on"}


def _cfg_tuple(value) -> tuple[str, ...]:
    if not value:
        return ()
    if isinstance(value, str):
        return tuple(x.strip() for x in value.split(",") if x.strip())
    if isinstance(value, (list, tuple)):
        return tuple(str(x).strip() for x in value if str(x).strip())
    return ()


@classmethod
def _from_json(cls, path: str | Path) -> "RetrievalConfig":
    cfg_path = Path(path).expanduser().resolve()
    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    api_key = _cfg_get(data, "llm.api_key", "") or os.getenv(str(_cfg_get(data, "llm.api_key_env", "")), "")
    return cls(
        neo4j_uri=_cfg_get(data, "neo4j.uri", "bolt://localhost:7687"),
        neo4j_user=_cfg_get(data, "neo4j.user", "neo4j"),
        neo4j_password=os.getenv("NEO4J_PASSWORD") or _cfg_get(data, "neo4j.password", ""),
        neo4j_database=_cfg_get(data, "neo4j.database", "chemcompute"),
        use_llm=_cfg_bool(_cfg_get(data, "llm.enabled", False), False),
        llm_provider=_cfg_get(data, "llm.provider", "openai_compatible"),
        llm_model=_cfg_get(data, "llm.model", "gpt-5.4-mini"),
        openai_api_key=api_key,
        llm_base_url=_cfg_get(data, "llm.base_url", ""),
        llm_timeout_seconds=int(_cfg_get(data, "llm.timeout_seconds", 300) or 300),
        top_k_per_route=int(_cfg_get(data, "retrieval.top_k_per_route", 6) or 6),
        max_neighbors=int(_cfg_get(data, "retrieval.max_neighbors", 12) or 12),
        semantic_neighbor_limit=int(_cfg_get(data, "retrieval.semantic_neighbor_limit", 8) or 8),
        evidence_neighbor_limit=int(_cfg_get(data, "retrieval.evidence_neighbor_limit", 6) or 6),
        max_context_items=int(_cfg_get(data, "retrieval.max_context_items", 16) or 16),
        max_evidence_paths=int(_cfg_get(data, "retrieval.max_evidence_paths", 10) or 10),
        section_group_limit=int(_cfg_get(data, "retrieval.section_group_limit", 6) or 6),
        keyword_limit=int(_cfg_get(data, "retrieval.keyword_limit", 8) or 8),
        enable_planner=_cfg_bool(_cfg_get(data, "retrieval.enable_planner", True), True),
        enable_answer_synthesis=_cfg_bool(_cfg_get(data, "retrieval.enable_answer_synthesis", True), True),
        enable_multi_route=_cfg_bool(_cfg_get(data, "retrieval.enable_multi_route", True), True),
        enable_uid_source_lookup=_cfg_bool(_cfg_get(data, "retrieval.enable_uid_source_lookup", True), True),
        fallback_to_text_source_match=_cfg_bool(_cfg_get(data, "retrieval.fallback_to_text_source_match", True), True),
        enable_bridge_rerank=_cfg_bool(_cfg_get(data, "retrieval.enable_bridge_rerank", True), True),
        enable_section_grouping=_cfg_bool(_cfg_get(data, "retrieval.enable_section_grouping", True), True),
        enable_evidence_paths=_cfg_bool(_cfg_get(data, "retrieval.enable_evidence_paths", True), True),
        enable_controlled_paths=_cfg_bool(_cfg_get(data, "retrieval.enable_controlled_paths", True), True),
        enable_adaptive_expansion=_cfg_bool(_cfg_get(data, "retrieval.enable_adaptive_expansion", True), True),
        enable_zero_hit_fallback=_cfg_bool(_cfg_get(data, "retrieval.enable_zero_hit_fallback", True), True),
        enable_query_normalization=_cfg_bool(_cfg_get(data, "retrieval.enable_query_normalization", True), True),
        enable_route_widening=_cfg_bool(_cfg_get(data, "retrieval.enable_route_widening", True), True),
        enable_index_widening=_cfg_bool(_cfg_get(data, "retrieval.enable_index_widening", True), True),
        enable_mention_backoff=_cfg_bool(_cfg_get(data, "retrieval.enable_mention_backoff", True), True),
        max_controlled_paths_per_item=int(_cfg_get(data, "retrieval.max_controlled_paths_per_item", 2) or 2),
        second_hop_neighbor_limit=int(_cfg_get(data, "retrieval.second_hop_neighbor_limit", 5) or 5),
        adaptive_second_hop_min_first_hops=int(_cfg_get(data, "retrieval.adaptive_second_hop_min_first_hops", 2) or 2),
        min_route_hits_before_fallback=int(_cfg_get(data, "retrieval.min_route_hits_before_fallback", 2) or 2),
        max_query_variants_per_route=int(_cfg_get(data, "retrieval.max_query_variants_per_route", 6) or 6),
        mention_backoff_source_limit=int(_cfg_get(data, "retrieval.mention_backoff_source_limit", 4) or 4),
        mention_backoff_item_limit_per_source=int(_cfg_get(data, "retrieval.mention_backoff_item_limit_per_source", 6) or 6),
        enable_hybrid_recall=_cfg_bool(_cfg_get(data, "retrieval.enable_hybrid_recall", True), True),
        enable_section_hybrid_recall=_cfg_bool(_cfg_get(data, "retrieval.enable_section_hybrid_recall", True), True),
        enable_path_template_recall=_cfg_bool(_cfg_get(data, "retrieval.enable_path_template_recall", True), True),
        enable_source_snippets=_cfg_bool(_cfg_get(data, "retrieval.enable_source_snippets", True), True),
        section_recall_top_k=int(_cfg_get(data, "retrieval.section_recall_top_k", 4) or 4),
        section_recall_item_limit=int(_cfg_get(data, "retrieval.section_recall_item_limit", 5) or 5),
        max_source_snippets_per_item=int(_cfg_get(data, "retrieval.max_source_snippets_per_item", 3) or 3),
        snippet_char_limit=int(_cfg_get(data, "retrieval.snippet_char_limit", 320) or 320),
        max_controlled_hops=int(_cfg_get(data, "retrieval.max_controlled_hops", 4) or 4),
        promoted_path_item_limit=int(_cfg_get(data, "retrieval.promoted_path_item_limit", 8) or 8),
        enable_lexical_alias_resolution=_cfg_bool(_cfg_get(data, "retrieval.enable_lexical_alias_resolution", True), True),
        enable_exact_canonical_lookup=_cfg_bool(_cfg_get(data, "retrieval.enable_exact_canonical_lookup", True), True),
        lexical_exact_limit=int(_cfg_get(data, "retrieval.lexical_exact_limit", 8) or 8),
        lexical_family_limit=int(_cfg_get(data, "retrieval.lexical_family_limit", 12) or 12),
        lexical_exact_score_scale=float(_cfg_get(data, "retrieval.lexical_exact_score_scale", 1.18) or 1.18),
        debug=_cfg_bool(_cfg_get(data, "retrieval.debug", False), False),
        prompt_dir=_resolve_prompt_dir(_cfg_get(data, "retrieval.prompt_dir", "")),
        graph_namespace=_cfg_get(data, "neo4j.graph_namespace", _cfg_get(data, "retrieval.graph_namespace", "orca_manual")),
        enable_namespace_filter=_cfg_bool(_cfg_get(data, "neo4j.enable_namespace_filter", True), True),
        rebuild_fulltext_indexes=_cfg_bool(_cfg_get(data, "retrieval.rebuild_fulltext_indexes", False), False),
        fulltext_index_entity=_cfg_get(data, "retrieval.fulltext_index_entity", "kg_entity_ft"),
        fulltext_index_structure=_cfg_get(data, "retrieval.fulltext_index_structure", "kg_structure_ft"),
        fulltext_index_syntax=_cfg_get(data, "retrieval.fulltext_index_syntax", "kg_syntax_ft"),
        fulltext_index_template=_cfg_get(data, "retrieval.fulltext_index_template", "kg_template_ft"),
        fulltext_index_other=_cfg_get(data, "retrieval.fulltext_index_other", "kg_other_ft"),
        forced_routes=_cfg_tuple(_cfg_get(data, "retrieval.forced_routes", [])),
    )


@classmethod
def _from_project_defaults(cls, project_root: str | Path | None = None) -> "RetrievalConfig":
    root = Path(project_root).expanduser().resolve() if project_root else Path(__file__).resolve().parents[2]
    return cls.from_json(root / "configs" / "kg_retrieval.default.json")


RetrievalConfig.from_json = _from_json
RetrievalConfig.from_project_defaults = _from_project_defaults
