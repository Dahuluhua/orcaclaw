from __future__ import annotations

from orca_kg.extractors.base import ExtractionContext
from orca_kg.llm_schemas import AgentExtractionOutput, PropertyItem
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph
from orca_kg.utils import normalize_name, stable_uid


KIND_PREFIX = {
    "Manual": "manual",
    "Chapter": "chapter",
    "Section": "section",
    "Chunk": "chunk",
    "Concept": "concept",
    "Module": "module",
    "Platform": "platform",
    "Problem": "problem",
    "Solution": "solution",
    "Recommendation": "recommendation",
    "Warning": "warning",
    "EnvironmentVariable": "envvar",
    "FileType": "filetype",
    "WorkflowStep": "workflow",
    "Program": "program",
    "ExampleTemplate": "example",
    "TemplateVariable": "templatevar",
    "UseCase": "usecase",
    "SyntaxCommand": "command",
    "SyntaxBlock": "block",
    "SyntaxKeyword": "keyword",
    "SyntaxOption": "option",
    "SyntaxParameter": "param",
    "SyntaxPattern": "pattern",
    "SyntaxConstraint": "constraint",
}

DEFAULT_KIND_BY_FAMILY = {
    "syntax": "SyntaxKeyword",
    "content": "Concept",
    "template": "ExampleTemplate",
}


ANCHOR_EXCLUDED_KINDS = {"Manual", "Chapter", "Section", "Chunk"}


FAMILY_BY_KIND = {
    "SyntaxCommand": {"syntax"},
    "SyntaxBlock": {"syntax"},
    "SyntaxKeyword": {"syntax"},
    "SyntaxOption": {"syntax"},
    "SyntaxParameter": {"syntax"},
    "SyntaxPattern": {"syntax"},
    "SyntaxConstraint": {"syntax"},
    "ExampleTemplate": {"template"},
    "TemplateVariable": {"template"},
    "UseCase": {"template"},
}


def resolve_uid(kind: str, name: str) -> str:
    clean_kind = normalize_name(kind) or "Concept"
    clean_name = normalize_name(name)
    prefix = KIND_PREFIX.get(clean_kind, clean_kind.lower())
    return stable_uid(prefix, clean_name.lower())


def families_for_kind(kind: str, agent_name: str) -> set[str]:
    families = set(FAMILY_BY_KIND.get(kind, {"content" if agent_name == "content" else agent_name}))
    families.add("llm")
    return families


def _kv_items_to_dict(items: list[PropertyItem]) -> dict[str, str]:
    out: dict[str, str] = {}
    for item in items:
        key = normalize_name(item.key)
        if not key:
            continue
        value = item.value if item.value is not None else ""
        if key in out and out[key] and value and out[key] != value:
            out[key] = f"{out[key]} | {value}"
        else:
            out[key] = value
    return out


