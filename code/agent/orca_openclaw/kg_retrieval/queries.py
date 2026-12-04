from __future__ import annotations

STRUCTURE_KINDS = ("Manual", "Chapter", "Section", "Chunk")
SYNTAX_KINDS = (
    "SyntaxKeyword",
    "SyntaxOption",
    "SyntaxCommand",
    "SyntaxBlock",
    "SyntaxParameter",
    "SyntaxPattern",
    "Syntax",
)
TEMPLATE_KINDS = ("ExampleTemplate", "TemplateVariable", "UseCase", "Template")
CONTENT_KINDS = (
    "Module",
    "Platform",
    "Program",
    "Concept",
    "Recommendation",
    "Warning",
    "Problem",
    "Solution",
    "WorkflowStep",
    "FileType",
    "EnvironmentVariable",
    "Content",
)

EVIDENCE_REL_TYPES = (
    "HAS_CHAPTER",
    "HAS_SECTION",
    "HAS_CHUNK",
    "PART_OF",
    "HAS_ENTITY",
    "DOCUMENTED_IN",
    "SUPPORTS_ENTITY",
    "SUPPORTED_BY_TEXT",
    "BELONGS_TO_BLOCK",
)

TROUBLESHOOT_KINDS = ("Problem", "Solution", "Recommendation", "Warning", "WorkflowStep")


def _list_literal(values: tuple[str, ...]) -> str:
    return "[" + ", ".join(f"'{value}'" for value in values) + "]"


