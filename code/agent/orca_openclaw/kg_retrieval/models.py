from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class RetrievalBias:
    prefer_local_section: bool = False
    prefer_troubleshooting_pattern: bool = False
    prefer_template_examples: bool = False
    allow_cross_section: bool = True
    require_original_snippets: bool = True
    enable_deeper_expansion: bool = False
    section_recall_weight: float = 0.16
    path_recall_weight: float = 0.14
    max_hops: int = 2
    notes: list[str] = field(default_factory=list)


@dataclass
class RetrievalPlan:
    question: str
    routes: list[str]
    keywords: list[str]
    entities: list[str] = field(default_factory=list)
    intent: str = "general"
    reasoning: str = ""
    retrieval_bias: RetrievalBias = field(default_factory=RetrievalBias)


@dataclass
class SourceRef:
    source_uid: str
    source_name: str
    source_kind: str
    source_role: str = "source"


@dataclass
class SourceSnippet:
    source_uid: str
    source_name: str
    source_kind: str
    title: str = ""
    path_text: str = ""
    snippet_text: str = ""
    source_role: str = "source"


@dataclass
class NeighborRef:
    rel: str
    uid: str
    name: str
    kind: str
    retrieval_group: str = "other"
    is_noncanonical_kind: bool = False
    direction: str = "undirected"
    section_scope: str = ""
    is_cross_section_bridge: bool = False
    via: str = ""
    reason: str = ""
    similarity: float = 0.0
    source_section_uid: str = ""
    source_chunk_uid: str = ""


@dataclass
class PathHop:
    step_index: int
    from_uid: str
    from_name: str
    from_kind: str
    rel: str
    uid: str
    name: str
    kind: str
    retrieval_group: str = "other"
    section_scope: str = ""
    is_cross_section_bridge: bool = False
    via: str = ""
    reason: str = ""
    similarity: float = 0.0
    role: str = "semantic"


@dataclass
class RetrievalSignals:
    base_score: float = 0.0
    route_bonus: float = 0.0
    kind_bonus: float = 0.0
    semantic_neighbor_bonus: float = 0.0
    evidence_grounding_bonus: float = 0.0
    same_section_bonus: float = 0.0
    cross_section_bridge_bonus: float = 0.0
    anchor_penalty: float = 0.0
    duplicate_bonus: float = 0.0
    noncanonical_penalty: float = 0.0
    judge_bonus: float = 0.0
    reason_bonus: float = 0.0
    path_bonus: float = 0.0
    semantic_neighbor_count: int = 0
    evidence_neighbor_count: int = 0
    source_count: int = 0
    matched_route_count: int = 1
    total_score: float = 0.0
    notes: list[str] = field(default_factory=list)


@dataclass
class RetrievedItem:
    uid: str
    name: str
    kind: str
    score: float
    route: str
    retrieval_group: str = "other"
    is_noncanonical_kind: bool = False
    description: str = ""
    evidence: str = ""
    source_section: str = ""
    source_section_uid: str = ""
    source_chunk_uid: str = ""
    path_text: str = ""
    title_text: str = ""
    source_sections: list[SourceRef] = field(default_factory=list)
    source_chunks: list[SourceRef] = field(default_factory=list)
    source_snippets: list[SourceSnippet] = field(default_factory=list)
    sources: list[dict[str, Any]] = field(default_factory=list)
    semantic_neighbors: list[NeighborRef] = field(default_factory=list)
    evidence_neighbors: list[NeighborRef] = field(default_factory=list)
    neighbors: list[dict[str, Any]] = field(default_factory=list)
    retrieval_signals: RetrievalSignals = field(default_factory=RetrievalSignals)
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class EvidenceSnippet:
    uid: str
    name: str
    kind: str
    route: str
    score: float
    note: str = ""
    excerpt: str = ""


@dataclass
class SectionGroup:
    section_uid: str
    section_name: str
    section_kind: str = "Section"
    total_score: float = 0.0
    item_count: int = 0
    routes: list[str] = field(default_factory=list)
    kinds: list[str] = field(default_factory=list)
    retrieval_groups: list[str] = field(default_factory=list)
    member_uids: list[str] = field(default_factory=list)
    highlights: list[EvidenceSnippet] = field(default_factory=list)
    source_snippets: list[SourceSnippet] = field(default_factory=list)


@dataclass
class EvidencePath:
    path_id: str
    route: str
    head_uid: str
    head_name: str
    head_kind: str
    score: float
    summary: str = ""
    section_uid: str = ""
    section_name: str = ""
    chunk_uid: str = ""
    chunk_name: str = ""
    semantic_hops: list[NeighborRef] = field(default_factory=list)
    evidence_neighbors: list[NeighborRef] = field(default_factory=list)
    source_refs: list[SourceRef] = field(default_factory=list)
    source_snippets: list[SourceSnippet] = field(default_factory=list)
    supporting_items: list[EvidenceSnippet] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    path_hops: list[PathHop] = field(default_factory=list)
    template_name: str = ""
    expansion_reason: str = ""
    hop_count: int = 0
    adaptive_actions: list[str] = field(default_factory=list)


@dataclass
class RetrievalBundle:
    plan: RetrievalPlan
    items: list[RetrievedItem]
    grouped: dict[str, list[RetrievedItem]]
    used_queries: dict[str, str]
    diagnostics: dict[str, Any] = field(default_factory=dict)
    evidence_paths: list[EvidencePath] = field(default_factory=list)
    section_groups: list[SectionGroup] = field(default_factory=list)
    manual_source_versions: list[str] = field(default_factory=list)
    version_evidence: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class AnswerPayload:
    answer: str
    citations: list[str] = field(default_factory=list)
    reasoning: str = ""
    follow_up_suggestions: list[str] = field(default_factory=list)
    bundle: RetrievalBundle | None = None