def to_subgraph(output: AgentExtractionOutput, context: ExtractionContext, agent_name: str) -> KnowledgeGraph:
    graph = KnowledgeGraph()

    for item in output.nodes:
        kind = normalize_name(item.kind) or DEFAULT_KIND_BY_FAMILY.get(agent_name, "Concept")
        name = normalize_name(item.name)
        if not name:
            continue
        uid = resolve_uid(kind, name)
        props = _kv_items_to_dict(item.properties)
        if item.description:
            props.setdefault("description", item.description)
        if item.aliases:
            props.setdefault("aliases", item.aliases)
        if item.evidence:
            props.setdefault("evidence", item.evidence)
        props.setdefault("source_section", context.section_name)
        props.setdefault("chapter", context.chapter_name)
        props.setdefault("extracted_by", agent_name)
        graph.add_node(
            GraphNode(
                uid=uid,
                kind=kind,
                name=name,
                properties=props,
                families=families_for_kind(kind, agent_name),
            )
        )

    for rel in output.relations:
        start_kind = normalize_name(rel.start_kind) or DEFAULT_KIND_BY_FAMILY.get(agent_name, "Concept")
        end_kind = normalize_name(rel.end_kind) or DEFAULT_KIND_BY_FAMILY.get(agent_name, "Concept")
        start_name = normalize_name(rel.start_name)
        end_name = normalize_name(rel.end_name)
        rel_type = normalize_name(rel.rel_type).upper()
        if not start_name or not end_name or not rel_type:
            continue

        start_uid = resolve_uid(start_kind, start_name)
        end_uid = resolve_uid(end_kind, end_name)

        if start_uid not in graph.nodes:
            graph.add_node(
                GraphNode(
                    uid=start_uid,
                    kind=start_kind,
                    name=start_name,
                    properties={
                        "source_section": context.section_name,
                        "chapter": context.chapter_name,
                        "is_stub": True,
                        "extracted_by": agent_name,
                    },
                    families=families_for_kind(start_kind, agent_name),
                )
            )
        if end_uid not in graph.nodes:
            graph.add_node(
                GraphNode(
                    uid=end_uid,
                    kind=end_kind,
                    name=end_name,
                    properties={
                        "source_section": context.section_name,
                        "chapter": context.chapter_name,
                        "is_stub": True,
                        "extracted_by": agent_name,
                    },
                    families=families_for_kind(end_kind, agent_name),
                )
            )

        props = _kv_items_to_dict(rel.properties)
        if rel.evidence:
            props.setdefault("evidence", rel.evidence)
        props.setdefault("source_section", context.section_name)
        props.setdefault("extracted_by", agent_name)

        graph.add_relation(
            GraphRelation(
                start_uid=start_uid,
                end_uid=end_uid,
                rel_type=rel_type,
                properties=props,
            )
        )

    anchor_subgraph(graph, context)
    return graph




def _as_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return [v for v in value if v not in (None, "")]
    if isinstance(value, tuple) or isinstance(value, set):
        return [v for v in value if v not in (None, "")]
    return [value] if value not in (None, "") else []


def repair_bidirectional_anchors(graph: KnowledgeGraph, context: ExtractionContext | None = None) -> None:
    """Idempotently restore section/chunk anchor relations for all non-structure nodes.

    This works both for local subgraphs (using the explicit context) and for merged/global graphs
    where source_section_uid/source_chunk_uid may be strings or merged lists.
    """
    for node in list(graph.nodes.values()):
        if node.kind in ANCHOR_EXCLUDED_KINDS:
            continue
        props = node.properties

        section_uids = _as_list(props.get('source_section_uid'))
        chunk_uids = _as_list(props.get('source_chunk_uid'))
        source_sections = _as_list(props.get('source_section'))
        source_chunk_names = _as_list(props.get('source_chunk_name'))

        if context is not None:
            if context.section_uid not in section_uids:
                section_uids.append(context.section_uid)
            if context.chunk_uid not in chunk_uids:
                chunk_uids.append(context.chunk_uid)
            if context.section_name not in source_sections:
                source_sections.append(context.section_name)
            chunk_name = f"Chunk {context.doc_index + 1}"
            if chunk_name not in source_chunk_names:
                source_chunk_names.append(chunk_name)
            props.setdefault('chapter', context.chapter_name)

        if source_sections:
            props['source_section'] = source_sections[0] if len(source_sections) == 1 else source_sections
        if section_uids:
            props['source_section_uid'] = section_uids[0] if len(section_uids) == 1 else section_uids
        if chunk_uids:
            props['source_chunk_uid'] = chunk_uids[0] if len(chunk_uids) == 1 else chunk_uids
        if source_chunk_names:
            props['source_chunk_name'] = source_chunk_names[0] if len(source_chunk_names) == 1 else source_chunk_names

        if node.kind == 'ExampleTemplate':
            for section_uid in section_uids:
                graph.add_relation(GraphRelation(start_uid=section_uid, end_uid=node.uid, rel_type='HAS_EXAMPLE'))

        for section_uid in section_uids:
            graph.add_relation(GraphRelation(start_uid=section_uid, end_uid=node.uid, rel_type='HAS_ENTITY'))
            graph.add_relation(GraphRelation(start_uid=node.uid, end_uid=section_uid, rel_type='DOCUMENTED_IN'))
        for chunk_uid in chunk_uids:
            graph.add_relation(GraphRelation(start_uid=chunk_uid, end_uid=node.uid, rel_type='SUPPORTS_ENTITY'))
            graph.add_relation(GraphRelation(start_uid=node.uid, end_uid=chunk_uid, rel_type='SUPPORTED_BY_TEXT'))