INDEX_INIT_BASE_STATEMENTS = [
    f"""
MATCH (n:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(n.graph_namespace, '') = $graph_namespace)
SET
  n.id = coalesce(n.id, n.uid),
  n.display_name = coalesce(n.display_name, n.name, n.title, n.uid),
  n.kind = coalesce(n.kind, head(labels(n))),
  n.kind_text = coalesce(n.kind, head(labels(n)), ''),
  n.title_text = coalesce(n.title, ''),
  n.desc_text = coalesce(n.description, ''),
  n.evidence_text = coalesce(n.evidence, ''),
  n.preview_text = coalesce(n.preview, ''),
  n.path_text = coalesce(n.hierarchy_path, ''),
  n.template_text = coalesce(n.template, ''),
  n.raw_example_text = coalesce(n.raw_example, ''),
  n.purpose_text = coalesce(n.purpose, ''),
  n.alias_text =
    CASE
      WHEN n.aliases IS NULL THEN ''
      ELSE reduce(s = '', x IN n.aliases | s + ' ' + toString(x))
    END,
  n.lexical_text = trim(
    toLower(coalesce(n.display_name, '')) + ' ' +
    toLower(replace(replace(replace(replace(replace(coalesce(n.display_name, ''), '!', ''), '%', ''), '_', ''), '-', ''), '.', '')) + ' ' +
    toLower(
      CASE
        WHEN n.aliases IS NULL THEN ''
        ELSE reduce(s = '', x IN n.aliases | s + ' ' + toString(x))
      END
    ) + ' ' +
    toLower(replace(replace(replace(replace(replace(
      CASE
        WHEN n.aliases IS NULL THEN ''
        ELSE reduce(s = '', x IN n.aliases | s + ' ' + toString(x))
      END,
      '!', ''), '%', ''), '_', ''), '-', ''), '.', '')) + ' ' +
    toLower(replace(replace(replace(replace(replace(coalesce(n.uid, ''), '!', ''), '%', ''), '_', ''), '-', ''), '.', ''))
  ),
  n.search_text = trim(
    coalesce(n.display_name, '') + ' ' +
    coalesce(n.title, '') + ' ' +
    coalesce(n.description, '') + ' ' +
    coalesce(n.evidence, '') + ' ' +
    coalesce(n.preview, '') + ' ' +
    coalesce(n.hierarchy_path, '') + ' ' +
    coalesce(n.template, '') + ' ' +
    coalesce(n.raw_example, '') + ' ' +
    coalesce(n.purpose, '') + ' ' +
    coalesce(n.kind, '') + ' ' +
    CASE
      WHEN n.aliases IS NULL THEN ''
      ELSE reduce(s = '', x IN n.aliases | s + ' ' + toString(x))
    END
  ),
  n.retrieval_group =
    CASE
      WHEN n.kind IN {_list_literal(STRUCTURE_KINDS)} THEN 'structure'
      WHEN n.kind IN {_list_literal(SYNTAX_KINDS)} THEN 'syntax'
      WHEN n.kind IN {_list_literal(TEMPLATE_KINDS)} THEN 'template'
      WHEN n.kind IN {_list_literal(CONTENT_KINDS)} THEN 'content'
      ELSE 'other'
    END,
  n.is_noncanonical_kind = CASE
      WHEN n.kind IN {_list_literal(STRUCTURE_KINDS + SYNTAX_KINDS + TEMPLATE_KINDS + CONTENT_KINDS)} THEN false
      ELSE true
    END
""",
    f"""
MATCH (n:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(n.graph_namespace, '') = $graph_namespace)
  AND n.kind IN {_list_literal(STRUCTURE_KINDS)}
SET n:Structure
""",
    f"""
MATCH (n:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(n.graph_namespace, '') = $graph_namespace)
  AND NOT n.kind IN {_list_literal(STRUCTURE_KINDS)}
SET n:Searchable
""",
    f"""
MATCH (n:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(n.graph_namespace, '') = $graph_namespace)
  AND n.kind IN {_list_literal(SYNTAX_KINDS)}
SET n:SyntaxNode
""",
    f"""
MATCH (n:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(n.graph_namespace, '') = $graph_namespace)
  AND n.kind IN {_list_literal(TEMPLATE_KINDS)}
SET n:TemplateNode
""",
    f"""
MATCH (n:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(n.graph_namespace, '') = $graph_namespace)
  AND n.kind IN {_list_literal(CONTENT_KINDS)}
SET n:ContentNode
""",
    """
MATCH (n:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(n.graph_namespace, '') = $graph_namespace)
  AND coalesce(n.retrieval_group, '') = 'other'
SET n:OtherNode
""",
    """
MATCH (n:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(n.graph_namespace, '') = $graph_namespace)
  AND n.kind IN ['Chunk', 'ExampleTemplate']
SET n:EvidenceNode
""",
    """
CREATE CONSTRAINT kg_uid_unique IF NOT EXISTS
FOR (n:KGNode)
REQUIRE n.uid IS UNIQUE
""",
    """
CREATE RANGE INDEX kg_kind_idx IF NOT EXISTS
FOR (n:KGNode)
ON (n.kind)
""",
    """
CREATE RANGE INDEX kg_group_idx IF NOT EXISTS
FOR (n:KGNode)
ON (n.retrieval_group)
""",
    """
CREATE RANGE INDEX kg_namespace_idx IF NOT EXISTS
FOR (n:KGNode)
ON (n.graph_namespace)
""",
    """
CREATE RANGE INDEX kg_source_section_uid_idx IF NOT EXISTS
FOR (n:Searchable)
ON (n.source_section_uid)
""",
    """
CREATE RANGE INDEX kg_source_chunk_uid_idx IF NOT EXISTS
FOR (n:Searchable)
ON (n.source_chunk_uid)
""",
    """
CREATE RANGE INDEX kg_source_section_text_idx IF NOT EXISTS
FOR (n:Searchable)
ON (n.source_section)
""",
    """
CREATE TEXT INDEX kg_display_name_idx IF NOT EXISTS
FOR (n:Searchable)
ON (n.display_name)
""",
    """
CREATE TEXT INDEX kg_path_text_idx IF NOT EXISTS
FOR (n:Structure)
ON (n.path_text)
""",
]

