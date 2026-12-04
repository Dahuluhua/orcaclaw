#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Small, auditable candidate selection for the PaperQA ingest pipeline."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

from .downloader_legacy import (
    Candidate,
    candidate_identity,
    candidate_urls,
    is_probably_non_pdf_landing_url,
)


@dataclass(frozen=True)
class CandidateSelection:
    selected: list[Candidate]
    rejected: list[dict[str, Any]]
    report: dict[str, Any]


def split_providers(provider: str) -> list[str]:
    out: list[str] = []
    for item in re.split(r"\+|,|;", provider or ""):
        item = item.strip().lower()
        if item and item not in out:
            out.append(item)
    return out or ["unknown"]


def candidate_source(cand: Candidate) -> str:
    venue = str(getattr(cand, "venue", "") or "").strip()
    publisher = str(getattr(cand, "publisher", "") or "").strip()
    provider = str(getattr(cand, "provider", "") or "").strip()
    if venue:
        return venue
    if publisher:
        return publisher
    return provider or "unknown source"


def _contains_pdf_signal(cand: Candidate) -> bool:
    text = " ".join([str(getattr(cand, "pdf_url", "") or ""), str(getattr(cand, "oa_url", "") or "")]).lower()
    return ".pdf" in text or "arxiv.org/pdf" in text or "/pdf" in text


_NOISE_TITLE_PATTERNS = [
    r'^\s*review\s+for\s+["“]',
    r'^\s*decision\s+letter\s+for\s+["“]',
    r'^\s*author\s+response\s+for\s+["“]',
    r'\bpeer\s+review\b',
    r'\breferee\s+report\b',
    r'\bcorrection\b',
    r'\berratum\b',
    r'\bexpression\s+of\s+concern\b',
]

_NOISE_TYPE_TERMS = {
    "peer-review",
    "peer review",
    "review-comment",
    "review comment",
    "decision-letter",
    "decision letter",
    "editorial",
    "correction",
    "erratum",
    "letter",
    "paratext",
}


def _norm_text(text: str) -> str:
    text = str(text or "").lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def _candidate_text(cand: Candidate) -> str:
    return _norm_text(" ".join([
        str(getattr(cand, "title", "") or ""),
        str(getattr(cand, "abstract", "") or ""),
        str(getattr(cand, "venue", "") or ""),
        str(getattr(cand, "publisher", "") or ""),
        str(getattr(cand, "work_type", "") or ""),
    ]))


_QUERY_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "how",
    "in", "into", "is", "it", "of", "on", "or", "that", "the", "their", "these",
    "this", "to", "using", "what", "when", "which", "with",
}


def _query_terms(query_context: str) -> list[str]:
    terms: list[str] = []
    for term in _norm_text(query_context).split():
        if len(term) < 2 or term in _QUERY_STOPWORDS or term in terms:
            continue
        terms.append(term)
    return terms


def query_relevance_signal(cand: Candidate, query_context: str) -> dict[str, Any]:
    """Return transparent query-to-metadata overlap facts used for ranking.

    A zero-overlap candidate remains eligible. This signal orders candidates; it
    does not turn vocabulary mismatch into a hard scientific-domain decision.
    """
    query_terms = _query_terms(query_context)
    title = _norm_text(str(getattr(cand, "title", "") or ""))
    candidate_text = _candidate_text(cand)
    title_terms = set(title.split())
    candidate_terms = set(candidate_text.split())
    matched_title_terms = [term for term in query_terms if term in title_terms]
    matched_context_terms = [term for term in query_terms if term in candidate_terms]
    query_phrases = [
        f"{query_terms[index]} {query_terms[index + 1]}"
        for index in range(len(query_terms) - 1)
    ]
    matched_title_phrases = [phrase for phrase in query_phrases if phrase in title]
    return {
        "query_term_count": len(query_terms),
        "title_term_matches": len(matched_title_terms),
        "context_term_matches": len(matched_context_terms),
        "title_phrase_matches": len(matched_title_phrases),
        "matched_title_terms": matched_title_terms[:12],
        "matched_context_terms": matched_context_terms[:12],
        "matched_title_phrases": matched_title_phrases[:6],
    }


def candidate_rank(cand: Candidate, query_context: str) -> tuple[Any, ...]:
    relevance = query_relevance_signal(cand, query_context)
    return (
        relevance["title_phrase_matches"],
        relevance["title_term_matches"],
        relevance["context_term_matches"],
        int(is_strong_downloadable_candidate(cand)),
        metadata_score(cand),
        len(split_providers(str(getattr(cand, "provider", "") or ""))),
        candidate_identity(cand),
    )


