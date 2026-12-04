from __future__ import annotations

import gc
import json
from typing import Any, Sequence

from orca_openclaw.literature.paperqa_pipeline.candidate_selector import (
    candidate_source,
    is_strong_downloadable_candidate,
    query_relevance_signal,
)
from orca_openclaw.literature.paperqa_pipeline.downloader_legacy import Candidate, candidate_identity


LLM_REVIEW_CANDIDATE_LIMIT = 50
LLM_REVIEW_INPUT_CHAR_LIMIT = 28_000
LLM_REVIEW_QUERY_CHAR_LIMIT = 2_000


def _compact_text(value: Any, limit: int) -> str:
    return " ".join(str(value or "").split())[:limit]


def _sentence_transformer_name(configured_name: str) -> str:
    name = str(configured_name or "").strip()
    return name[3:] if name.startswith("st-") else name


def _embedding_order(
    candidates: Sequence[Candidate],
    *,
    query: str,
    model_name: str,
) -> tuple[list[Candidate], dict[str, float]]:
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(
        _sentence_transformer_name(model_name),
        device="cpu",
        local_files_only=True,
    )
    texts = [
        " ".join(
            part
            for part in (
                str(getattr(candidate, "title", "") or ""),
                str(getattr(candidate, "venue", "") or ""),
                str(getattr(candidate, "work_type", "") or ""),
            )
            if part
        )
        for candidate in candidates
    ]
    vectors = model.encode(
        [query, *texts],
        batch_size=32,
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    scores = vectors[1:] @ vectors[0]
    ranked_indices = sorted(range(len(candidates)), key=lambda index: (float(scores[index]), -index), reverse=True)
    score_by_identity = {
        candidate_identity(candidates[index]): round(float(scores[index]), 6)
        for index in range(len(candidates))
    }
    del vectors, scores, model
    gc.collect()
    return [candidates[index] for index in ranked_indices], score_by_identity


def _parse_selected_indices(content: str, *, candidate_count: int) -> list[int]:
    """Parse the small structured response without treating prose as data."""
    if not isinstance(content, str) or not content.strip():
        raise ValueError("candidate reranker returned no JSON content")

    text = content.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        opening = lines[0].strip().lower()
        if len(lines) < 3 or opening not in {"```", "```json"} or lines[-1].strip() != "```":
            raise ValueError("candidate reranker returned an invalid JSON code fence")
        text = "\n".join(lines[1:-1]).strip()

    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError("candidate reranker returned invalid JSON") from exc

    # Some OpenAI-compatible providers wrap an otherwise valid structured
    # response. Accept only a chain of single-key JSON objects, not prose or a
    # best-effort search for JSON embedded in arbitrary text.
    while isinstance(payload, dict) and "selected_indices" not in payload and len(payload) == 1:
        payload = next(iter(payload.values()))
    if not isinstance(payload, dict):
        raise ValueError("candidate reranker JSON must be an object")

    raw_indices = payload.get("selected_indices")
    if not isinstance(raw_indices, list):
        raise ValueError("candidate reranker did not return selected_indices")

    selected: list[int] = []
    for value in raw_indices:
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("candidate reranker returned a non-integer index")
        if value < 0 or value >= candidate_count:
            raise ValueError("candidate reranker returned an out-of-range index")
        if value not in selected:
            selected.append(value)
    return selected


def _llm_selected_indices(
    candidates: Sequence[Candidate],
    *,
    query: str,
    model: str,
    api_base: str,
    api_key: str,
    temperature: float,
    timeout_seconds: int,
) -> tuple[list[int], int]:
    from litellm import completion

    reviewed_candidates = list(candidates)[:LLM_REVIEW_CANDIDATE_LIMIT]
    candidate_rows = [
        {
            "index": index,
            "title": _compact_text(getattr(candidate, "title", ""), 220),
            "source": _compact_text(candidate_source(candidate), 96),
            "year": getattr(candidate, "year", None),
            "work_type": _compact_text(getattr(candidate, "work_type", ""), 40),
            "pdf_endpoint_available": is_strong_downloadable_candidate(candidate),
        }
        for index, candidate in enumerate(reviewed_candidates)
    ]
    system_prompt = (
        f'Return JSON immediately: {{"selected_indices":[integer,...]}}. '
        "Use only the supplied metadata and return directly relevant candidates, best first. "
        "This is a relevance filter, not a request to rank every item: a broad shared topic is insufficient. "
        "For equally relevant candidates, prefer one with a PDF endpoint, but never select an off-topic item for access alone. "
        "Return an empty list when no title directly helps answer the query. Do not explain."
    )
    prompt_payload = {
        "query": _compact_text(query, LLM_REVIEW_QUERY_CHAR_LIMIT),
        "candidates": candidate_rows,
    }
    user_prompt = json.dumps(prompt_payload, ensure_ascii=False, separators=(",", ":"))
    while candidate_rows and len(system_prompt) + len(user_prompt) > LLM_REVIEW_INPUT_CHAR_LIMIT:
        candidate_rows.pop()
        user_prompt = json.dumps(prompt_payload, ensure_ascii=False, separators=(",", ":"))
    if len(system_prompt) + len(user_prompt) > LLM_REVIEW_INPUT_CHAR_LIMIT:
        raise ValueError("candidate reranker input exceeds its character limit")

    completion_options: dict[str, Any] = {}
    if model.strip().lower().startswith("deepseek/"):
        # DeepSeek's thinking mode can consume the entire small output budget
        # before emitting the requested JSON. The configured endpoint supports
        # this OpenAI-compatible request field directly.
        completion_options["extra_body"] = {"thinking": {"type": "disabled"}}

    response = completion(
        model=model,
        api_base=api_base,
        api_key=api_key,
        # This is the only remote model call in candidate selection. The
        # configured chemistry model can legitimately need more than 90 s for
        # a 50-title review, so do not turn a slow valid review into a false
        # empty literature result.
        timeout=min(180, max(10, timeout_seconds)),
        temperature=temperature,
        max_tokens=1200,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        **completion_options,
    )
    choice = response.choices[0]
    if str(getattr(choice, "finish_reason", "") or "").lower() == "length":
        raise ValueError("candidate reranker response was truncated")
    return (
        _parse_selected_indices(choice.message.content, candidate_count=len(candidate_rows)),
        len(candidate_rows),
    )


def rerank_literature_candidates(
    candidates: Sequence[Candidate],
    query: str,
    *,
    embedding_model: str,
    llm_model: str,
    api_base: str,
    api_key: str,
    temperature: float,
    timeout_seconds: int,
) -> tuple[list[Candidate], dict[str, Any]]:
    """Run one bounded local pre-rank and, when configured, one LLM selection."""
    if not api_key:
        raise RuntimeError("PaperQA candidate reranker API key is unavailable.")

    semantic_pool = list(candidates)[:80]
    ranked = semantic_pool
    semantic_scores: dict[str, float] = {}
    embedding_error = ""
    try:
        ranked, semantic_scores = _embedding_order(
            semantic_pool,
            query=query,
            model_name=embedding_model,
        )
    except Exception as exc:
        embedding_error = f"{type(exc).__name__}: {exc}"[:500]

    # Keep the only LLM call bounded while giving it enough alternatives when
    # many discovery records do not lead to usable full text.
    ranked = ranked[:LLM_REVIEW_CANDIDATE_LIMIT]
    semantic_scores = {
        candidate_identity(candidate): semantic_scores[candidate_identity(candidate)]
        for candidate in ranked
        if candidate_identity(candidate) in semantic_scores
    }
    lexical_evidence = {
        candidate_identity(candidate): query_relevance_signal(candidate, query)
        for candidate in ranked
    }

    try:
        selected_indices, reviewed_candidate_count = _llm_selected_indices(
            ranked,
            query=query,
            model=llm_model,
            api_base=api_base,
            api_key=api_key,
            temperature=temperature,
            timeout_seconds=timeout_seconds,
        )
    except Exception as exc:
        raise RuntimeError(
            "Literature candidate review failed before any papers were selected: "
            f"{type(exc).__name__}: {exc}"
        ) from exc

    selected = [ranked[index] for index in selected_indices]
    return selected, {
        "selection_method": "llm",
        "review_candidate_pool_count": len(ranked),
        "reviewed_candidate_count": reviewed_candidate_count,
        "llm_selected_count": len(selected),
        "selected_identities": [candidate_identity(candidate) for candidate in selected],
        "lexical_evidence": lexical_evidence,
        "semantic_cosine": semantic_scores,
        "embedding_error": embedding_error,
        "llm_used": True,
    }