FULLTEXT_DROP_STATEMENTS = [
    "DROP INDEX kg_entity_ft IF EXISTS",
    "DROP INDEX kg_structure_ft IF EXISTS",
    "DROP INDEX kg_syntax_ft IF EXISTS",
    "DROP INDEX kg_template_ft IF EXISTS",
    "DROP INDEX kg_other_ft IF EXISTS",
]

FULLTEXT_CREATE_STATEMENTS = [
    """
CREATE FULLTEXT INDEX kg_entity_ft IF NOT EXISTS
FOR (n:Searchable)
ON EACH [n.display_name, n.search_text, n.lexical_text, n.desc_text, n.alias_text, n.evidence_text, n.kind_text]
""",
    """
CREATE FULLTEXT INDEX kg_structure_ft IF NOT EXISTS
FOR (n:Structure)
ON EACH [n.display_name, n.path_text, n.preview_text, n.title_text]
""",
    """
CREATE FULLTEXT INDEX kg_syntax_ft IF NOT EXISTS
FOR (n:SyntaxNode)
ON EACH [n.display_name, n.search_text, n.lexical_text, n.desc_text, n.alias_text, n.evidence_text, n.kind_text]
""",
    """
CREATE FULLTEXT INDEX kg_template_ft IF NOT EXISTS
FOR (n:TemplateNode)
ON EACH [n.display_name, n.search_text, n.lexical_text, n.desc_text, n.template_text, n.raw_example_text, n.purpose_text, n.kind_text]
""",
    """
CREATE FULLTEXT INDEX kg_other_ft IF NOT EXISTS
FOR (n:OtherNode)
ON EACH [n.display_name, n.search_text, n.lexical_text, n.desc_text, n.alias_text, n.evidence_text, n.kind_text]
""",
]


def build_index_init_statements(*, rebuild_fulltext_indexes: bool = False) -> list[str]:
    statements = list(INDEX_INIT_BASE_STATEMENTS)
    if rebuild_fulltext_indexes:
        statements.extend(FULLTEXT_DROP_STATEMENTS)
    statements.extend(FULLTEXT_CREATE_STATEMENTS)
    return statements


BASE_RETURN_FIELDS = """
RETURN
  node.uid AS uid,
  node.display_name AS name,
  node.kind AS kind,
  coalesce(node.retrieval_group, 'other') AS retrieval_group,
  coalesce(node.is_noncanonical_kind, false) AS is_noncanonical_kind,
  coalesce(node.desc_text, '') AS description,
  coalesce(node.evidence_text, '') AS evidence,
  coalesce(node.source_section, '') AS source_section,
  coalesce(node.source_section_uid, '') AS source_section_uid,
  coalesce(node.source_chunk_uid, '') AS source_chunk_uid,
  coalesce(node.path_text, '') AS path_text,
  coalesce(node.title_text, '') AS title_text,
  coalesce(node.aliases, []) AS aliases,
  score
ORDER BY score DESC
"""

STRUCTURE_SEARCH = f"""
CALL db.index.fulltext.queryNodes($index_name, $query, {{limit: $limit}})
YIELD node, score
WHERE node:Structure
  AND ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
RETURN
  node.uid AS uid,
  node.display_name AS name,
  node.kind AS kind,
  'structure' AS retrieval_group,
  false AS is_noncanonical_kind,
  coalesce(node.desc_text, '') AS description,
  coalesce(node.preview_text, '') AS evidence,
  coalesce(node.path_text, '') AS source_section,
  coalesce(node.uid, '') AS source_section_uid,
  '' AS source_chunk_uid,
  coalesce(node.path_text, '') AS path_text,
  coalesce(node.title_text, '') AS title_text,
  score
ORDER BY score DESC
"""

ENTITY_SEARCH = f"""
CALL db.index.fulltext.queryNodes($index_name, $query, {{limit: $limit}})
YIELD node, score
WHERE node:Searchable
  AND ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
{BASE_RETURN_FIELDS}
"""

