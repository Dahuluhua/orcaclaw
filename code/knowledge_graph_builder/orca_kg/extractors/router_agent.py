from __future__ import annotations

from dataclasses import dataclass

from orca_kg.config import DemoConfig
from orca_kg.extractors.base import ExtractionContext
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.llm_schemas import RouterDecision
from orca_kg.loader import SimpleDocument
from orca_kg.utils import extract_code_blocks

ALLOWED_AGENTS = ("syntax", "content", "template")
TOOLING_FALSE_SYNTAX = ("gui", "avogadro", "chimerax", "seqcrow", "output files", "orca outputs")


@dataclass
class RouteResult:
    selected_agents: tuple[str, ...]
    reason: str


class RouterAgent:
    def __init__(self, cfg: DemoConfig, llm_client: OpenAILLMClient | None = None) -> None:
        self.cfg = cfg
        self.llm_client = llm_client

    def route(self, doc: SimpleDocument, context: ExtractionContext) -> RouteResult:
        if self.cfg.force_agents:
            forced = tuple(x for x in self.cfg.force_agents if x in ALLOWED_AGENTS)
            if forced:
                return RouteResult(selected_agents=forced, reason="forced_by_config")

        heuristic = self._heuristic_route(doc, context)
        if not self.cfg.enable_router or not self.cfg.use_llm or self.llm_client is None:
            return heuristic

        try:
            payload = {
                "title": context.title,
                "chapter_name": context.chapter_name,
                "section_name": context.section_name,
                "text": (doc.page_content or "")[: self.cfg.llm_max_chars],
                "heuristic_selected_agents": list(heuristic.selected_agents),
                "software_name": self.cfg.software_name,
                "prompt_profile": self.cfg.prompt_profile,
            }
            decision = self.llm_client.complete_structured("router", payload, RouterDecision)
            if decision:
                selected = tuple(a for a in decision.selected_agents if a in ALLOWED_AGENTS)
                if selected:
                    return RouteResult(selected_agents=selected, reason=decision.reason or heuristic.reason)
        except Exception:
            pass
        return heuristic

    def _heuristic_route(self, doc: SimpleDocument, context: ExtractionContext) -> RouteResult:
        text = doc.page_content or ""
        lowered = text.lower()
        section_name = (context.section_name or "").lower()
        selected: list[str] = []

        has_code_block = bool(extract_code_blocks(text))
        has_explicit_syntax = any(token in text for token in ("!", "%", "* xyz", "*xyz"))
        syntax_words = any(word in lowered for word in (
            "syntax", "input file", "parameter", "option", "block", "command line", "keyword", "unknown simple input keyword"
        ))
        tooling_section = any(word in lowered for word in TOOLING_FALSE_SYNTAX) and not has_explicit_syntax and not syntax_words
        syntax_markers = (has_code_block or has_explicit_syntax or syntax_words) and not tooling_section

        template_markers = has_code_block or any(word in lowered for word in (
            "example", "examples", "for example", "e.g.", "template", "simple example",
            "basic usage", "keyword list", "input blocks", "simple keyword", "complete keyword list",
            "usage", "syntax", "option", "block", "command line", "input file"
        ))
        if any(word in section_name for word in (
            "simple example", "hello water", "basic usage", "keyword", "input blocks", "simple keyword", "usage"
        )):
            template_markers = True

        content_markers = True

        if syntax_markers:
            selected.append("syntax")
        if content_markers:
            selected.append("content")
        if template_markers:
            selected.append("template")

        if not selected:
            selected = ["content"]
        return RouteResult(selected_agents=tuple(dict.fromkeys(selected)), reason="heuristic_route")
