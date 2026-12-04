from __future__ import annotations

from orca_kg.extractors.base import BaseExtractor, ExtractionContext
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.loader import SimpleDocument
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph
from orca_kg.utils import compact_text, make_template, normalize_name, stable_uid


class LLMExtractor(BaseExtractor):
    family = "llm"

    def __init__(self, llm_client: OpenAILLMClient) -> None:
        self.llm_client = llm_client

    def extract(
        self,
        doc: SimpleDocument,
        context: ExtractionContext,
        graph: KnowledgeGraph,
    ) -> None:
        result = self.llm_client.extract_document(
            title=context.title,
            chapter_name=context.chapter_name,
            section_name=context.section_name,
            text=doc.page_content or "",
        )
        if not result:
            return

        for cmd in result.commands:
            command_name = normalize_name(cmd.name)
            if not command_name:
                continue
            command_uid = stable_uid("command", command_name.lower())
            graph.add_node(
                GraphNode(
                    uid=command_uid,
                    kind="SyntaxCommand",
                    name=command_name,
                    properties={
                        "command_line_example": normalize_name(cmd.command_line),
                        "description": cmd.description,
                        "source_section": context.section_name,
                        "extracted_by": "llm",
                    },
                    families={"syntax", "llm"},
                )
            )
            graph.add_relation(
                GraphRelation(
                    start_uid=context.section_uid,
                    end_uid=command_uid,
                    rel_type="DOCUMENTS",
                    properties={"via": "llm_extractor"},
                )
            )
            graph.add_relation(
                GraphRelation(
                    start_uid=context.chunk_uid,
                    end_uid=command_uid,
                    rel_type="DOCUMENTS",
                    properties={"via": "llm_extractor"},
                )
            )

            for opt in cmd.options:
                opt = normalize_name(opt)
                if not opt:
                    continue
                option_uid = stable_uid("option", opt.lower())
                graph.add_node(
                    GraphNode(
                        uid=option_uid,
                        kind="SyntaxOption",
                        name=opt,
                        properties={
                            "source_section": context.section_name,
                            "extracted_by": "llm",
                        },
                        families={"syntax", "llm"},
                    )
                )
                graph.add_relation(
                    GraphRelation(
                        start_uid=command_uid,
                        end_uid=option_uid,
                        rel_type="HAS_OPTION",
                    )
                )

            for param in cmd.parameters:
                param = normalize_name(param)
                if not param:
                    continue
                param_uid = stable_uid("param", param.lower())
                graph.add_node(
                    GraphNode(
                        uid=param_uid,
                        kind="SyntaxParameter",
                        name=param,
                        properties={
                            "source_section": context.section_name,
                            "extracted_by": "llm",
                        },
                        families={"syntax", "llm"},
                    )
                )
                graph.add_relation(
                    GraphRelation(
                        start_uid=command_uid,
                        end_uid=param_uid,
                        rel_type="TAKES_PARAMETER",
                    )
                )

            for pattern in cmd.patterns:
                pattern = normalize_name(pattern)
                if not pattern:
                    continue
                pattern_uid = stable_uid("pattern", pattern)
                graph.add_node(
                    GraphNode(
                        uid=pattern_uid,
                        kind="SyntaxPattern",
                        name=compact_text(pattern, 80),
                        properties={
                            "raw_pattern": pattern,
                            "source_section": context.section_name,
                            "extracted_by": "llm",
                        },
                        families={"syntax", "llm"},
                    )
                )
                graph.add_relation(
                    GraphRelation(
                        start_uid=context.section_uid,
                        end_uid=pattern_uid,
                        rel_type="HAS_PATTERN",
                    )
                )

        for concept in result.concepts:
            concept_name = normalize_name(concept.name)
            if not concept_name:
                continue
            concept_uid = stable_uid("concept", concept_name.lower())
            graph.add_node(
                GraphNode(
                    uid=concept_uid,
                    kind="Concept",
                    name=concept_name,
                    properties={
                        "description": concept.description,
                        "aliases": concept.aliases,
                        "source_section": context.section_name,
                        "chapter": context.chapter_name,
                        "extracted_by": "llm",
                    },
                    families={"content", "llm"},
                )
            )
            graph.add_relation(
                GraphRelation(
                    start_uid=context.section_uid,
                    end_uid=concept_uid,
                    rel_type="MENTIONS_CONCEPT",
                    properties={"weight": 2, "via": "llm_extractor"},
                )
            )

        for idx, example in enumerate(result.examples):
            raw_text = (example.raw_text or "").strip()
            if not raw_text:
                continue
            template = example.template.strip() or make_template(raw_text)
            example_uid = stable_uid("example", context.section_uid, idx, template)
            graph.add_node(
                GraphNode(
                    uid=example_uid,
                    kind="ExampleTemplate",
                    name=normalize_name(example.name) or f"{context.section_name} Example {idx + 1}",
                    properties={
                        "raw_example": raw_text,
                        "template": template,
                        "preview": compact_text(raw_text, 120),
                        "purpose": example.purpose,
                        "source_section": context.section_name,
                        "extracted_by": "llm",
                    },
                    families={"example", "llm"},
                )
            )
            graph.add_relation(GraphRelation(start_uid=context.section_uid, end_uid=example_uid, rel_type="HAS_EXAMPLE"))
            graph.add_relation(GraphRelation(start_uid=context.chunk_uid, end_uid=example_uid, rel_type="HAS_EXAMPLE"))

            for command_name in example.commands:
                command_name = normalize_name(command_name)
                if command_name:
                    graph.add_relation(
                        GraphRelation(
                            start_uid=example_uid,
                            end_uid=stable_uid("command", command_name.lower()),
                            rel_type="USES_COMMAND",
                        )
                    )
            for opt in example.options:
                opt = normalize_name(opt)
                if opt:
                    graph.add_relation(
                        GraphRelation(
                            start_uid=example_uid,
                            end_uid=stable_uid("option", opt.lower()),
                            rel_type="USES_OPTION",
                        )
                    )
            for param in example.parameters:
                param = normalize_name(param)
                if param:
                    graph.add_relation(
                        GraphRelation(
                            start_uid=example_uid,
                            end_uid=stable_uid("param", param.lower()),
                            rel_type="USES_PARAMETER",
                        )
                    )
            for concept_name in example.concepts:
                concept_name = normalize_name(concept_name)
                if concept_name:
                    graph.add_relation(
                        GraphRelation(
                            start_uid=example_uid,
                            end_uid=stable_uid("concept", concept_name.lower()),
                            rel_type="SHOWS_CONCEPT",
                        )
                    )

        for rel in result.relation_hints:
            src_uid = stable_uid("concept", normalize_name(rel.source).lower())
            dst_uid = stable_uid("concept", normalize_name(rel.target).lower())
            if src_uid == dst_uid:
                continue

            rel_type = self._normalize_relation_type(rel.rel_type, rel.reason)

            graph.add_relation(
                GraphRelation(
                    start_uid=src_uid,
                    end_uid=dst_uid,
                    rel_type=rel_type,
                    properties={
                        "reason": rel.reason,
                        "via": "llm_extractor",
                        "source_section": context.section_name,
                    },
                )
            )
    def _normalize_relation_type(self, rel_type: str | None, reason: str | None = None) -> str:
        raw = normalize_name(rel_type or "").upper()
        reason_norm = normalize_name(reason or "").lower()

        if not raw:
            if any(tok in reason_norm for tok in ("refine", "specific case", "subset", "specialized")):
                return "REFINES"
            if any(tok in reason_norm for tok in ("co-occur", "often together", "used together", "paired with")):
                return "CO_OCCURS_WITH"
            if any(tok in reason_norm for tok in ("associated", "related concept", "same topic", "similar topic")):
                return "ASSOCIATED_WITH"
            return "ASSOCIATED_WITH"

        alias_map = {
            "RELATED_TO": "ASSOCIATED_WITH",
            "RELATED": "ASSOCIATED_WITH",
            "ASSOCIATED": "ASSOCIATED_WITH",
            "ASSOCIATED_WITH": "ASSOCIATED_WITH",
            "STRONGLY_ASSOCIATED": "STRONGLY_ASSOCIATED_WITH",
            "STRONGLY_ASSOCIATED_WITH": "STRONGLY_ASSOCIATED_WITH",
            "CO_OCCURS": "CO_OCCURS_WITH",
            "CO_OCCURS_WITH": "CO_OCCURS_WITH",
            "REFINE": "REFINES",
            "REFINES": "REFINES",
        }

        return alias_map.get(raw, raw)
