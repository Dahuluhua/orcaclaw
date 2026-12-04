from __future__ import annotations

import re
from typing import Iterable

from orca_kg.extractors.base import BaseExtractor, ExtractionContext
from orca_kg.loader import SimpleDocument
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph
from orca_kg.section_profile import parse_blocks
from orca_kg.utils import (
    extract_emphasis_terms,
    extract_inline_code,
    normalize_name,
    stable_uid,
    tokenize_concepts,
)

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+|\n+")
_ENV_RE = re.compile(r"\b[A-Z][A-Z0-9_]{2,}\b")
_FILE_RE = re.compile(r"\b[\w./-]+\.(?:inp|out|gbw|xyz|tmp|txt|dat|log|cfg|json|yaml|yml|exe)\b", re.IGNORECASE)
_BULLET_RE = re.compile(r"^(?:[-*+]\s+|\d+[.)]\s+)")

PROBLEM_CUES = ("error", "errors", "warning", "warnings", "problem", "problems", "fail", "fails", "failed", "failure", "cannot", "unable", "does not", "did not", "incompatible")
SOLUTION_CUES = ("fix", "fixed", "solve", "solved", "solution", "workaround", "resolved", "remedy")
RECOMMEND_CUES = ("recommend", "recommended", "best", "should", "should not", "must", "advisable", "prefer", "better to")
USECASE_CUES = ("for ", "useful for", "in order to", "when ", "if you want", "suitable for", "used for")
STEP_CUES = ("first", "then", "next", "finally", "run ", "set ", "create ", "check ", "use ", "add ", "copy ", "restart")
PROGRAM_HINTS = {"orca", "mpirun", "orca_plot", "otool_xtb", "xtb", "avogadro", "chimerax", "seqcrow"}
MODULE_HINTS = {"module", "interface", "driver", "solver", "engine", "gui"}
PLATFORM_HINTS = {"linux", "windows", "macos", "unix", "wsl"}


def _split_units(text: str) -> list[str]:
    raw = [s.strip() for s in _SENTENCE_SPLIT_RE.split(text or "") if s.strip()]
    units: list[str] = []
    for s in raw:
        if len(s) >= 6:
            units.append(s)
    return units


def _contains_any(text: str, cues: Iterable[str]) -> bool:
    lower = text.lower()
    return any(c in lower for c in cues)


def _clean_name(value: str, max_len: int = 96) -> str:
    value = normalize_name(value)
    if len(value) <= max_len:
        return value
    return value[: max_len - 3].rstrip() + '...'


