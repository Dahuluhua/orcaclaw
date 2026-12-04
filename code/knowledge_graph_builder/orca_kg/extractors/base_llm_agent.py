from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Callable

from orca_kg.extractors.base import ExtractionContext
from orca_kg.extractors.graph_adapter import to_subgraph
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.llm_schemas import AgentExtractionOutput
from orca_kg.loader import SimpleDocument
from orca_kg.schemas import KnowledgeGraph
from orca_kg.section_profile import compact_block_text_for_llm, parse_blocks, profile_summary_for_prompt
from orca_kg.utils import compact_text


class BaseLLMGraphAgent:
    prompt_name: str = ""
    agent_name: str = ""

    def __init__(self, llm_client: OpenAILLMClient) -> None:
        self.llm_client = llm_client
        self.software_name = getattr(llm_client, "software_name", "")
        self.prompt_profile = getattr(llm_client, "prompt_profile", "")

    def _segment_text(self, text: str, context: ExtractionContext | None = None) -> list[str]:
        text = text or ""
        profile = getattr(context, "section_profile", {}) or {}
        adaptive = profile.get("adaptive") or {}
        max_chars = max(2000, int(self.llm_client.max_chars or 8000))
        raw_blocks = profile.get("blocks") or parse_blocks(text)
        if not raw_blocks:
            raw_blocks = [{"type": "paragraph", "text": text, "raw_len": len(text), "semantic_len": len(text)}]
        target = max(
            2400,
            min(int(adaptive.get("segment_target_chars", getattr(self.llm_client, "section_segment_target_chars", int(max_chars * 0.85))) or int(max_chars * 0.85)), max_chars - 300),
        )
        overlap = min(max_chars // 2, max(300, int(adaptive.get("segment_overlap_chars", getattr(self.llm_client, "section_segment_overlap_chars", 800)) or 800)))

        prepared: list[str] = []
        for block in raw_blocks:
            bt = compact_block_text_for_llm(block).strip()
            if not bt:
                continue
            prepared.append(bt)

        if not prepared:
            return [compact_text(text, max_chars)] if text.strip() else [""]
        if len("\n\n".join(prepared)) <= max_chars:
            return ["\n\n".join(prepared)]

        segments: list[str] = []
        current = ""
        for block_text in prepared:
            sep = "\n\n" if current else ""
            if current and len(current) + len(sep) + len(block_text) > target:
                segments.append(current)
                tail = current[-overlap:] if overlap > 0 else ""
                current = (tail + ("\n\n" if tail else "") + block_text).strip()
                if len(current) > max_chars:
                    start = 0
                    while start < len(current):
                        end = min(len(current), start + target)
                        chunk = current[start:end].strip()
                        if chunk:
                            segments.append(chunk)
                        if end >= len(current):
                            current = ""
                            break
                        start = max(0, end - overlap)
            else:
                current = current + sep + block_text
        if current:
            segments.append(current)
        return [s for s in segments if s.strip()]

    def _extract_segment(
        self,
        segment: str,
        segment_index: int,
        segment_count: int,
        context: ExtractionContext,
        progress_hook: Callable[[str, dict], None] | None = None,
    ) -> KnowledgeGraph:
        payload = {
            "title": context.title,
            "chapter_name": context.chapter_name,
            "section_name": context.section_name,
            "text": segment,
            "software_name": self.software_name,
            "prompt_profile": self.prompt_profile,
            "segment_index": segment_index,
            "segment_count": segment_count,
            "segment_note": compact_text(segment, 140),
            "section_profile": profile_summary_for_prompt(getattr(context, "section_profile", {}) or {}),
            "agent_name": self.agent_name,
        }
        if progress_hook is not None:
            progress_hook("segment_start", {"segment_index": segment_index, "segment_count": segment_count})
        result = self.llm_client.complete_structured(self.prompt_name, payload, AgentExtractionOutput)
        subgraph = KnowledgeGraph()
        if result:
            subgraph.merge_graph(to_subgraph(result, context, self.agent_name))
        if progress_hook is not None:
            progress_hook(
                "segment_done",
                {
                    "segment_index": segment_index,
                    "segment_count": segment_count,
                    "nodes": len(subgraph.nodes),
                    "relations": len(subgraph.relations),
                },
            )
        return subgraph

    def extract_to_graph(
        self,
        doc: SimpleDocument,
        context: ExtractionContext,
        progress_hook: Callable[[str, dict], None] | None = None,
    ) -> KnowledgeGraph:
        text = doc.page_content or ""
        segments = self._segment_text(text, context=context)
        if progress_hook is not None:
            progress_hook("segment_plan", {"segment_count": len(segments), "text_length": len(text)})
        if len(segments) == 1:
            return self._extract_segment(segments[0], 1, 1, context, progress_hook=progress_hook)

        use_parallel = bool(getattr(self.llm_client, "enable_section_segment_parallel", True)) and len(segments) >= int(
            getattr(self.llm_client, "section_segment_parallel_min_segments", 2) or 2
        )
        max_workers = max(1, min(int(getattr(self.llm_client, "section_segment_max_workers", 2) or 2), len(segments)))
        if progress_hook is not None and use_parallel:
            progress_hook("section_parallel_start", {"segment_count": len(segments), "workers": max_workers})

        segment_graphs: list[KnowledgeGraph | None] = [None] * len(segments)
        if use_parallel and max_workers > 1:
            errors: list[tuple[int, Exception]] = []
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                future_map = {
                    executor.submit(self._extract_segment, segment, idx + 1, len(segments), context, progress_hook): idx
                    for idx, segment in enumerate(segments)
                }
                for future in as_completed(future_map):
                    idx = future_map[future]
                    try:
                        segment_graphs[idx] = future.result()
                    except Exception as exc:
                        if progress_hook is not None:
                            progress_hook(
                                "segment_error",
                                {"segment_index": idx + 1, "segment_count": len(segments), "error": str(exc)},
                            )
                        errors.append((idx + 1, exc))
            if errors:
                first_idx, first_exc = sorted(errors, key=lambda x: x[0])[0]
                raise RuntimeError(f"segment {first_idx}/{len(segments)} failed: {first_exc}") from first_exc
        else:
            for idx, segment in enumerate(segments, start=1):
                try:
                    segment_graphs[idx - 1] = self._extract_segment(segment, idx, len(segments), context, progress_hook=progress_hook)
                except Exception as exc:
                    if progress_hook is not None:
                        progress_hook("segment_error", {"segment_index": idx, "segment_count": len(segments), "error": str(exc)})
                    raise

        if progress_hook is not None:
            progress_hook("segment_merge_start", {"segment_count": len(segments)})
        merged = KnowledgeGraph()
        failed_segments = 0
        for graph_part in segment_graphs:
            if graph_part is None:
                failed_segments += 1
                continue
            merged.merge_graph(graph_part)
        if progress_hook is not None:
            progress_hook(
                "segment_merge_done",
                {
                    "segment_count": len(segments),
                    "nodes": len(merged.nodes),
                    "relations": len(merged.relations),
                    "failed_segments": failed_segments,
                },
            )
        return merged
