from __future__ import annotations

from dataclasses import dataclass

from orca_kg.extractors.base import ExtractionContext
from orca_kg.extractors.graph_adapter import repair_bidirectional_anchors
from orca_kg.extractors.type_rules import (
    CONTENT_SHOULD_NOT_BE_PLATFORM,
    NOISY_CONCEPTS,
    SYNTAX_FALSE_FRIENDS,
    normalize_lower,
)
from orca_kg.loader import SimpleDocument
from orca_kg.schemas import KnowledgeGraph
from orca_kg.utils import extract_code_blocks

ANCHOR_REL_TYPES = {"HAS_ENTITY", "DOCUMENTED_IN", "SUPPORTS_ENTITY", "SUPPORTED_BY_TEXT", "HAS_EXAMPLE"}
NON_STRUCTURE = {"Manual", "Chapter", "Section", "Chunk"}


@dataclass
class ValidationResult:
    warnings: list[str]


class Validator:
    def validate(
        self,
        doc: SimpleDocument,
        context: ExtractionContext,
        graph: KnowledgeGraph,
        selected_agents: tuple[str, ...],
    ) -> ValidationResult:
        warnings: list[str] = []
        repair_bidirectional_anchors(graph, context)
        text = doc.page_content or ""
        profile = getattr(context, "section_profile", {}) or {}
        adaptive = profile.get("adaptive") or {}
        cue_counts = profile.get("cue_counts") or {}
        has_code = bool(extract_code_blocks(text)) or any(tok in text for tok in ("!", "%", "*xyz", "* xyz", "orca ", "mpirun"))

        kinds = {node.kind for node in graph.nodes.values()}
        by_name: dict[str, list[str]] = {}
        semantic_edge_count = 0
        for rel in graph.relations.values():
            if rel.rel_type not in ANCHOR_REL_TYPES:
                semantic_edge_count += 1
        for node in graph.nodes.values():
            by_name.setdefault(normalize_lower(node.name), []).append(node.kind)

        syntax_expected = "syntax" in selected_agents or adaptive.get("syntax_priority") == "high"
        template_expected = "template" in selected_agents or adaptive.get("template_priority") == "high"
        content_expected = "content" in selected_agents or adaptive.get("content_priority") != "low"

        if syntax_expected and (has_code or cue_counts.get("syntax", 0) >= 2) and not (
            {"SyntaxCommand", "SyntaxBlock", "SyntaxKeyword", "SyntaxOption", "SyntaxParameter", "SyntaxPattern"} & kinds
        ):
            warnings.append(f"[Validator] section='{context.section_name}' possible missing syntax nodes")

        if template_expected and (has_code or cue_counts.get("template", 0) >= 1) and not ({"ExampleTemplate", "TemplateVariable", "UseCase"} & kinds):
            warnings.append(f"[Validator] section='{context.section_name}' possible missing example/template")
        if template_expected and ({"TemplateVariable", "UseCase"} & kinds) and "ExampleTemplate" not in kinds:
            warnings.append(f"[Validator] section='{context.section_name}' template variables/use cases exist but no ExampleTemplate anchor was extracted")

        rich_content_kinds = {"Problem", "Solution", "Recommendation", "WorkflowStep", "UseCase", "Warning", "Program", "Module", "EnvironmentVariable", "FileType"}
        rich_content_present = len(rich_content_kinds & kinds)
        if content_expected and (cue_counts.get("content", 0) + cue_counts.get("workflow", 0) >= 2) and rich_content_present < 2:
            warnings.append(f"[Validator] section='{context.section_name}' content recall may be low")

        for node in graph.nodes.values():
            if node.kind in NON_STRUCTURE:
                continue
            lowered = normalize_lower(node.name)
            if node.kind == "Concept" and lowered in NOISY_CONCEPTS:
                continue
            if node.kind == "Platform" and lowered in CONTENT_SHOULD_NOT_BE_PLATFORM:
                warnings.append(f"[Validator] section='{context.section_name}' Platform type may be wrong: {node.name}")
            if node.kind.startswith("Syntax") and lowered in SYNTAX_FALSE_FRIENDS:
                warnings.append(f"[Validator] section='{context.section_name}' Syntax node may be out of scope: {node.name}")

        for name, node_kinds in by_name.items():
            unique_kinds = set(node_kinds)
            if len(unique_kinds) >= 4:
                warnings.append(f"[Validator] section='{context.section_name}' too many node kinds for same name: {name} -> {sorted(unique_kinds)}")

        non_structure_nodes = [n for n in graph.nodes.values() if n.kind not in NON_STRUCTURE]
        if non_structure_nodes and semantic_edge_count < max(3, len(non_structure_nodes) // 4):
            warnings.append(f"[Validator] section='{context.section_name}' local semantic relation density looks low")

        return ValidationResult(warnings=warnings)