class ContentExtractor(BaseExtractor):
    family = "content"

    def extract(
        self,
        doc: SimpleDocument,
        context: ExtractionContext,
        graph: KnowledgeGraph,
    ) -> None:
        text = doc.page_content or ""
        metadata = doc.metadata or {}
        profile = getattr(context, "section_profile", {}) or {}
        blocks = profile.get("blocks") or parse_blocks(text)
        title_terms = [metadata.get("title", ""), metadata.get("header_1", ""), metadata.get("header_2", ""), metadata.get("header_3", "")]

        concept_terms = []
        concept_terms.extend([normalize_name(x) for x in title_terms if normalize_name(x)])
        concept_terms.extend(extract_emphasis_terms(text))
        concept_terms.extend([x for x in extract_inline_code(text) if len(x) <= 50])
        concept_terms.extend(tokenize_concepts(text))

        seen_terms = set()
        filtered_terms: list[str] = []
        for term in concept_terms:
            clean = normalize_name(term)
            if len(clean) < 2:
                continue
            key = clean.lower()
            if key in seen_terms:
                continue
            seen_terms.add(key)
            filtered_terms.append(clean)

        for concept in filtered_terms[:18]:
            self._add_node(graph, context, kind="Concept", name=concept, evidence=concept, block_origin="surface")
            self._link_section(graph, context, kind="Concept", name=concept)

        units = []
        for block in blocks:
            btype = block.get("type")
            if btype in {"markdown_table", "pseudo_table"}:
                # Tables are treated conservatively: keep header semantics and representative rows.
                header = ' | '.join((block.get('header') or [])[:6]).strip()
                if header:
                    units.append(header)
                for row in (block.get('rows') or [])[1: min(6, 1 + len(block.get('rows') or []))]:
                    row_txt = ' | '.join(row[:6]).strip()
                    if row_txt:
                        units.append(row_txt)
                continue
            units.extend(_split_units(block.get("text", "")))

        problems: list[str] = []
        solutions: list[str] = []
        recs: list[str] = []
        steps: list[str] = []
        use_cases: list[str] = []

        for sent in units:
            lower = sent.lower()
            if _contains_any(lower, PROBLEM_CUES):
                problems.append(_clean_name(sent))
            if _contains_any(lower, SOLUTION_CUES):
                solutions.append(_clean_name(sent))
            if _contains_any(lower, RECOMMEND_CUES):
                recs.append(_clean_name(sent))
            if _contains_any(lower, USECASE_CUES) and len(sent.split()) >= 4:
                use_cases.append(_clean_name(sent))
            if _BULLET_RE.match(sent) or _contains_any(lower, STEP_CUES):
                if len(sent.split()) >= 3:
                    steps.append(_clean_name(sent))

        def _dedupe(seq: list[str], limit: int) -> list[str]:
            out = []
            seen = set()
            for item in seq:
                key = item.lower()
                if key in seen:
                    continue
                seen.add(key)
                out.append(item)
                if len(out) >= limit:
                    break
            return out

        problems = _dedupe(problems, 12)
        solutions = _dedupe(solutions, 12)
        recs = _dedupe(recs, 12)
        steps = _dedupe(steps, 14)
        use_cases = _dedupe(use_cases, 12)

        for name in problems:
            self._add_node(graph, context, kind="Problem", name=name, evidence=name, block_origin="paragraph")
            self._link_section(graph, context, kind="Problem", name=name)
        for name in solutions:
            self._add_node(graph, context, kind="Solution", name=name, evidence=name, block_origin="paragraph")
            self._link_section(graph, context, kind="Solution", name=name)
        for name in recs:
            self._add_node(graph, context, kind="Recommendation", name=name, evidence=name, block_origin="paragraph")
            self._link_section(graph, context, kind="Recommendation", name=name, rel_type="RECOMMENDS")
        for name in steps:
            self._add_node(graph, context, kind="WorkflowStep", name=name, evidence=name, block_origin="list_or_prose")
            self._link_section(graph, context, kind="WorkflowStep", name=name)
        for name in use_cases:
            self._add_node(graph, context, kind="UseCase", name=name, evidence=name, block_origin="paragraph")
            self._link_section(graph, context, kind="UseCase", name=name)

        for token in sorted({m.group(0) for m in _ENV_RE.finditer(text)}):
            if token in {"SCF", "DFT", "HF"}:
                continue
            self._add_node(graph, context, kind="EnvironmentVariable", name=token, evidence=token, block_origin="surface")
            self._link_section(graph, context, kind="EnvironmentVariable", name=token)

        for token in sorted({m.group(0) for m in _FILE_RE.finditer(text)})[:32]:
            self._add_node(graph, context, kind="FileType", name=token, evidence=token, block_origin="surface")
            self._link_section(graph, context, kind="FileType", name=token)

        lower_text = text.lower()
        for token in sorted(PROGRAM_HINTS):
            if token in lower_text:
                self._add_node(graph, context, kind="Program", name=token, evidence=token, block_origin="surface")
                self._link_section(graph, context, kind="Program", name=token)

        for token in sorted(PLATFORM_HINTS):
            if token in lower_text:
                self._add_node(graph, context, kind="Platform", name=token, evidence=token, block_origin="surface")
                self._link_section(graph, context, kind="Platform", name=token, rel_type="SUPPORTED_ON")

        for token in sorted(MODULE_HINTS):
            if token in lower_text and len(token) > 3:
                self._add_node(graph, context, kind="Module", name=token, evidence=token, block_origin="surface")
                self._link_section(graph, context, kind="Module", name=token)

        if problems and solutions:
            for p, s in zip(problems[:5], solutions[:5]):
                graph.add_relation(GraphRelation(
                    start_uid=stable_uid("problem", p.lower()),
                    end_uid=stable_uid("solution", s.lower()),
                    rel_type="SOLVED_BY",
                    properties={"source": context.section_name, "relation_layer": "coverage", "support_type": "proximity"},
                ))
        if recs and use_cases:
            for r in recs[:6]:
                for u in use_cases[:3]:
                    graph.add_relation(GraphRelation(
                        start_uid=stable_uid("recommendation", r.lower()),
                        end_uid=stable_uid("usecase", u.lower()),
                        rel_type="APPLIES_TO",
                        properties={"source": context.section_name, "relation_layer": "coverage", "support_type": "lexical"},
                    ))
        if steps:
            prev_uid = None
            for step in steps[:8]:
                uid = stable_uid("workflow", step.lower())
                if prev_uid is not None:
                    graph.add_relation(GraphRelation(start_uid=uid, end_uid=prev_uid, rel_type="PART_OF_WORKFLOW", properties={"source": context.section_name, "relation_layer": "coverage", "support_type": "proximity"}))
                prev_uid = uid

    def _add_node(self, graph: KnowledgeGraph, context: ExtractionContext, *, kind: str, name: str, evidence: str, block_origin: str) -> None:
        uid = stable_uid(kind.lower(), name.lower())
        graph.add_node(GraphNode(
            uid=uid,
            kind=kind,
            name=name,
            properties={
                "source_section": context.section_name,
                "chapter": context.chapter_name,
                "description": evidence[:240],
                "evidence": evidence[:280],
                "evidence_mode": "rule_inferred",
                "semantic_maturity": "surface",
                "block_origin": block_origin,
            },
            families={"content"},
        ))

    def _link_section(self, graph: KnowledgeGraph, context: ExtractionContext, *, kind: str, name: str, rel_type: str | None = None) -> None:
        uid = stable_uid(kind.lower(), name.lower())
        relation = rel_type or "DOCUMENTS"
        graph.add_relation(GraphRelation(start_uid=context.section_uid, end_uid=uid, rel_type=relation, properties={"weight": 1, "relation_layer": "coverage", "support_type": "structural"}))
