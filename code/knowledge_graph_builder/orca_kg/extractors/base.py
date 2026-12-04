from __future__ import annotations


from dataclasses import dataclass, field
from typing import Any

from orca_kg.loader import SimpleDocument
from orca_kg.schemas import KnowledgeGraph


@dataclass
class ExtractionContext:
    manual_uid: str
    chapter_uid: str
    section_uid: str
    chunk_uid: str
    doc_index: int
    hierarchy_path: str
    title: str
    chapter_name: str
    section_name: str
    section_profile: dict[str, Any] = field(default_factory=dict)


class BaseExtractor:
    family: str = "base"

    def extract(
        self,
        doc: SimpleDocument,
        context: ExtractionContext,
        graph: KnowledgeGraph,
    ) -> None:
        raise NotImplementedError
