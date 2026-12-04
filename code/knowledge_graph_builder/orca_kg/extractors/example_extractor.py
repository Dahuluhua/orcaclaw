from __future__ import annotations

from orca_kg.extractors.base import BaseExtractor, ExtractionContext
from orca_kg.loader import SimpleDocument
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph
from orca_kg.section_profile import parse_blocks
from orca_kg.utils import (
    compact_text,
    extract_code_blocks,
    extract_options,
    extract_placeholders,
    find_shell_like_commands,
    infer_command_name,
    make_template,
    normalize_name,
    stable_uid,
    tokenize_concepts,
)


class ExampleExtractor(BaseExtractor):
    family = "example"

    EXAMPLE_MARKERS = ("example", "examples", "case", "template", "usage", "keyword", "block")

    def extract(
        self,
        doc: SimpleDocument,
        context: ExtractionContext,
        graph: KnowledgeGraph,
    ) -> None:
        text = doc.page_content or ""
        lowered = text.lower()
        profile = getattr(context, "section_profile", {}) or {}
        blocks = profile.get("blocks") or parse_blocks(text)
        code_blocks = extract_code_blocks(text)

        example_candidates: list[tuple[str, str]] = []

        for block in code_blocks:
            b = block.strip()
            if not b:
                continue
            if any(tok in b for tok in ("!", "%", "*xyz", "* xyz", "end", "orca ", "mpirun ", "tail -f")):
                example_candidates.append((b, "code_block"))
            elif len(b.splitlines()) <= 10:
                example_candidates.append((b, "code_block"))

        if any(marker in lowered for marker in self.EXAMPLE_MARKERS):
            example_candidates.extend((b.strip(), "code_block") for b in code_blocks if b.strip())

        for block in blocks:
            btype = block.get("type")
            if btype in {"markdown_table", "pseudo_table"}:
                header = ' | '.join((block.get('header') or [])[:6]).lower()
                if any(tok in header for tok in ("example", "usage", "command", "input", "snippet")):
                    for row in (block.get('rows') or [])[1:6]:
                        row_txt = ' | '.join(row[:6]).strip()
                        if row_txt:
                            example_candidates.append((row_txt, 'table_row'))
            elif btype in {"ordered_list", "bullet_list"}:
                list_text = block.get("text", "").strip()
                if any(tok in list_text.lower() for tok in ("run ", "set ", "use ", "restart", "example", "procedure")):
                    example_candidates.append((list_text, 'list'))

        syntaxy_lines = []
        for raw_line in text.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            if any(tok in line for tok in ("!", "%", "*xyz", "* xyz", "orca ", "mpirun ")) and len(line) <= 160:
                syntaxy_lines.append(line)
        example_candidates.extend((line, 'line') for line in syntaxy_lines[:8])

        seen = set()
        deduped = []
        for item, origin in example_candidates:
            key = normalize_name(item).lower()
            if not key or key in seen:
                continue
            seen.add(key)
            deduped.append((item, origin))
        example_candidates = deduped[:16]

        usecase_uid = None
        if example_candidates:
            usecase_uid = stable_uid("usecase", context.section_name.lower())
            graph.add_node(
                GraphNode(
                    uid=usecase_uid,
                    kind="UseCase",
                    name=context.section_name,
                    properties={
                        "source_section": context.section_name,
                        "chapter": context.chapter_name,
                        "description": f"Reusable scenario derived from section: {context.section_name}",
                        "evidence_mode": "rule_inferred",
                        "semantic_maturity": "surface",
                        "block_origin": "section",
                    },
                    families={"example"},
                )
            )

        for idx, (example_text, origin) in enumerate(example_candidates):
            template = make_template(example_text)
            example_uid = stable_uid("example", context.section_uid, idx, template)
            graph.add_node(
                GraphNode(
                    uid=example_uid,
                    kind="ExampleTemplate",
                    name=f"{context.section_name} Example {idx + 1}",
                    properties={
                        "raw_example": example_text,
                        "template": template,
                        "preview": compact_text(example_text, 140),
                        "source_section": context.section_name,
                        "chapter": context.chapter_name,
                        "evidence_mode": "rule_inferred",
                        "semantic_maturity": "surface",
                        "block_origin": origin,
                    },
                    families={"example"},
                )
            )

            graph.add_relation(GraphRelation(start_uid=context.section_uid, end_uid=example_uid, rel_type="HAS_EXAMPLE", properties={"relation_layer": "coverage", "support_type": "template"}))
            graph.add_relation(GraphRelation(start_uid=context.chunk_uid, end_uid=example_uid, rel_type="HAS_EXAMPLE", properties={"relation_layer": "coverage", "support_type": "template"}))

            if usecase_uid is not None:
                graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=usecase_uid, rel_type="SUITABLE_FOR", properties={"relation_layer": "coverage", "support_type": "template"}))

            command_hits = 0
            for line in find_shell_like_commands(example_text):
                command_name = infer_command_name(line)
                if command_name:
                    command_uid = stable_uid("command", command_name.lower())
                    graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=command_uid, rel_type="USES_COMMAND", properties={"relation_layer": "coverage", "support_type": "template"}))
                    command_hits += 1

                for opt in extract_options(line):
                    option_uid = stable_uid("option", opt.lower())
                    graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=option_uid, rel_type="USES_OPTION", properties={"relation_layer": "coverage", "support_type": "template"}))

                for param in extract_placeholders(line):
                    param_uid = stable_uid("param", param.lower())
                    graph.add_relation(
                        GraphRelation(
                            start_uid=example_uid,
                            end_uid=param_uid,
                            rel_type="HAS_VARIABLE" if param.startswith("<") else "USES_PARAMETER",
                            properties={"relation_layer": "coverage", "support_type": "template"},
                        )
                    )

            for ph in extract_placeholders(template):
                param_uid = stable_uid("templatevar", ph.lower())
                graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=param_uid, rel_type="HAS_VARIABLE", properties={"relation_layer": "coverage", "support_type": "template"}))

            concepts = tokenize_concepts(example_text)[:8]
            section_concepts = tokenize_concepts(context.section_name)[:4]
            for concept in list(dict.fromkeys(concepts + section_concepts)):
                concept_uid = stable_uid("concept", concept.lower())
                graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=concept_uid, rel_type="SHOWS_CONCEPT", properties={"relation_layer": "coverage", "support_type": "template"}))

            if command_hits == 0 and any(tok in example_text for tok in ("!", "%", "*xyz", "* xyz", "end")):
                pattern_uid = stable_uid("pattern", template.lower())
                graph.add_relation(GraphRelation(start_uid=example_uid, end_uid=pattern_uid, rel_type="ILLUSTRATES", properties={"relation_layer": "coverage", "support_type": "template"}))