SYNTAX_SEARCH = f"""
CALL db.index.fulltext.queryNodes($index_name, $query, {{limit: $limit}})
YIELD node, score
WHERE node:Searchable
  AND ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
  AND coalesce(node.retrieval_group, '') IN ['syntax', 'other', 'content']
{BASE_RETURN_FIELDS}
"""

TEMPLATE_SEARCH = f"""
CALL db.index.fulltext.queryNodes($index_name, $query, {{limit: $limit}})
YIELD node, score
WHERE node:Searchable
  AND ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
  AND coalesce(node.retrieval_group, '') IN ['template', 'other', 'content', 'syntax']
RETURN
  node.uid AS uid,
  node.display_name AS name,
  node.kind AS kind,
  coalesce(node.retrieval_group, 'other') AS retrieval_group,
  coalesce(node.is_noncanonical_kind, false) AS is_noncanonical_kind,
  trim(coalesce(node.desc_text, '') + '\n' + coalesce(node.purpose_text, '')) AS description,
  trim(coalesce(node.template_text, '') + '\n' + coalesce(node.raw_example_text, '') + '\n' + coalesce(node.evidence_text, '')) AS evidence,
  coalesce(node.source_section, '') AS source_section,
  coalesce(node.source_section_uid, '') AS source_section_uid,
  coalesce(node.source_chunk_uid, '') AS source_chunk_uid,
  coalesce(node.path_text, '') AS path_text,
  coalesce(node.title_text, '') AS title_text,
  score
ORDER BY score DESC
"""

TROUBLESHOOT_SEARCH = f"""
CALL db.index.fulltext.queryNodes($index_name, $query, {{limit: $limit}})
YIELD node, score
WHERE node:Searchable
  AND ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
{BASE_RETURN_FIELDS}
"""

BATCH_UID_LOOKUP = """
UNWIND $uids AS uid
MATCH (s:KGNode {uid: uid})
WHERE ($use_namespace_filter = false OR coalesce(s.graph_namespace, '') = $graph_namespace)
RETURN
  uid AS lookup_key,
  s.uid AS source_uid,
  coalesce(s.display_name, s.name, s.title, s.uid) AS source_name,
  coalesce(s.kind, head(labels(s))) AS source_kind
"""

BATCH_SOURCE_TEXT_LOOKUP = """
UNWIND $source_names AS source_name
MATCH (s:KGNode)
WHERE s:Structure
  AND ($use_namespace_filter = false OR coalesce(s.graph_namespace, '') = $graph_namespace)
  AND source_name <> ''
  AND (
    coalesce(s.display_name, '') = source_name
    OR coalesce(s.name, '') = source_name
    OR coalesce(s.path_text, '') = source_name
  )
RETURN
  source_name AS lookup_key,
  s.uid AS source_uid,
  coalesce(s.display_name, s.name, s.title, s.uid) AS source_name_resolved,
  coalesce(s.kind, head(labels(s))) AS source_kind
"""

