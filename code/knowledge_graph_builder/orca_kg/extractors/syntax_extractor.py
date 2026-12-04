from __future__ import annotations

import re

from orca_kg.extractors.base import BaseExtractor, ExtractionContext
from orca_kg.loader import SimpleDocument
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph
from orca_kg.section_profile import parse_blocks
from orca_kg.utils import (
    compact_text,
    extract_code_blocks,
    extract_inline_code,
    extract_options,
    extract_placeholders,
    find_shell_like_commands,
    infer_command_name,
    normalize_name,
    stable_uid,
)


class SyntaxExtractor(BaseExtractor):
    family = "syntax"

    def extract(
        self,
        doc: SimpleDocument,
        context: ExtractionContext,
        graph: KnowledgeGraph,
    ) -> None:
        text = doc.page_content or ""
        profile = getattr(context, "section_profile", {}) or {}
        blocks = profile.get("blocks") or parse_blocks(text)
        code_blocks = extract_code_blocks(text)
        inline_codes = extract_inline_code(text)

        command_lines = []
        for block in code_blocks:
            command_lines.extend(find_shell_like_commands(block))
        command_lines.extend(item for item in inline_codes if item.startswith("orca"))
        command_lines.extend(find_shell_like_commands(text))

        for block in blocks:
            if block.get("type") in {"markdown_table", "pseudo_table"}:
                for row in (block.get("rows") or [])[1:10]:
                    row_txt = " ".join(row)
                    if any(tok in row_txt for tok in ("%", "!", "--", "orca", "*xyz", "* xyz")):
                        command_lines.append(row_txt)
                header = " ".join(block.get("header") or [])
                if header and any(tok in header.lower() for tok in ("keyword", "option", "parameter", "block", "command")):
                    command_lines.append(header)

        command_lines = list(dict.fromkeys(normalize_name(x) for x in command_lines if x.strip()))

        for command_line in command_lines:
            command_name = infer_command_name(command_line) or (normalize_name(command_line.split()[0]) if command_line.split() else None)
            if not command_name:
                continue

            command_uid = stable_uid("command", command_name.lower())
            graph.add_node(
                GraphNode(
                    uid=command_uid,
                    kind="SyntaxCommand",
                    name=command_name,
                    properties={
                        "command_line_example": command_line,
                        "source_section": context.section_name,
                        "evidence_mode": "rule_inferred",
                        "semantic_maturity": "surface",
                        "block_origin": "code_or_table",
                    },
                    families={"syntax"},
                )
            )
            graph.add_relation(
                GraphRelation(
                    start_uid=context.section_uid,
                    end_uid=command_uid,
                    rel_type="DOCUMENTS",
                    properties={"via": "syntax_extractor", "relation_layer": "coverage", "support_type": "syntax"},
                )
            )
            graph.add_relation(
                GraphRelation(
                    start_uid=context.chunk_uid,
                    end_uid=command_uid,
                    rel_type="DOCUMENTS",
                    properties={"via": "syntax_extractor", "relation_layer": "coverage", "support_type": "syntax"},
                )
            )

            options = extract_options(command_line)
            for opt in options:
                option_uid = stable_uid("option", opt.lower())
                graph.add_node(
                    GraphNode(
                        uid=option_uid,
                        kind="SyntaxOption",
                        name=opt,
                        properties={"source_section": context.section_name, "evidence_mode": "rule_inferred", "semantic_maturity": "surface", "block_origin": "code_or_table"},
                        families={"syntax"},
                    )
                )
                graph.add_relation(
                    GraphRelation(
                        start_uid=command_uid,
                        end_uid=option_uid,
                        rel_type="HAS_OPTION",
                        properties={"relation_layer": "coverage", "support_type": "syntax"},
                    )
                )

            params = extract_placeholders(command_line)
            for param in params:
                param_uid = stable_uid("param", param.lower())
                graph.add_node(
                    GraphNode(
                        uid=param_uid,
                        kind="SyntaxParameter",
                        name=param,
                        properties={"source_section": context.section_name, "evidence_mode": "rule_inferred", "semantic_maturity": "surface", "block_origin": "code_or_table"},
                        families={"syntax"},
                    )
                )
                graph.add_relation(
                    GraphRelation(
                        start_uid=command_uid,
                        end_uid=param_uid,
                        rel_type="TAKES_PARAMETER",
                        properties={"relation_layer": "coverage", "support_type": "syntax"},
                    )
                )

        patterns = []
        for code in code_blocks + inline_codes:
            value = normalize_name(code)
            if "::=" in value or ("<" in value and ">" in value) or ("[" in value and "]" in value):
                patterns.append(value)
        for block in blocks:
            if block.get("type") in {"markdown_table", "pseudo_table"}:
                for row in (block.get("rows") or [])[1:8]:
                    row_txt = " ".join(row)
                    if row_txt.count("<") and row_txt.count(">"):
                        patterns.append(row_txt)
        patterns = list(dict.fromkeys(patterns))[:14]

        for pattern in patterns:
            pattern_uid = stable_uid("pattern", pattern)
            graph.add_node(
                GraphNode(
                    uid=pattern_uid,
                    kind="SyntaxPattern",
                    name=compact_text(pattern, 80),
                    properties={
                        "raw_pattern": pattern,
                        "source_section": context.section_name,
                        "evidence_mode": "rule_inferred",
                        "semantic_maturity": "surface",
                        "block_origin": "code_or_table",
                    },
                    families={"syntax"},
                )
            )
            graph.add_relation(
                GraphRelation(
                    start_uid=context.section_uid,
                    end_uid=pattern_uid,
                    rel_type="HAS_PATTERN",
                    properties={"relation_layer": "coverage", "support_type": "syntax"},
                )
            )