def anchor_subgraph(graph: KnowledgeGraph, context: ExtractionContext) -> None:
    template_uids: list[str] = []
    template_var_uids: list[str] = []
    use_case_uids: list[str] = []

    for node in list(graph.nodes.values()):
        if node.kind in ANCHOR_EXCLUDED_KINDS:
            continue
        node.properties['source_section'] = context.section_name
        node.properties['source_section_uid'] = context.section_uid
        node.properties['source_chunk_uid'] = context.chunk_uid
        node.properties['source_chunk_name'] = f"Chunk {context.doc_index + 1}"
        node.properties.setdefault("chapter", context.chapter_name)

        graph.add_relation(GraphRelation(start_uid=context.section_uid, end_uid=node.uid, rel_type="HAS_ENTITY"))
        graph.add_relation(GraphRelation(start_uid=node.uid, end_uid=context.section_uid, rel_type="DOCUMENTED_IN"))
        graph.add_relation(GraphRelation(start_uid=context.chunk_uid, end_uid=node.uid, rel_type="SUPPORTS_ENTITY"))
        graph.add_relation(GraphRelation(start_uid=node.uid, end_uid=context.chunk_uid, rel_type="SUPPORTED_BY_TEXT"))

        if node.kind == "ExampleTemplate":
            template_uids.append(node.uid)
            graph.add_relation(GraphRelation(start_uid=context.section_uid, end_uid=node.uid, rel_type="HAS_EXAMPLE"))
        elif node.kind == "TemplateVariable":
            template_var_uids.append(node.uid)
        elif node.kind == "UseCase":
            use_case_uids.append(node.uid)

    if (template_var_uids or use_case_uids) and not template_uids:
        anchor_name = f"{context.section_name} Template Anchor"
        anchor_uid = resolve_uid("ExampleTemplate", anchor_name)
        graph.add_node(
            GraphNode(
                uid=anchor_uid,
                kind="ExampleTemplate",
                name=anchor_name,
                properties={
                    "description": "Auto-created template anchor to keep template subgraph connected.",
                    "source_section": context.section_name,
                    "source_section_uid": context.section_uid,
                    "source_chunk_uid": context.chunk_uid,
                    "chapter": context.chapter_name,
                    "is_stub": True,
                    "auto_anchor": True,
                },
                families={"template", "system"},
            )
        )
        graph.add_relation(GraphRelation(start_uid=context.section_uid, end_uid=anchor_uid, rel_type="HAS_EXAMPLE"))
        graph.add_relation(GraphRelation(start_uid=context.chunk_uid, end_uid=anchor_uid, rel_type="SUPPORTS_ENTITY"))
        graph.add_relation(GraphRelation(start_uid=anchor_uid, end_uid=context.section_uid, rel_type="DOCUMENTED_IN"))
        graph.add_relation(GraphRelation(start_uid=anchor_uid, end_uid=context.chunk_uid, rel_type="SUPPORTED_BY_TEXT"))
        graph.add_relation(GraphRelation(start_uid=context.section_uid, end_uid=anchor_uid, rel_type="HAS_ENTITY"))
        template_uids = [anchor_uid]

    if template_uids:
        anchor_uid = template_uids[0]
        for uid in template_var_uids:
            graph.add_relation(GraphRelation(start_uid=anchor_uid, end_uid=uid, rel_type="HAS_VARIABLE"))
        for uid in use_case_uids:
            graph.add_relation(GraphRelation(start_uid=anchor_uid, end_uid=uid, rel_type="SUITABLE_FOR"))

    repair_bidirectional_anchors(graph, context)


# Ensure any node created/merged in local processing ends with valid anchors.
