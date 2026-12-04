from __future__ import annotations

from orca_kg.extractors.type_rules import normalize_lower
from orca_kg.schemas import GraphNode

STRUCTURE_KINDS = {"Manual", "Chapter", "Section", "Chunk"}
SYNTAX_KINDS = {"SyntaxCommand", "SyntaxBlock", "SyntaxOption", "SyntaxParameter", "SyntaxPattern", "SyntaxKeyword"}
TEMPLATE_KINDS = {"ExampleTemplate", "TemplateVariable", "UseCase"}
SEMANTIC_KINDS = {"Concept", "Module", "Program", "Platform", "Problem", "Solution", "Recommendation", "Warning", "WorkflowStep", "FileType", "EnvironmentVariable"}
GENERIC_RELATIONS = {
    "RELATED_TO", "ASSOCIATED_WITH", "SUPPORTS", "APPLIES_TO", "USES", "DESCRIBES", "REPRESENTS",
    "REFERS_TO", "INVOLVES", "CONTAINS", "INCLUDES", "DESCRIBES_USAGE", "DESCRIBES_USAGE_OF",
}


def normalize_relation_label(value: str) -> str:
    return "_".join(normalize_lower(value).split()).upper()


def _same_or_contained(a: str, b: str) -> bool:
    a_n = normalize_lower(a)
    b_n = normalize_lower(b)
    return bool(a_n and b_n and (a_n == b_n or a_n in b_n or b_n in a_n))


def _syntax_usage_rel(kind: str) -> str:
    if kind == "SyntaxCommand":
        return "USES_COMMAND"
    if kind == "SyntaxOption":
        return "USES_OPTION"
    if kind in {"SyntaxParameter", "SyntaxPattern"}:
        return "USES_PARAMETER"
    if kind == "SyntaxBlock":
        return "USES_BLOCK"
    return "USES_PARAMETER"


def enrich_relation_label(start: GraphNode, end: GraphNode, raw_label: str | None) -> str:
    raw = normalize_relation_label(raw_label or "")
    if raw and raw not in GENERIC_RELATIONS:
        return raw

    a_kind = start.kind
    b_kind = end.kind

    # template-centric bridges
    if a_kind == "ExampleTemplate":
        if b_kind == "TemplateVariable":
            return "HAS_VARIABLE"
        if b_kind == "UseCase":
            return "SUITABLE_FOR"
        if b_kind in SYNTAX_KINDS:
            return _syntax_usage_rel(b_kind)
        if b_kind in SEMANTIC_KINDS:
            if b_kind in {"Problem", "Solution", "WorkflowStep", "Recommendation", "Warning"}:
                return "ILLUSTRATES"
            return "SHOWS_CONCEPT"
    if a_kind == "UseCase":
        if b_kind == "ExampleTemplate":
            return "ILLUSTRATED_BY"
        if b_kind in SYNTAX_KINDS:
            return _syntax_usage_rel(b_kind)
        if b_kind in SEMANTIC_KINDS:
            return "APPLIES_TO"
    if a_kind == "TemplateVariable" and b_kind == "ExampleTemplate":
        return "VARIABLE_OF"
    if a_kind == "TemplateVariable" and b_kind in SYNTAX_KINDS:
        return "MATCHES_VARIABLE"

    # workflow / recommendation / warning bridges
    if a_kind == "WorkflowStep" and b_kind in SYNTAX_KINDS:
        return _syntax_usage_rel(b_kind)
    if a_kind == "Recommendation" and b_kind in SYNTAX_KINDS | SEMANTIC_KINDS:
        return "RECOMMENDS"
    if a_kind == "Warning" and b_kind in SYNTAX_KINDS | SEMANTIC_KINDS | TEMPLATE_KINDS:
        return "WARNS_ABOUT"
    if a_kind == "Problem" and b_kind == "Solution":
        return "SOLVED_BY"
    if a_kind == "Solution" and b_kind == "Problem":
        return "SOLVES"

    # syntax structure
    if a_kind in {"SyntaxCommand", "SyntaxBlock"} and b_kind == "SyntaxOption":
        return "HAS_OPTION"
    if a_kind in {"SyntaxCommand", "SyntaxBlock"} and b_kind in {"SyntaxParameter", "SyntaxPattern"}:
        return "TAKES_PARAMETER"
    if a_kind == "SyntaxPattern" and b_kind in {"SyntaxParameter", "TemplateVariable"}:
        return "HAS_PARAMETER"
    if a_kind == "SyntaxOption" and b_kind in {"SyntaxParameter", "TemplateVariable"}:
        return "HAS_PARAMETER"
    if a_kind == "SyntaxBlock" and b_kind == "SyntaxCommand":
        return "HAS_COMMAND"
    if a_kind in SYNTAX_KINDS and b_kind in SEMANTIC_KINDS:
        return "REPRESENTS_CONCEPT"
    if a_kind in SEMANTIC_KINDS and b_kind in SYNTAX_KINDS:
        return _syntax_usage_rel(b_kind)

    # semantic-semantic refinement vs association
    if a_kind in SEMANTIC_KINDS and b_kind in SEMANTIC_KINDS:
        if _same_or_contained(start.name, end.name):
            return "REFINES"
        return "ASSOCIATED_WITH"

    # syntax-syntax
    if a_kind in SYNTAX_KINDS and b_kind in SYNTAX_KINDS:
        if _same_or_contained(start.name, end.name):
            return "REFINES"
        return "CO_OCCURS_WITH"

    # template-template
    if a_kind in TEMPLATE_KINDS and b_kind in TEMPLATE_KINDS:
        if a_kind == "ExampleTemplate" and b_kind == "UseCase":
            return "SUITABLE_FOR"
        return "ASSOCIATED_WITH"

    if _same_or_contained(start.name, end.name):
        return "REFINES"
    return raw or "ASSOCIATED_WITH"
