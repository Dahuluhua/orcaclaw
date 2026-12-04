from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


AgentName = Literal["syntax", "content", "template"]
JudgeDecision = Literal[
    "merge_to_canonical",
    "retype_and_merge",
    "retype_only",
    "drop_redundant",
    "keep_separate",
    "suppress_warning",
]


class StrictBaseModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class RouterDecision(StrictBaseModel):
    selected_agents: list[AgentName]
    reason: str


class PropertyItem(StrictBaseModel):
    key: str
    value: str


class AgentNode(StrictBaseModel):
    kind: str
    name: str
    description: str
    aliases: list[str]
    properties: list[PropertyItem]
    evidence: str
    confidence: float | None = None


class AgentRelation(StrictBaseModel):
    start_kind: str
    start_name: str
    end_kind: str
    end_name: str
    rel_type: str
    properties: list[PropertyItem]
    evidence: str
    confidence: float | None = None


class AgentExtractionOutput(StrictBaseModel):
    nodes: list[AgentNode]
    relations: list[AgentRelation]
    notes: list[str]


class ValidatorWarning(StrictBaseModel):
    type: str
    message: str
    target: str


class ValidatorOutput(StrictBaseModel):
    warnings: list[ValidatorWarning]


class JudgeNodeRetype(StrictBaseModel):
    uid: str
    new_kind: str


class JudgeResolution(StrictBaseModel):
    normalized_name: str
    decision: JudgeDecision
    canonical_uid: str | None = None
    canonical_kind: str | None = None
    merge_uids: list[str] = Field(default_factory=list)
    drop_uids: list[str] = Field(default_factory=list)
    retypes: list[JudgeNodeRetype] = Field(default_factory=list)
    reason: str = ""


class GlobalJudgeBatchOutput(StrictBaseModel):
    resolutions: list[JudgeResolution] = Field(default_factory=list)


PairRelationDecision = Literal["none", "a_to_b", "b_to_a", "bidirectional"]


class PairRelationJudgement(StrictBaseModel):
    pair_id: str
    decision: PairRelationDecision
    a_to_b_rel_type: str | None = None
    b_to_a_rel_type: str | None = None
    reason: str = ""


class PairRelationBatchOutput(StrictBaseModel):
    judgements: list[PairRelationJudgement] = Field(default_factory=list)


OmissionDecision = Literal["material_missed_link", "redundant_or_reciprocal", "optional_enrichment", "no_link", "uncertain"]


class OmissionAuditJudgement(StrictBaseModel):
    pair_id: str
    decision: OmissionDecision
    direction: PairRelationDecision
    a_to_b_rel_type: str | None = None
    b_to_a_rel_type: str | None = None
    evidence_basis: list[str] = Field(default_factory=list)
    why_missed: list[str] = Field(default_factory=list)
    reason: str = ""


class OmissionAuditBatchOutput(StrictBaseModel):
    judgements: list[OmissionAuditJudgement] = Field(default_factory=list)


class SourceSectionAuditOutput(StrictBaseModel):
    missing_entities: list[str] = Field(default_factory=list)
    missing_templates: list[str] = Field(default_factory=list)
    missing_relations: list[str] = Field(default_factory=list)
    missing_anchors: list[str] = Field(default_factory=list)
    unsupported_graph_items: list[str] = Field(default_factory=list)
    entity_coverage: float = 0.0
    template_coverage: float = 0.0
    relation_coverage: float = 0.0
    anchor_integrity: float = 0.0
    notes: list[str] = Field(default_factory=list)