BATCH_SEARCHABLE_BY_SOURCE_UIDS = """
UNWIND $source_uids AS source_uid
CALL (source_uid) {
  MATCH (node:Searchable {source_section_uid: source_uid})
  RETURN node
  UNION
  MATCH (node:Searchable {source_chunk_uid: source_uid})
  RETURN node
}
WITH DISTINCT source_uid, node
WHERE ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
WITH source_uid,
     node,
     toLower(
       coalesce(node.display_name, node.name, '') + ' ' +
       coalesce(node.desc_text, '') + ' ' +
       coalesce(node.evidence_text, '') + ' ' +
       coalesce(node.path_text, '')
     ) AS searchable_text
WITH source_uid,
     node,
     reduce(
       overlap = 0,
       term IN $query_terms |
       overlap + CASE WHEN searchable_text CONTAINS term THEN 1 ELSE 0 END
     ) AS query_term_overlap,
     CASE
       WHEN coalesce(node.retrieval_group, 'other') = $preferred_group THEN 1
       ELSE 0
     END AS preferred_group_match
ORDER BY source_uid,
         preferred_group_match DESC,
         query_term_overlap DESC,
         coalesce(node.display_name, node.name, node.uid)
RETURN
  source_uid AS lookup_key,
  collect({
    uid: node.uid,
    name: coalesce(node.display_name, node.name, node.uid),
    kind: coalesce(node.kind, head(labels(node))),
    retrieval_group: coalesce(node.retrieval_group, 'other'),
    is_noncanonical_kind: coalesce(node.is_noncanonical_kind, false),
    description: coalesce(node.desc_text, ''),
    evidence: coalesce(node.evidence_text, ''),
    source_section: coalesce(node.source_section, ''),
    source_section_uid: coalesce(node.source_section_uid, ''),
    source_chunk_uid: coalesce(node.source_chunk_uid, ''),
    path_text: coalesce(node.path_text, ''),
    title_text: coalesce(node.title_text, ''),
    score: 0.0
  })[..$per_source_limit] AS items
"""

BATCH_SEARCHABLE_DETAIL_LOOKUP = """
UNWIND $uids AS uid
MATCH (node:KGNode {uid: uid})
WHERE node:Searchable
  AND ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
RETURN
  uid AS lookup_key,
  node.uid AS uid,
  coalesce(node.display_name, node.name, node.uid) AS name,
  coalesce(node.kind, head(labels(node))) AS kind,
  coalesce(node.retrieval_group, 'other') AS retrieval_group,
  coalesce(node.is_noncanonical_kind, false) AS is_noncanonical_kind,
  coalesce(node.desc_text, '') AS description,
  coalesce(node.evidence_text, '') AS evidence,
  coalesce(node.source_section, '') AS source_section,
  coalesce(node.source_section_uid, '') AS source_section_uid,
  coalesce(node.source_chunk_uid, '') AS source_chunk_uid,
  coalesce(node.path_text, '') AS path_text,
  coalesce(node.title_text, '') AS title_text,
  0.0 AS score
"""

BATCH_SOURCE_SNIPPET_LOOKUP = """
UNWIND $uids AS uid
MATCH (s:KGNode {uid: uid})
WHERE ($use_namespace_filter = false OR coalesce(s.graph_namespace, '') = $graph_namespace)
RETURN
  uid AS lookup_key,
  s.uid AS source_uid,
  coalesce(s.display_name, s.name, s.title, s.uid) AS source_name,
  coalesce(s.kind, head(labels(s))) AS source_kind,
  coalesce(s.title_text, '') AS title,
  coalesce(s.path_text, '') AS path_text,
  trim(
    coalesce(s.preview_text, '') + '\n' +
    coalesce(s.evidence_text, '') + '\n' +
    coalesce(s.desc_text, '') + '\n' +
    coalesce(s.template_text, '') + '\n' +
    coalesce(s.raw_example_text, '')
  ) AS snippet_text
"""