def rank_candidates_for_enrichment(
    candidates: Sequence[Candidate],
    *,
    query_context: str,
) -> list[Candidate]:
    """Rank both direct-PDF and DOI candidates before network enrichment."""
    eligible = [
        cand
        for cand in candidates
        if str(getattr(cand, "title", "") or "").strip()
        and not is_noise_publication(cand)
        and (is_strong_downloadable_candidate(cand) or is_weak_downloadable_candidate(cand))
    ]
    return sorted(eligible, key=lambda cand: candidate_rank(cand, query_context), reverse=True)


def is_noise_publication(cand: Candidate) -> bool:
    title = str(getattr(cand, "title", "") or "")
    work_type = str(getattr(cand, "work_type", "") or "").lower()
    if getattr(cand, "is_retracted", False):
        return True
    if any(re.search(pattern, title, flags=re.I) for pattern in _NOISE_TITLE_PATTERNS):
        return True
    if any(term in work_type for term in _NOISE_TYPE_TERMS):
        return True
    return False


def _is_strong_pdf_url(url: str) -> bool:
    """Return True for URLs that are very likely to be direct PDF endpoints.

    This intentionally excludes DOI, abstract, and publisher landing pages.
    V5.3 distinguishes these strong PDF endpoints from weak OA/landing URLs
    so Unpaywall can still be used as a bounded fallback when needed.
    """
    url = str(url or "").strip()
    if not url or is_probably_non_pdf_landing_url(url):
        return False
    lower = url.lower()
    if lower.endswith(".pdf") or ".pdf?" in lower or ".pdf#" in lower:
        return True
    if "arxiv.org/pdf" in lower:
        return True
    if "europepmc.org/articles/" in lower and "pdf=render" in lower:
        return True
    if "pmc.ncbi.nlm.nih.gov" in lower and "/pdf" in lower:
        return True
    if "ncbi.nlm.nih.gov/pmc/articles" in lower and "/pdf" in lower:
        return True
    if "/pdf/" in lower or "/pdf?" in lower:
        return True
    # Some repository/preprint services use download endpoints rather than .pdf.
    if any(host in lower for host in ["chemrxiv", "researchsquare", "figshare"]) and "download" in lower:
        return True
    return False


def candidate_direct_pdf_urls(cand: Candidate) -> list[str]:
    """Return provider-designated or clearly derived PDF URLs in source order.

    ``pdf_url`` fields from OpenAlex, Crossref, Unpaywall, and the other
    discovery providers are authoritative endpoint fields. They do not need a
    ``.pdf`` suffix; the downloader validates the response by PDF magic bytes.
    URL-shape checks remain useful only for URLs derived from a landing URL.
    """
    out: list[str] = []
    for url in [cand.pdf_url, *getattr(cand, "alternate_pdf_urls", ())]:
        url = str(url or "").strip()
        if url and not is_probably_non_pdf_landing_url(url) and url not in out:
            out.append(url)
    for url in candidate_urls(cand):
        if _is_strong_pdf_url(url) and url not in out:
            out.append(url)
    return out


def is_strong_downloadable_candidate(cand: Candidate) -> bool:
    """True only when the candidate has a strong direct PDF endpoint."""
    return bool(candidate_direct_pdf_urls(cand))


def is_weak_downloadable_candidate(cand: Candidate) -> bool:
    """True for DOI/OA candidates that may become downloadable via Unpaywall.

    Weak candidates should not be sent directly to the downloader. They are kept
    around so one bounded Unpaywall enrichment pass can attempt to turn them
    into strong candidates.
    """
    if is_strong_downloadable_candidate(cand):
        return False
    if str(getattr(cand, "doi", "") or "").strip():
        return True
    return bool(candidate_urls(cand))


def is_downloadable_candidate(cand: Candidate, *, require_pdf: bool = True) -> bool:
    """Return True when a candidate is downloadable under current settings.

    With require_pdf=True, this is deliberately equivalent to strong PDF
    downloadability. DOI/publisher landing URLs are weak candidates and must be
    enriched first; they are not downloadable.
    """
    if not require_pdf:
        return bool(candidate_urls(cand))
    return is_strong_downloadable_candidate(cand)


