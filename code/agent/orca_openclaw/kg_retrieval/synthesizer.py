from __future__ import annotations

import json
import re
from textwrap import shorten

from .config import RetrievalConfig
from .llm_utils import SimpleLLM, load_prompt
from .models import (
    AnswerPayload,
    EvidencePath,
    RetrievedItem,
    RetrievalBundle,
    SectionGroup,
    SourceSnippet,
)
from .planner import (
    LITERAL_TOKEN_PATTERN,
    STOPWORDS,
    is_comparison_question,
    is_technical_literal_token,
)


class AnswerSynthesizer:
    def __init__(self, cfg: RetrievalConfig) -> None:
        self.cfg = cfg
        self.llm = None
        if cfg.use_llm and cfg.enable_answer_synthesis and cfg.openai_api_key:
            self.llm = SimpleLLM(cfg.llm_model, cfg.openai_api_key, base_url=getattr(cfg, "llm_base_url", ""), timeout_seconds=getattr(cfg, "llm_timeout_seconds", 300))

    def answer(self, bundle: RetrievalBundle) -> AnswerPayload:
        if self.llm:
            try:
                payload = self._llm_answer(bundle)
            except Exception:
                payload = self._fallback_answer(bundle)
        else:
            payload = self._fallback_answer(bundle)
        return self._with_manual_version_context(payload, bundle)

    def _llm_answer(self, bundle: RetrievalBundle) -> AnswerPayload:
        prompt = load_prompt(self.cfg.prompt_dir, "answer.md")
        context = {
            "question": bundle.plan.question,
            "plan": {
                "intent": bundle.plan.intent,
                "routes": bundle.plan.routes,
                "keywords": bundle.plan.keywords,
                "entities": bundle.plan.entities,
                "reasoning": bundle.plan.reasoning,
                "retrieval_bias": {
                    "prefer_local_section": bundle.plan.retrieval_bias.prefer_local_section,
                    "prefer_troubleshooting_pattern": bundle.plan.retrieval_bias.prefer_troubleshooting_pattern,
                    "prefer_template_examples": bundle.plan.retrieval_bias.prefer_template_examples,
                    "allow_cross_section": bundle.plan.retrieval_bias.allow_cross_section,
                    "require_original_snippets": bundle.plan.retrieval_bias.require_original_snippets,
                    "enable_deeper_expansion": bundle.plan.retrieval_bias.enable_deeper_expansion,
                    "section_recall_weight": bundle.plan.retrieval_bias.section_recall_weight,
                    "path_recall_weight": bundle.plan.retrieval_bias.path_recall_weight,
                    "max_hops": bundle.plan.retrieval_bias.max_hops,
                    "notes": bundle.plan.retrieval_bias.notes,
                },
            },
            "diagnostics": bundle.diagnostics,
            "literal_match": bundle.diagnostics.get("literal_match", {}),
            "manual_source_versions": bundle.manual_source_versions,
            "version_evidence": bundle.version_evidence,
            "section_groups": [self._section_group_to_dict(group) for group in bundle.section_groups[:6]],
            "evidence_paths": [self._evidence_path_to_dict(path) for path in bundle.evidence_paths[:10]],
            "exact_literal_hits": [
                {
                    "uid": item.uid,
                    "name": item.name,
                    "kind": item.kind,
                    "route": item.route,
                    "score": round(item.score, 4),
                    "source_section": item.source_section,
                    "source_snippets": [self._source_snippet_to_dict(snippet) for snippet in item.source_snippets[:2]],
                    "direct_for_request": self._is_direct_literal_evidence(bundle, item),
                    "notes": item.retrieval_signals.notes,
                }
                for item in bundle.items[:10]
                if item.raw.get("exact_literal_identities")
            ],
            "hits": [
                {
                    "uid": item.uid,
                    "name": item.name,
                    "kind": item.kind,
                    "retrieval_group": item.retrieval_group,
                    "is_noncanonical_kind": item.is_noncanonical_kind,
                    "route": item.route,
                    "score": round(item.score, 4),
                    "description": item.description,
                    "evidence": item.evidence,
                    "source_section": item.source_section,
                    "source_section_uid": item.source_section_uid,
                    "source_chunk_uid": item.source_chunk_uid,
                    "evidence_role": (
                        "direct_exact_canonical_literal"
                        if self._is_direct_literal_evidence(bundle, item)
                        else "related"
                    ),
                    "source_sections": item.sources[:4],
                    "source_snippets": [self._source_snippet_to_dict(snippet) for snippet in item.source_snippets[:3]],
                    "semantic_neighbors": item.neighbors[:8],
                    "retrieval_signals": {
                        "base_score": round(item.retrieval_signals.base_score, 4),
                        "route_bonus": round(item.retrieval_signals.route_bonus, 4),
                        "kind_bonus": round(item.retrieval_signals.kind_bonus, 4),
                        "judge_bonus": round(item.retrieval_signals.judge_bonus, 4),
                        "reason_bonus": round(item.retrieval_signals.reason_bonus, 4),
                        "noncanonical_penalty": round(item.retrieval_signals.noncanonical_penalty, 4),
                        "semantic_neighbor_bonus": round(item.retrieval_signals.semantic_neighbor_bonus, 4),
                        "evidence_grounding_bonus": round(item.retrieval_signals.evidence_grounding_bonus, 4),
                        "same_section_bonus": round(item.retrieval_signals.same_section_bonus, 4),
                        "cross_section_bridge_bonus": round(item.retrieval_signals.cross_section_bridge_bonus, 4),
                        "anchor_penalty": round(item.retrieval_signals.anchor_penalty, 4),
                        "duplicate_bonus": round(item.retrieval_signals.duplicate_bonus, 4),
                        "semantic_neighbor_count": item.retrieval_signals.semantic_neighbor_count,
                        "evidence_neighbor_count": item.retrieval_signals.evidence_neighbor_count,
                        "source_count": item.retrieval_signals.source_count,
                        "matched_route_count": item.retrieval_signals.matched_route_count,
                        "notes": item.retrieval_signals.notes,
                    },
                }
                for item in bundle.items[:10]
            ],
        }
        data = self.llm.complete_json(prompt, json.dumps(context, ensure_ascii=False))
        return AnswerPayload(
            answer=data.get("answer", ""),
            citations=data.get("citations", []),
            reasoning=data.get("reasoning", ""),
            follow_up_suggestions=data.get("follow_up_suggestions", []),
            bundle=bundle,
        )

    def _fallback_answer(self, bundle: RetrievalBundle) -> AnswerPayload:
        if not bundle.items:
            return AnswerPayload(
                answer="我没有从知识图谱里检索到足够相关的节点，当前无法可靠回答。",
                reasoning="no retrieval hits",
                bundle=bundle,
            )

        if is_comparison_question(bundle.plan.question):
            comparison_answer = self._fallback_comparison_answer(bundle)
            if comparison_answer is not None:
                return comparison_answer

        if any(route in {"syntax", "template"} for route in bundle.plan.routes):
            lines: list[str] = []
            citations: list[str] = []
            seen_evidence: set[str] = set()
            candidates = [
                *bundle.grouped.get("syntax", []),
                *bundle.grouped.get("template", []),
                *bundle.items,
            ]
            eligible_items = []
            seen_uids: set[str] = set()
            for item in candidates:
                if item.uid in seen_uids:
                    continue
                if item.route not in {"syntax", "template"} and item.retrieval_group not in {"syntax", "template"}:
                    continue
                seen_uids.add(item.uid)
                eligible_items.append(item)
            same_section_examples = [
                item
                for item in eligible_items
                if item.raw.get("same_section_input_example")
                or item.raw.get("same_section_syntax_bundle")
            ][:1]
            remaining_items = [
                item
                for item in eligible_items
                if item not in same_section_examples
            ]
            candidate_items = [
                *same_section_examples,
                *self._literal_first_items(bundle, remaining_items),
            ]
            direct_items = [
                item
                for item in candidate_items
                if self._is_direct_literal_evidence(bundle, item)
            ]
            related_items = [item for item in candidate_items if item not in direct_items]
            literal_match = bundle.diagnostics.get("literal_match") or {}
            if literal_match:
                lines.append(
                    "Exact canonical literal coverage: "
                    + str(literal_match.get("status") or "missing")
                    + "; missing: "
                    + (", ".join(literal_match.get("missing") or []) or "none")
                    + (
                        "; the requested literals occur only in separate evidence items"
                        if literal_match.get("reason")
                        == "requested_literals_only_match_across_separate_items"
                        else ""
                    )
                    + ". This is identity coverage, not a completeness/correctness decision."
                )
            conceptual_context = (
                self._same_section_conceptual_context(bundle, candidate_items)
                if literal_match.get("status") == "partial"
                else []
            )
            if conceptual_context:
                lines.append(
                    "Same-section conceptual context (interpretation only; it does not "
                    "establish or fill any missing literal):"
                )
                for item in conceptual_context:
                    heading = f"## [Conceptual context] {item.name}"
                    if item.source_section:
                        heading += f" @ {item.source_section}"
                    evidence = (item.evidence or item.description or "").strip()
                    lines.append(f"{heading}\n{evidence[:500]}")
                    seen_evidence.add(" ".join(evidence.split()).casefold())
                    citations.append(item.uid)
            for group_heading, group_items in (
                ("Direct evidence for the complete requested literal set:", direct_items),
                (
                    "Related or per-literal evidence (must not be combined into the requested structure):",
                    related_items,
                ),
            ):
                if not group_items or len(citations) >= 6:
                    continue
                lines.append(group_heading)
                for item in group_items:
                    evidence = (item.evidence or "").strip()
                    evidence_key = " ".join(evidence.split()).casefold()
                    if not evidence or evidence_key in seen_evidence:
                        continue
                    seen_evidence.add(evidence_key)
                    if item.raw.get("same_section_input_example"):
                        item_kind = f"Same-section syntax/nesting example; adapt values ({item.kind})"
                    elif item.raw.get("same_section_syntax_bundle"):
                        item_kind = "Same-section literal fragments; incomplete input"
                    else:
                        item_kind = item.kind
                    heading = f"## [{item_kind}] {item.name}"
                    if item.source_section:
                        heading += f" @ {item.source_section}"
                    block = f"{heading}\n{evidence[:1_200]}"
                    rendered = "\n\n".join([*lines, block])
                    if len(rendered) > 4_500:
                        available = 4_500 - len("\n\n".join(lines)) - len(heading) - 4
                        if available > 120:
                            lines.append(f"{heading}\n{evidence[:available].rstrip()}…")
                            citations.append(item.uid)
                        break
                    lines.append(block)
                    citations.append(item.uid)
                    if len(citations) >= 6:
                        break
            if citations:
                return AnswerPayload(
                    answer="\n\n".join(lines),
                    citations=citations,
                    reasoning="fallback separated exact and related syntax evidence",
                    bundle=bundle,
                )

        lines: list[str] = ["基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果："]
        citations: list[str] = []

        if bundle.evidence_paths:
            for path in bundle.evidence_paths[:5]:
                lines.append(self._render_path(path))
                citations.append(path.head_uid)
        elif bundle.section_groups:
            for group in bundle.section_groups[:3]:
                lines.append(self._render_section_group(group, bundle.evidence_paths))
                citations.extend(group.member_uids[:2])
        else:
            for item in bundle.items[:5]:
                lines.append(f"- [{item.kind}] {item.name}: {shorten(item.description or item.evidence or item.name, width=180, placeholder='...')}")
                if item.source_snippets:
                    lines.append(f"  原文选段: {shorten(item.source_snippets[0].snippet_text, width=220, placeholder='...')}")
                citations.append(item.uid)

        return AnswerPayload(
            answer="\n".join(lines),
            citations=citations[:8],
            reasoning="fallback hybrid-recall summarization",
            bundle=bundle,
        )

    def _with_manual_version_context(
        self,
        payload: AnswerPayload,
        bundle: RetrievalBundle,
    ) -> AnswerPayload:
        lines: list[str] = []
        if bundle.manual_source_versions:
            lines.append(
                "Manual source version(s): " + ", ".join(bundle.manual_source_versions[:4])
            )
            lines.append(
                "The manual edition identifies source provenance only. It does not establish "
                "when each feature was introduced or whether another runtime version is "
                "compatible; only explicit version evidence below can support that conclusion."
            )
        version_uids: list[str] = []
        version_lines: list[str] = []
        for item in bundle.version_evidence[:3]:
            statement = str(item.get("statement") or "").strip()
            if not statement:
                continue
            version_lines.append(f"- {statement[:700]}")
            uid = str(item.get("uid") or "")
            if uid:
                version_uids.append(uid)
        if version_lines:
            lines.append(
                "Version-specific manual evidence (compare with the probed runtime version; "
                "no compatibility decision is made here):\n" + "\n".join(version_lines)
            )
        if not lines:
            return payload

        prefix = "\n\n".join(lines)
        available = max(0, 4_500 - len(prefix) - 2)
        body = (payload.answer or "")[:available].rstrip()
        payload.answer = prefix + ("\n\n" + body if body else "")
        payload.citations = list(dict.fromkeys([*version_uids, *payload.citations]))[:8]
        return payload

    def _fallback_comparison_answer(self, bundle: RetrievalBundle) -> AnswerPayload | None:
        representatives = [
            item
            for item in bundle.items
            if isinstance(item.raw.get("comparison_order"), int)
        ]
        if not representatives:
            return None
        representatives.sort(key=lambda item: item.raw["comparison_order"])
        lines = ["Knowledge-graph evidence retrieved separately for each compared concept:"]
        citations: list[str] = []
        covered_terms: set[str] = set()
        for item in representatives:
            terms = [str(term) for term in item.raw.get("comparison_terms", []) if term]
            covered_terms.update(terms)
            label = " / ".join(terms) or item.name
            heading = f"## {label}: [{item.kind}] {item.name}"
            if item.source_section:
                heading += f" @ {item.source_section}"
            evidence = (item.evidence or item.description or item.name).strip()
            block = f"{heading}\n{evidence[:1_200]}"
            if len("\n\n".join([*lines, block])) > 4_500:
                break
            lines.append(block)
            citations.append(item.uid)

        requested_terms = [
            str(term)
            for term in bundle.diagnostics.get("comparison_terms", [])
            if term
        ]
        missing_terms = [term for term in requested_terms if term not in covered_terms]
        if missing_terms:
            lines.append(
                "No direct graph match was found for: " + ", ".join(missing_terms)
            )
        return AnswerPayload(
            answer="\n\n".join(lines),
            citations=citations[:5],
            reasoning="fallback per-concept comparison evidence",
            bundle=bundle,
        )

    def _literal_first_items(self, bundle: RetrievalBundle, items: list) -> list:
        identities = [
            str(identity)
            for identity in bundle.diagnostics.get("focused_syntax_identities", [])
            if identity
        ]
        if not identities:
            for token in LITERAL_TOKEN_PATTERN.findall(bundle.plan.question or ""):
                if not is_technical_literal_token(token):
                    continue
                identity = self._literal_identity(token)
                if identity and identity not in identities:
                    identities.append(identity)

        selected = []
        selected_uids: set[str] = set()
        for identity in identities:
            exact_matches = []
            for item in items:
                aliases = item.raw.get("aliases") or []
                names = [item.name, *(aliases if isinstance(aliases, list) else [])]
                if item.uid not in selected_uids and identity in {
                    self._literal_identity(str(name)) for name in names
                }:
                    exact_matches.append(item)
            if exact_matches:
                item = max(
                    exact_matches,
                    key=lambda candidate: (
                        sum(
                            topic in self._literal_identity(candidate.source_section)
                            for topic in identities
                        ),
                        candidate.score,
                    ),
                )
                selected.append(item)
                selected_uids.add(item.uid)
        remaining = [item for item in items if item.uid not in selected_uids]
        remaining.sort(
            key=lambda item: sum(
                identity in self._literal_identity(
                    " ".join((item.name, item.description, item.evidence))
                )
                for identity in identities
            ),
            reverse=True,
        )
        selected.extend(remaining)
        return selected

    def _is_direct_literal_evidence(self, bundle: RetrievalBundle, item: object) -> bool:
        literal_match = bundle.diagnostics.get("literal_match") or {}
        requested = set(literal_match.get("requested") or [])
        raw = getattr(item, "raw", {}) or {}
        return bool(
            requested
            and requested.issubset(set(raw.get("exact_literal_identities") or []))
        )

    def _same_section_conceptual_context(
        self,
        bundle: RetrievalBundle,
        syntax_items: list[RetrievedItem],
    ) -> list[RetrievedItem]:
        section_uids = {
            str(getattr(item, "source_section_uid", "") or "")
            for item in syntax_items
            if getattr(item, "source_section_uid", "")
        }
        section_names = {
            str(getattr(item, "source_section", "") or "")
            for item in syntax_items
            if getattr(item, "source_section", "")
        }
        if not section_uids and not section_names:
            return []

        ignored_terms = {
            "explain", "explanation", "meaning", "including", "whether", "orca",
        }
        if "physical meaning" in bundle.plan.question.casefold():
            ignored_terms.add("physical")
        question_terms = re.findall(
            r"[A-Za-z0-9][A-Za-z0-9_-]*|[\u4e00-\u9fff]{2,}",
            bundle.plan.question,
        )
        focus_terms = list(dict.fromkeys(
            clean
            for token in [
                *bundle.plan.entities,
                *bundle.plan.keywords,
                *question_terms,
            ]
            for clean in [token.casefold().strip().lstrip("!%").rstrip(".")]
            if len(clean) >= 2
            and clean not in ignored_terms
            and clean not in STOPWORDS
        ))

        candidates: list[RetrievedItem] = []
        seen_uids: set[str] = set()
        for item in [*bundle.grouped.get("content", []), *bundle.items]:
            if item.uid in seen_uids or item.retrieval_group != "content":
                continue
            same_section = (
                bool(item.source_section_uid and item.source_section_uid in section_uids)
                or bool(item.source_section and item.source_section in section_names)
            )
            if not same_section or not (item.evidence or item.description):
                continue
            seen_uids.add(item.uid)
            candidates.append(item)

        candidates.sort(
            key=lambda item: (
                sum(
                    term in " ".join(
                        (item.name, item.description, item.evidence)
                    ).casefold()
                    for term in focus_terms
                ),
                item.score,
            ),
            reverse=True,
        )
        return candidates[:2]

    def _literal_identity(self, value: str) -> str:
        return re.sub(r"[^a-z0-9]+", "", (value or "").casefold())

    def _render_section_group(self, group: SectionGroup, evidence_paths: list[EvidencePath]) -> str:
        head_lookup: dict[str, list[EvidencePath]] = {}
        for path in evidence_paths:
            head_lookup.setdefault(path.head_uid, []).append(path)
        lines = [
            f"## Section: {group.section_name} ({group.item_count} hits; routes: {', '.join(group.routes)})"
        ]
        if group.source_snippets:
            lines.append(f"原文选段: {shorten(group.source_snippets[0].snippet_text, width=220, placeholder='...')}")
        for snippet in group.highlights[:2]:
            candidate_paths = head_lookup.get(snippet.uid, [])
            if candidate_paths:
                lines.append(self._render_path(candidate_paths[0], bullet=True))
            else:
                lines.append(
                    f"- [{snippet.kind}] {snippet.name} (route={snippet.route}, score={snippet.score:.3f})"
                )
                if snippet.excerpt:
                    lines.append(f"  excerpt: {shorten(snippet.excerpt, width=180, placeholder='...')}")
        return "\n".join(lines)

    def _render_path(self, path: EvidencePath, bullet: bool = False) -> str:
        prefix = "- " if bullet else ""
        base = f"{prefix}[{path.head_kind}] {path.head_name}"
        if path.section_name:
            base += f" @ {path.section_name}"
        if path.template_name:
            base += f" | template={path.template_name}"
        if path.path_hops:
            chain = " ; ".join(
                f"{hop.from_name} -[{hop.rel}]-> {hop.name} ({hop.kind})"
                + (" [bridge]" if hop.is_cross_section_bridge else "")
                for hop in path.path_hops[:4]
            )
            base += f" | path: {chain}"
        if path.summary:
            base += f" | {shorten(path.summary, width=220, placeholder='...')}"
        if path.adaptive_actions:
            base += f" | adaptive: {', '.join(path.adaptive_actions)}"
        if path.supporting_items:
            support_text = "; ".join(
                f"{snippet.name} ({snippet.kind})" for snippet in path.supporting_items[:2]
            )
            base += f" | same section: {support_text}"
        if path.source_snippets:
            base += f" | excerpt: {shorten(path.source_snippets[0].snippet_text, width=160, placeholder='...')}"
        return base

    def _source_snippet_to_dict(self, snippet: SourceSnippet) -> dict:
        return {
            "source_uid": snippet.source_uid,
            "source_name": snippet.source_name,
            "source_kind": snippet.source_kind,
            "title": snippet.title,
            "path_text": snippet.path_text,
            "snippet_text": snippet.snippet_text,
            "source_role": snippet.source_role,
        }

    def _section_group_to_dict(self, group: SectionGroup) -> dict:
        return {
            "section_uid": group.section_uid,
            "section_name": group.section_name,
            "section_kind": group.section_kind,
            "total_score": group.total_score,
            "item_count": group.item_count,
            "routes": group.routes,
            "kinds": group.kinds,
            "retrieval_groups": group.retrieval_groups,
            "member_uids": group.member_uids,
            "highlights": [
                {
                    "uid": snippet.uid,
                    "name": snippet.name,
                    "kind": snippet.kind,
                    "route": snippet.route,
                    "score": snippet.score,
                    "note": snippet.note,
                    "excerpt": snippet.excerpt,
                }
                for snippet in group.highlights
            ],
            "source_snippets": [self._source_snippet_to_dict(snippet) for snippet in group.source_snippets],
        }

    def _evidence_path_to_dict(self, path: EvidencePath) -> dict:
        return {
            "path_id": path.path_id,
            "route": path.route,
            "head_uid": path.head_uid,
            "head_name": path.head_name,
            "head_kind": path.head_kind,
            "score": path.score,
            "summary": path.summary,
            "section_uid": path.section_uid,
            "section_name": path.section_name,
            "chunk_uid": path.chunk_uid,
            "chunk_name": path.chunk_name,
            "template_name": path.template_name,
            "expansion_reason": path.expansion_reason,
            "hop_count": path.hop_count,
            "adaptive_actions": path.adaptive_actions,
            "semantic_hops": [
                {
                    "rel": hop.rel,
                    "uid": hop.uid,
                    "name": hop.name,
                    "kind": hop.kind,
                    "retrieval_group": hop.retrieval_group,
                    "section_scope": hop.section_scope,
                    "is_cross_section_bridge": hop.is_cross_section_bridge,
                    "via": hop.via,
                    "reason": hop.reason,
                    "similarity": hop.similarity,
                }
                for hop in path.semantic_hops
            ],
            "path_hops": [
                {
                    "step_index": hop.step_index,
                    "from_uid": hop.from_uid,
                    "from_name": hop.from_name,
                    "from_kind": hop.from_kind,
                    "rel": hop.rel,
                    "uid": hop.uid,
                    "name": hop.name,
                    "kind": hop.kind,
                    "retrieval_group": hop.retrieval_group,
                    "section_scope": hop.section_scope,
                    "is_cross_section_bridge": hop.is_cross_section_bridge,
                    "via": hop.via,
                    "reason": hop.reason,
                    "similarity": hop.similarity,
                    "role": hop.role,
                }
                for hop in path.path_hops
            ],
            "evidence_neighbors": [
                {
                    "rel": hop.rel,
                    "uid": hop.uid,
                    "name": hop.name,
                    "kind": hop.kind,
                    "retrieval_group": hop.retrieval_group,
                    "section_scope": hop.section_scope,
                    "is_cross_section_bridge": hop.is_cross_section_bridge,
                    "via": hop.via,
                    "reason": hop.reason,
                    "similarity": hop.similarity,
                }
                for hop in path.evidence_neighbors
            ],
            "source_refs": [
                {
                    "source_uid": ref.source_uid,
                    "source_name": ref.source_name,
                    "source_kind": ref.source_kind,
                    "source_role": ref.source_role,
                }
                for ref in path.source_refs
            ],
            "source_snippets": [self._source_snippet_to_dict(snippet) for snippet in path.source_snippets],
            "supporting_items": [
                {
                    "uid": snippet.uid,
                    "name": snippet.name,
                    "kind": snippet.kind,
                    "route": snippet.route,
                    "score": snippet.score,
                    "note": snippet.note,
                    "excerpt": snippet.excerpt,
                }
                for snippet in path.supporting_items
            ],
            "tags": path.tags,
        }