SAME_SECTION_INPUT_EXAMPLE_LOOKUP = """
UNWIND range(0, size($section_uids) - 1) AS section_order
WITH section_order, $section_uids[section_order] AS section_uid
MATCH (node:Searchable {source_section_uid: section_uid})
WHERE ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
  AND node.kind IN ['ExampleTemplate', 'SyntaxPattern']
OPTIONAL MATCH (node)-[relationship]-(component:KGNode)
WITH section_order,
     node,
     count(DISTINCT CASE
       WHEN type(relationship) STARTS WITH 'USES_' THEN relationship
     END) AS input_component_count,
     count(DISTINCT CASE
       WHEN type(relationship) STARTS WITH 'USES_' THEN type(relationship)
     END) AS input_component_kind_count,
     count(DISTINCT CASE
       WHEN type(relationship) = 'BELONGS_TO_BLOCK' AND component.kind = 'SyntaxBlock'
       THEN relationship
     END) AS enclosing_block_count,
     [name IN collect(DISTINCT CASE
       WHEN type(relationship) STARTS WITH 'USES_'
         OR type(relationship) IN ['HAS_VARIABLE', 'BELONGS_TO_BLOCK']
       THEN coalesce(component.display_name, component.name, component.uid)
     END) WHERE name IS NOT NULL] AS input_component_names,
     CASE
       WHEN trim(coalesce(node.raw_example_text, '')) <> '' THEN node.raw_example_text
       WHEN trim(coalesce(node.template_text, '')) <> '' THEN node.template_text
       ELSE coalesce(node.evidence_text, '')
     END AS example_text
WHERE (
    (
      node.kind = 'ExampleTemplate'
      AND size(split(example_text, '\n')) >= 3
      AND (
        trim(coalesce(node.raw_example_text, '')) <> ''
        OR trim(coalesce(node.template_text, '')) <> ''
        OR trim(coalesce(toString(node.command), '')) <> ''
        OR trim(coalesce(toString(node.parameters), '')) <> ''
      )
    )
    OR (
      node.kind = 'SyntaxPattern'
      AND (enclosing_block_count > 0 OR input_component_kind_count >= 2)
    )
  )
  AND trim(example_text) <> ''
  AND size(example_text) <= 1800
RETURN
  node.uid AS uid,
  coalesce(node.display_name, node.name, node.uid) AS name,
  node.kind AS kind,
  coalesce(node.retrieval_group, 'syntax') AS retrieval_group,
  coalesce(node.is_noncanonical_kind, false) AS is_noncanonical_kind,
  coalesce(node.desc_text, '') AS description,
  example_text AS evidence,
  coalesce(node.source_section, '') AS source_section,
  coalesce(node.source_section_uid, '') AS source_section_uid,
  coalesce(node.source_chunk_uid, '') AS source_chunk_uid,
  coalesce(node.path_text, '') AS path_text,
  coalesce(node.title_text, '') AS title_text,
  input_component_count,
  input_component_kind_count,
  enclosing_block_count,
  input_component_names,
  section_order,
  true AS same_section_input_example,
  0.0 AS score
ORDER BY section_order,
         CASE WHEN coalesce(node.display_name, node.name, node.uid) IN $anchor_names
              THEN 0 ELSE 1 END,
         enclosing_block_count DESC,
         input_component_kind_count DESC,
         input_component_count DESC,
         CASE WHEN node.kind = 'ExampleTemplate' THEN 1 ELSE 0 END DESC,
         size(example_text) DESC,
         name
LIMIT $limit
"""


SAME_SECTION_SYNTAX_COMPONENT_LOOKUP = """
UNWIND range(0, size($section_uids) - 1) AS section_order
WITH section_order, $section_uids[section_order] AS section_uid
MATCH (node:Searchable {source_section_uid: section_uid})
WHERE ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
  AND node.kind IN [
    'UseCase', 'WorkflowStep', 'SyntaxBlock', 'SyntaxCommand', 'SyntaxKeyword',
    'SyntaxOption', 'SyntaxParameter', 'SyntaxPattern', 'TemplateVariable'
  ]
  AND trim(coalesce(node.evidence_text, '')) <> ''
RETURN
  node.uid AS uid,
  coalesce(node.display_name, node.name, node.uid) AS name,
  node.kind AS kind,
  coalesce(node.retrieval_group, 'syntax') AS retrieval_group,
  coalesce(node.is_noncanonical_kind, false) AS is_noncanonical_kind,
  coalesce(node.desc_text, '') AS description,
  coalesce(node.evidence_text, '') AS evidence,
  coalesce(node.source_section, '') AS source_section,
  coalesce(node.source_section_uid, '') AS source_section_uid,
  coalesce(node.source_chunk_uid, '') AS source_chunk_uid,
  coalesce(node.path_text, '') AS path_text,
  coalesce(node.title_text, '') AS title_text,
  coalesce(node.block, '') AS block_name,
  coalesce(node.scope, '') AS scope_name,
  section_order,
  0.0 AS score
ORDER BY section_order,
         CASE node.kind
           WHEN 'UseCase' THEN 0
           WHEN 'SyntaxBlock' THEN 1
           WHEN 'SyntaxCommand' THEN 2
           WHEN 'SyntaxKeyword' THEN 3
           WHEN 'SyntaxOption' THEN 4
           WHEN 'SyntaxParameter' THEN 5
           WHEN 'TemplateVariable' THEN 6
           WHEN 'SyntaxPattern' THEN 7
           ELSE 8
         END,
         CASE WHEN trim(coalesce(node.block, '')) <> '' THEN 0 ELSE 1 END,
         CASE WHEN trim(coalesce(node.scope, '')) <> '' THEN 0 ELSE 1 END,
         size(coalesce(node.evidence_text, '')) DESC,
         coalesce(node.display_name, node.name, node.uid)
LIMIT $limit
"""


