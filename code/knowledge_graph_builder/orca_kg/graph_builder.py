from __future__ import annotations

from orca_kg.extractors.base import ExtractionContext
from orca_kg.loader import SimpleDocument
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph
from orca_kg.utils import compact_text, stable_uid


class GraphStructureBuilder:
    def __init__(self, graph_namespace: str = "", graph_build_id: str = "") -> None:
        self.graph_namespace = graph_namespace
        self.graph_build_id = graph_build_id

    def build_structure(
        self,
        docs: list[SimpleDocument],
    ) -> tuple[KnowledgeGraph, list[tuple[SimpleDocument, ExtractionContext]]]:
        graph = KnowledgeGraph(graph_namespace=self.graph_namespace, graph_build_id=self.graph_build_id)
        contexts: list[tuple[SimpleDocument, ExtractionContext]] = []

        manual_name = "Orca Manual"
        manual_uid = stable_uid("manual", manual_name)
        graph.add_node(
            GraphNode(
                uid=manual_uid,
                kind="Manual",
                name=manual_name,
                properties={"description": "Auto-built manual graph root"},
                families={"content"},
            )
        )

        for idx, doc in enumerate(docs):
            metadata = doc.metadata or {}
            title = metadata.get("title") or f"Document {idx + 1}"
            chapter_name = metadata.get("header_1") or "Uncategorized"
            section_parts = [
                chapter_name,
                metadata.get("header_2", ""),
                metadata.get("header_3", ""),
                title,
            ]
            section_name = " / ".join([x for x in section_parts if x]).strip() or title
            hierarchy_path = " > ".join([x for x in section_parts if x]).strip() or title

            chapter_uid = stable_uid("chapter", chapter_name.lower())
            section_uid = stable_uid("section", hierarchy_path.lower())
            chunk_uid = stable_uid("chunk", idx, hierarchy_path, compact_text(doc.page_content, 100))

            graph.add_node(
                GraphNode(
                    uid=chapter_uid,
                    kind="Chapter",
                    name=chapter_name,
                    properties={"chapter_name": chapter_name},
                    families={"content"},
                )
            )
            graph.add_node(
                GraphNode(
                    uid=section_uid,
                    kind="Section",
                    name=section_name,
                    properties={
                        "title": title,
                        "hierarchy_path": hierarchy_path,
                        "header_1": metadata.get("header_1", ""),
                        "header_2": metadata.get("header_2", ""),
                        "header_3": metadata.get("header_3", ""),
                    },
                    families={"content"},
                )
            )
            graph.add_node(
                GraphNode(
                    uid=chunk_uid,
                    kind="Chunk",
                    name=f"Chunk {idx + 1}",
                    properties={
                        "title": title,
                        "preview": compact_text(doc.page_content, 240),
                        "doc_index": idx,
                    },
                    families={"content"},
                )
            )

            graph.add_relation(GraphRelation(manual_uid, chapter_uid, "HAS_CHAPTER"))
            graph.add_relation(GraphRelation(chapter_uid, section_uid, "HAS_SECTION"))
            graph.add_relation(GraphRelation(section_uid, chunk_uid, "HAS_CHUNK"))
            graph.add_relation(GraphRelation(chunk_uid, section_uid, "PART_OF"))

            context = ExtractionContext(
                manual_uid=manual_uid,
                chapter_uid=chapter_uid,
                section_uid=section_uid,
                chunk_uid=chunk_uid,
                doc_index=idx,
                hierarchy_path=hierarchy_path,
                title=title,
                chapter_name=chapter_name,
                section_name=section_name,
            )
            contexts.append((doc, context))

        return graph, contexts