def metadata_score(cand: Candidate) -> float:
    """A conservative metadata-completeness score.

    This is intentionally not a journal ranking. It only prioritizes candidates
    that are easier to identify and more likely to be useful/open-access.
    """
    score = 0.0
    title = str(getattr(cand, "title", "") or "").strip()
    doi = str(getattr(cand, "doi", "") or "").strip()
    arxiv_id = str(getattr(cand, "arxiv_id", "") or "").strip()
    venue = str(getattr(cand, "venue", "") or "").strip()
    publisher = str(getattr(cand, "publisher", "") or "").strip()
    provider_count = len(split_providers(str(getattr(cand, "provider", "") or "")))

    if title:
        score += 6
        if len(title) >= 40:
            score += 2
    if doi or arxiv_id:
        score += 8
    if getattr(cand, "year", None):
        score += 2
    if venue:
        score += 4
    if publisher:
        score += 2
    if getattr(cand, "pdf_url", ""):
        score += 5
    if getattr(cand, "oa_url", ""):
        score += 2
    if _contains_pdf_signal(cand):
        score += 2
    if provider_count > 1:
        score += min(6, provider_count * 2)

    cited_by = getattr(cand, "cited_by_count", None)
    if isinstance(cited_by, int) and cited_by > 0:
        score += min(8, cited_by ** 0.5)

    if getattr(cand, "is_retracted", False) or is_noise_publication(cand):
        score -= 100

    provider = str(getattr(cand, "provider", "") or "").lower()
    if "openalex" in provider:
        score += 3
    if "chemrxiv" in provider:
        score += 1
    if "crossref" in provider and not getattr(cand, "pdf_url", ""):
        score -= 4

    lower_source = f"{venue} {publisher}".lower()
    if any(term in lower_source for term in ["unknown", "test journal", "mock journal"]):
        score -= 4

    return score


def write_selection_report(path: Path, selection: CandidateSelection) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    report = dict(selection.report)
    report["selected"] = [
        {
            "identity": candidate_identity(cand),
            "title": str(getattr(cand, "title", "") or ""),
            "source": candidate_source(cand),
            "provider": str(getattr(cand, "provider", "") or ""),
            "year": getattr(cand, "year", None),
            "metadata_completeness": metadata_score(cand),
            "relevance": query_relevance_signal(cand, str(report.get("query_context") or "")),
        }
        for cand in selection.selected
    ]
    report["rejected"] = selection.rejected
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")


def select_candidates(
    candidates: Sequence[Candidate],
    *,
    target_count: int = 20,
    pool_factor: int = 3,
    query_context: str = "",
    max_pool_count: int | None = None,
) -> CandidateSelection:
    clean = [
        cand
        for cand in candidates
        if str(getattr(cand, "title", "") or "").strip()
        and not is_noise_publication(cand)
        and is_downloadable_candidate(cand)
    ]
    if target_count <= 0:
        selected = sorted(clean, key=lambda cand: candidate_rank(cand, query_context), reverse=True)
        return CandidateSelection(
            selected=selected,
            rejected=[],
            report={
                "mode": "query_relevance_then_metadata",
                "query_context": query_context,
                "input_count": len(candidates),
                "selected_count": len(selected),
            },
        )

    pool_limit = max(target_count, target_count * max(1, int(pool_factor)))
    if max_pool_count is not None and max_pool_count > 0:
        pool_limit = min(pool_limit, max(target_count, int(max_pool_count)))
    ranked_pool = sorted(clean, key=lambda cand: candidate_rank(cand, query_context), reverse=True)[:pool_limit]
    selected = ranked_pool[:target_count]

    selected_ids = {candidate_identity(cand) for cand in selected}
    rejected: list[dict[str, Any]] = []
    for cand in ranked_pool:
        if candidate_identity(cand) not in selected_ids:
            rejected.append({
                "identity": candidate_identity(cand),
                "title": str(getattr(cand, "title", "") or ""),
                "source": candidate_source(cand),
                "reason": "not selected within target count",
                "relevance": query_relevance_signal(cand, query_context),
            })

    report: dict[str, Any] = {
        "mode": "query_relevance_then_metadata",
        "query_context": query_context,
        "input_count": len(candidates),
        "eligible_count": len(clean),
        "pool_limit": pool_limit,
        "pool_count": len(ranked_pool),
        "target_count": target_count,
        "selected_count": len(selected),
    }
    return CandidateSelection(selected=selected, rejected=rejected, report=report)