VERSION_EVIDENCE_FIELDS = (
    "available_since",
    "introduced_in",
    "supported_since",
    "minimum_version",
    "since",
    "since_version",
    "starting_version",
    "version_introduced",
    "introduced_in_version",
    "deprecated_since",
    "version_scope",
    "version_note",
    "compatibility_note",
)


VERSION_CONTEXT_SEARCH = """
CALL db.index.fulltext.queryNodes($index_name, $query, {limit: $candidate_limit})
YIELD node, score
WHERE node:Searchable
  AND ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
WITH node, score,
     [field IN $version_fields
      WHERE node[field] IS NOT NULL AND trim(toString(node[field])) <> '' |
      {field: field, value: toString(node[field])}] AS version_fields
WHERE size(version_fields) > 0
   OR toLower(coalesce(node.evidence_text, '')) CONTAINS 'since orca'
   OR toLower(coalesce(node.evidence_text, '')) CONTAINS 'starting from orca'
OPTIONAL MATCH (chunk:KGNode {uid: node.source_chunk_uid})
RETURN
  node.uid AS uid,
  coalesce(node.display_name, node.name, node.uid) AS name,
  coalesce(node.kind, head(labels(node))) AS kind,
  coalesce(node.retrieval_group, 'content') AS retrieval_group,
  coalesce(node.is_noncanonical_kind, false) AS is_noncanonical_kind,
  coalesce(node.desc_text, '') AS description,
  coalesce(node.evidence_text, '') AS evidence,
  coalesce(node.source_section, '') AS source_section,
  coalesce(node.source_section_uid, '') AS source_section_uid,
  coalesce(node.source_chunk_uid, '') AS source_chunk_uid,
  coalesce(node.path_text, '') AS path_text,
  coalesce(chunk.title_text, chunk.title, '') AS source_document,
  version_fields,
  score,
  CASE WHEN any(item IN version_fields
                WHERE toLower(coalesce(node.evidence_text, '')) CONTAINS toLower(item.value))
       THEN true ELSE false END AS evidence_contains_version
ORDER BY score DESC,
         evidence_contains_version DESC,
         size(coalesce(node.evidence_text, '')) DESC
LIMIT $limit
"""


MANUAL_SOURCE_VERSION_LOOKUP = """
UNWIND $uids AS uid
MATCH (source:KGNode {uid: uid})
WHERE ($use_namespace_filter = false OR coalesce(source.graph_namespace, '') = $graph_namespace)
WITH DISTINCT trim(coalesce(source.title_text, source.title, '')) AS source_version
WHERE source_version <> ''
RETURN source_version
ORDER BY source_version
"""

