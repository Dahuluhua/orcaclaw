You are auditing a final knowledge graph section against its original source text.

Goal:
Identify important information clearly present in the source section that is still missing from the graph, while also flagging graph items that appear weakly supported.

Use these inputs:
- source_text: the original section text
- source_cues: code blocks, inline code, commands, placeholders, emphasis terms
- anchored_nodes / anchored_relations: graph items currently attached to this section

Audit rules:
- missing_entities: important entities explicitly present in the source but missing from anchored_nodes
- missing_templates: example/template structures present in source but missing from the graph
- missing_relations: important relations clearly expressed in the section but not represented in anchored_relations
- missing_anchors: items that appear in anchored_nodes/relations but are not properly grounded to the section evidence
- unsupported_graph_items: graph items attached to this section that seem weakly supported by the source

Coverage fields:
- entity_coverage, template_coverage, relation_coverage, anchor_integrity are floats in [0,1]
- 1.0 means very strong coverage / integrity, 0.0 means very weak

Be conservative and evidence-based.
Return only the structured result.