SEMANTIC_NEIGHBOR_LOOKUP = """
UNWIND $uids AS uid
MATCH (node:KGNode {uid: uid})-[r]-(nbr:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
  AND ($use_namespace_filter = false OR coalesce(nbr.graph_namespace, '') = $graph_namespace)
  AND nbr.uid <> node.uid
WITH uid, r, nbr
ORDER BY
  coalesce(r.is_cross_section_bridge, false) DESC,
  CASE WHEN coalesce(r.via, '') IN ['global_relation_judge', 'local_relation_judge'] THEN 1 ELSE 0 END DESC,
  CASE WHEN type(r) IN """ + _list_literal(EVIDENCE_REL_TYPES) + """ THEN 0 ELSE 1 END DESC,
  coalesce(nbr.display_name, nbr.name, nbr.uid)
RETURN
  uid,
  collect(DISTINCT {
    rel: type(r),
    uid: nbr.uid,
    name: coalesce(nbr.display_name, nbr.name, nbr.uid),
    kind: coalesce(nbr.kind, head(labels(nbr))),
    retrieval_group: coalesce(nbr.retrieval_group, 'other'),
    is_noncanonical_kind: coalesce(nbr.is_noncanonical_kind, false),
    direction: 'undirected',
    section_scope: coalesce(r.section_scope, ''),
    is_cross_section_bridge: coalesce(r.is_cross_section_bridge, false),
    via: coalesce(r.via, ''),
    reason: coalesce(r.reason, ''),
    similarity: coalesce(r.similarity, 0.0),
    source_section_uid: coalesce(nbr.source_section_uid, ''),
    source_chunk_uid: coalesce(nbr.source_chunk_uid, '')
  })[0..$limit] AS neighbors
"""

EVIDENCE_NEIGHBOR_LOOKUP = f"""
UNWIND $uids AS uid
MATCH (node:KGNode {{uid: uid}})-[r]-(nbr:KGNode)
WHERE ($use_namespace_filter = false OR coalesce(node.graph_namespace, '') = $graph_namespace)
  AND ($use_namespace_filter = false OR coalesce(nbr.graph_namespace, '') = $graph_namespace)
  AND (
    type(r) IN {_list_literal(EVIDENCE_REL_TYPES)}
    OR coalesce(nbr.kind, head(labels(nbr))) IN {_list_literal(STRUCTURE_KINDS)}
    OR coalesce(r.section_scope, '') = 'structural'
  )
WITH uid, r, nbr
ORDER BY coalesce(nbr.kind, head(labels(nbr))), coalesce(nbr.display_name, nbr.name, nbr.uid)
RETURN
  uid,
  collect(DISTINCT {{
    rel: type(r),
    uid: nbr.uid,
    name: coalesce(nbr.display_name, nbr.name, nbr.uid),
    kind: coalesce(nbr.kind, head(labels(nbr))),
    retrieval_group: coalesce(nbr.retrieval_group, 'other'),
    is_noncanonical_kind: coalesce(nbr.is_noncanonical_kind, false),
    direction: 'undirected',
    section_scope: coalesce(r.section_scope, ''),
    is_cross_section_bridge: coalesce(r.is_cross_section_bridge, false),
    via: coalesce(r.via, ''),
    reason: coalesce(r.reason, ''),
    similarity: coalesce(r.similarity, 0.0),
    source_section_uid: coalesce(nbr.source_section_uid, ''),
    source_chunk_uid: coalesce(nbr.source_chunk_uid, '')
  }})[0..$limit] AS neighbors
"""

ROUTE_TO_QUERY = {
    "navigation": STRUCTURE_SEARCH,
    "content": ENTITY_SEARCH,
    "syntax": SYNTAX_SEARCH,
    "template": TEMPLATE_SEARCH,
    "troubleshooting": TROUBLESHOOT_SEARCH,
}

ROUTE_TO_INDEX = {
    "navigation": "kg_structure_ft",
    "content": "kg_entity_ft",
    "syntax": "kg_syntax_ft",
    "template": "kg_template_ft",
    "troubleshooting": "kg_entity_ft",
}
