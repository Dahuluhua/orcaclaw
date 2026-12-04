from __future__ import annotations

import asyncio
import hashlib
import inspect
import json
import logging
import os
import re
import time
import traceback
from pathlib import Path
from typing import Any, Optional

from orca_openclaw.literature.paperqa_config import (
    LiteratureRuntimeConfig,
    load_literature_runtime_config,
)
from orca_openclaw.literature.paperqa_embedding import build_local_embedding_model
from orca_openclaw.literature.prompts import (
    LITERATURE_GUIDANCE_QA_PROMPT,
    LITERATURE_GUIDANCE_SYSTEM_PROMPT,
)

BOUNDARY = "Literature guidance is method/context guidance only. Final claims require current calculation outputs or experimental evidence."


def _write_jsonl(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False, default=str) + "\n")
        f.flush()


def _normalize_debug_dir(debug_dir: str | Path | None) -> Path | None:
    if debug_dir is None:
        raw = os.getenv("ORCA_OPENCLAW_PAPERQA_DEBUG_DIR")
        if not raw:
            return None
        debug_dir = raw
    try:
        return Path(debug_dir).expanduser().resolve()
    except Exception:
        return None


def trace_event(event: str, debug_dir: str | Path | None = None, **data: Any) -> None:
    payload = {"event": event, "ts": time.time(), "pid": os.getpid(), **data}
    local_dir = _normalize_debug_dir(debug_dir)
    if local_dir is not None:
        try:
            _write_jsonl(local_dir / "service.trace.jsonl", payload)
        except Exception:
            pass


def trace_exception(event: str, exc: BaseException, debug_dir: str | Path | None = None, **data: Any) -> None:
    trace_event(
        event,
        debug_dir=debug_dir,
        error_type=type(exc).__name__,
        error=str(exc),
        traceback=traceback.format_exc(),
        **data,
    )


def _short_hash(text: str) -> str:
    return hashlib.sha256((text or "").encode("utf-8", errors="ignore")).hexdigest()[:16]


class _SecretRedactionFilter(logging.Filter):
    def __init__(self, secrets: list[str]) -> None:
        super().__init__()
        self._secrets = [s for s in secrets if isinstance(s, str) and len(s) >= 8]

    def filter(self, record: logging.LogRecord) -> bool:
        if not self._secrets:
            return True
        try:
            message = record.getMessage()
            for secret in self._secrets:
                message = message.replace(secret, "[REDACTED_API_KEY]")
            record.msg = message
            record.args = ()
        except Exception:
            pass
        return True


_LOGGING_FILTER_INSTALLED = False
def _configure_literature_logging(secrets: list[str]) -> None:
    global _LOGGING_FILTER_INSTALLED
    os.environ.setdefault("TQDM_DISABLE", "1")
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    redactor = _SecretRedactionFilter(secrets)
    root_logger = logging.getLogger()
    if not _LOGGING_FILTER_INSTALLED:
        root_logger.addFilter(redactor)
        for handler in root_logger.handlers:
            handler.addFilter(redactor)
        _LOGGING_FILTER_INSTALLED = True

    for name in (
        "paperqa",
        "paperqa.agents",
        "paperqa.agents.main",
        "paperqa.agents.tools",
        "litellm",
        "LiteLLM",
        "httpx",
        "httpcore",
        "sentence_transformers",
        "transformers",
    ):
        logging.getLogger(name).setLevel(logging.WARNING)

def _supported_kwargs(cls: Any, kwargs: dict[str, Any]) -> dict[str, Any]:
    try:
        params = inspect.signature(cls).parameters
    except Exception:
        return kwargs
    return {k: v for k, v in kwargs.items() if k in params}


def normalize_paperqa_answer(text: str) -> str:
    """Normalize PaperQA output without removing its evidence citations."""
    if not text:
        return text
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _response_answer_candidates(response: Any) -> list[Any]:
    session = getattr(response, "session", None)
    return [
        getattr(session, "answer", None) if session is not None else None,
        getattr(response, "answer", None),
        getattr(response, "formatted_answer", None),
        getattr(response, "raw_answer", None),
    ]


def get_clean_answer(response: Any) -> str:
    if inspect.isawaitable(response) or isinstance(response, asyncio.Task):
        raise RuntimeError("PaperQA returned an awaitable response that was not awaited.")
    for candidate in _response_answer_candidates(response):
        if candidate:
            answer = normalize_paperqa_answer(str(candidate))
            if answer:
                return answer
    return ""


def get_response_facts(response: Any) -> tuple[str, set[str]]:
    """Return PaperQA's structured answer status and cited context IDs."""
    if inspect.isawaitable(response) or isinstance(response, asyncio.Task):
        raise RuntimeError("PaperQA returned an awaitable response that was not awaited.")
    status_obj = getattr(response, "status", None)
    paperqa_status = str(getattr(status_obj, "value", status_obj) or "").strip().casefold()
    if paperqa_status not in {"success", "fail", "truncated", "unsure"}:
        raise RuntimeError("PaperQA response did not include a recognized structured status.")
    session = getattr(response, "session", None)
    if session is None or not hasattr(session, "used_contexts"):
        raise RuntimeError("PaperQA response did not include structured cited-context information.")
    used_context_ids = {
        str(context_id).strip()
        for context_id in (getattr(session, "used_contexts", None) or set())
        if str(context_id).strip()
    }
    return paperqa_status, used_context_ids


def get_sources_from_response(response: Any, used_context_ids: Optional[set[str]] = None) -> list[str]:
    if used_context_ids is None:
        _, used_context_ids = get_response_facts(response)
    sources: list[str] = []
    seen: set[str] = set()
    session = getattr(response, "session", None)
    contexts = getattr(session, "contexts", None) if session is not None else None
    for ctx in contexts or []:
        context_id = str(getattr(ctx, "id", "") or "").strip()
        if context_id not in used_context_ids:
            continue
        text_obj = getattr(ctx, "text", None)
        doc = getattr(text_obj, "doc", None) if text_obj is not None else None
        if doc is None:
            doc = getattr(ctx, "doc", None)
        if doc is None:
            continue
        citation = str(getattr(doc, "citation", "") or "")
        citation = citation.replace("Unknown authors. ", "").replace("Unknown journal, Unknown year. ", "").strip()
        dockey = str(getattr(doc, "dockey", "") or "").strip()
        docname = str(getattr(doc, "docname", "") or "").strip()
        key = citation or docname or dockey
        if not key or key in seen:
            continue
        seen.add(key)
        sources.append(key)
    return sources


def get_used_evidence_from_response(
    response: Any,
    used_context_ids: Optional[set[str]] = None,
    *,
    excerpt_chars: int = 500,
) -> list[dict[str, str]]:
    """Return compact provenance for contexts the answer actually cited."""
    if used_context_ids is None:
        _, used_context_ids = get_response_facts(response)
    session = getattr(response, "session", None)
    contexts = getattr(session, "contexts", None) if session is not None else None
    evidence: list[dict[str, str]] = []
    for ctx in contexts or []:
        context_id = str(getattr(ctx, "id", "") or "").strip()
        if context_id not in used_context_ids:
            continue
        text_obj = getattr(ctx, "text", None)
        doc = getattr(text_obj, "doc", None) if text_obj is not None else None
        citation = str(getattr(doc, "citation", "") or "").strip()
        citation = citation.replace("Unknown authors. ", "").replace(
            "Unknown journal, Unknown year. ", ""
        ).strip()
        source = citation or str(getattr(doc, "docname", "") or getattr(doc, "dockey", "") or "").strip()
        chunk = str(getattr(text_obj, "name", "") or "").strip()
        excerpt = str(getattr(ctx, "context", "") or getattr(text_obj, "text", "") or "")
        excerpt = " ".join(excerpt.split())[: max(1, excerpt_chars)]
        item = {
            "context_id": context_id,
            "source": source,
            "chunk": chunk,
            "excerpt": excerpt,
        }
        pages = str(getattr(doc, "pages", "") or "").strip()
        if pages:
            item["pages"] = pages
        evidence.append(item)
    return evidence


def _resolve_api_key(runtime: LiteratureRuntimeConfig) -> tuple[str, str]:
    api_key_env = runtime.llm.api_key_env
    return str(os.getenv(api_key_env, "") or "").strip(), api_key_env


def _index_dir_has_files(path: Path) -> bool:
    try:
        return path.exists() and path.is_dir() and any(path.iterdir())
    except Exception:
        return False


def _ensure_query_inputs(runtime: LiteratureRuntimeConfig) -> None:
    paths = runtime.library_paths
    if not paths.staging_manifest.exists():
        raise FileNotFoundError(
            f"The selected literature library has no PaperQA staging manifest yet: {paths.name}. "
            "The library must be ingested before it can be queried."
        )
    index_dir = paths.pqa_home / ".pqa" / "indexes" / paths.index_name
    if not _index_dir_has_files(index_dir):
        raise FileNotFoundError(
            f"The selected literature library has no PaperQA index yet: {paths.name}. "
            "The library must be ingested before it can be queried."
        )


def build_settings(runtime: LiteratureRuntimeConfig, *, debug_dir: str | Path | None = None) -> Any:
    try:
        from paperqa import Settings
        from paperqa.settings import AgentSettings, AnswerSettings, IndexSettings, ParsingSettings, PromptSettings
    except Exception as exc:  # pragma: no cover - depends on optional extra
        raise ImportError("PaperQA is not installed. Install the literature optional dependencies first.") from exc

    llm = runtime.llm
    query = runtime.query
    paths = runtime.library_paths
    model_name = "openclaw-chat"
    api_key, api_key_env = _resolve_api_key(runtime)
    if not api_key:
        raise ValueError(
            "Literature QA config has an empty LLM API key. "
            f"Set environment variable {api_key_env!r} "
            "in the ORCA MCP server process environment."
        )

    _configure_literature_logging([api_key])

    openclaw_llm_config = {
        "model_list": [
            {
                "model_name": model_name,
                "litellm_params": {
                    "model": llm.model,
                    "api_base": llm.api_base,
                    "api_key": api_key,
                    "temperature": llm.temperature,
                    "timeout": llm.timeout_seconds,
                },
            }
        ]
    }

    paths.pqa_home.mkdir(parents=True, exist_ok=True)
    os.environ["PQA_HOME"] = str(paths.pqa_home)

    index_kwargs = {
        "name": paths.index_name,
        "paper_directory": paths.staging_dir,
        "manifest_file": paths.staging_manifest,
        "index_directory": paths.pqa_home / ".pqa" / "indexes",
        "sync_with_paper_directory": False,
    }
    index_settings = IndexSettings(**_supported_kwargs(IndexSettings, index_kwargs))

    agent_kwargs: dict[str, Any] = {
        "agent_llm": model_name,
        "agent_llm_config": openclaw_llm_config,
        "rebuild_index": False,
        "index": index_settings,
        "search_count": query.search_count,
    }
    agent_settings = AgentSettings(**_supported_kwargs(AgentSettings, agent_kwargs))

    answer_kwargs = {
        "evidence_k": query.evidence_k,
        "answer_max_sources": query.answer_max_sources,
        "answer_length": "about 350 words, shorter when the evidence is narrow",
        # The index already contains bounded chunks. Avoid a second LLM call for
        # every retrieved chunk; the answer model still selects and cites evidence.
        "evidence_skip_summary": True,
    }

    return Settings(
        llm=model_name,
        llm_config=openclaw_llm_config,
        summary_llm=model_name,
        summary_llm_config=openclaw_llm_config,
        embedding=runtime.embedding_model,
        embedding_config={"local_files_only": True},
        parsing=ParsingSettings(multimodal=False, use_doc_details=False),
        agent=agent_settings,
        answer=AnswerSettings(**_supported_kwargs(AnswerSettings, answer_kwargs)),
        prompts=PromptSettings(
            system=LITERATURE_GUIDANCE_SYSTEM_PROMPT,
            qa=LITERATURE_GUIDANCE_QA_PROMPT,
        ),
    )


async def _run_paperqa_query(query: str, settings: Any, *, debug_dir: str | Path | None = None) -> Any:
    """Run one bounded read-only query over the selected PaperQA index."""
    trace_event(
        "run_paperqa_query.enter",
        debug_dir=debug_dir,
        query_hash=_short_hash(query),
        query_len=len(query or ""),
        query_runner="paperqa.Docs.aquery",
    )
    try:
        from paperqa import Docs
        from paperqa.agents.models import AgentStatus, AnswerResponse
        from paperqa.agents.search import get_directory_index
    except Exception as exc:  # pragma: no cover
        raise ImportError("PaperQA is not installed. Install the literature optional dependencies first.") from exc
    # Construct the local embedding model once and pass it through both stages.
    embedding_model = build_local_embedding_model(settings.embedding)
    # The ToolSelector runner can spend its whole action budget repeatedly
    # reformulating a query even after relevant contexts have been gathered.
    # Search the local index once with the user's complete question, then use
    # PaperQA's own evidence retrieval and answer generation over those papers.
    # This keeps citation handling unchanged while avoiding uncited truncations.
    index = await get_directory_index(settings=settings, build=False)
    search_results = await index.query(
        query,
        top_n=settings.agent.search_count,
        field_subset=[field for field in index.fields if field != "year"],
    )
    docs = Docs()
    for search_result in search_results:
        if not search_result.docs:
            continue
        doc = next(iter(search_result.docs.values()))
        await docs.aadd_texts(
            texts=search_result.texts,
            doc=doc,
            settings=settings,
            embedding_model=embedding_model,
        )
    retrieved_paper_count = len(docs.docs)
    trace_event(
        "run_paperqa_query.search_done",
        debug_dir=debug_dir,
        retrieved_paper_count=retrieved_paper_count,
    )
    session = await docs.aquery(query, settings=settings, embedding_model=embedding_model)
    response = AnswerResponse(
        answer=session,
        status=AgentStatus.SUCCESS,
        stats={"retrieved_paper_count": str(retrieved_paper_count)},
    )
    trace_event(
        "run_paperqa_query.done",
        debug_dir=debug_dir,
        query_runner="paperqa.Docs.aquery",
        retrieved_paper_count=retrieved_paper_count,
        retrieved_context_count=len(response.session.contexts),
    )
    return response


async def ask_literature_guidance_async(
    question: str,
    *,
    config_path: Optional[str | Path] = None,
    library: Optional[str] = None,
    debug_dir: str | Path | None = None,
) -> dict[str, Any]:
    t0 = time.perf_counter()
    local_dir = _normalize_debug_dir(debug_dir)
    clean_question = (question or "").strip()
    if not clean_question:
        raise ValueError("Literature guidance question is required.")

    trace_event(
        "ask_literature_guidance_async.start",
        debug_dir=local_dir,
        question_len=len(clean_question),
        question_hash=_short_hash(clean_question),
        library=library,
        config_path=str(config_path) if config_path else None,
    )

    try:
        runtime = load_literature_runtime_config(config_path=config_path, library=library, create_dirs=False)
        _ensure_query_inputs(runtime)
        trace_event(
            "ask_literature_guidance_async.config_loaded",
            debug_dir=local_dir,
            sec=round(time.perf_counter() - t0, 3),
            library=runtime.selected_library,
            staging_manifest_exists=runtime.library_paths.staging_manifest.exists(),
        )

        settings = build_settings(runtime, debug_dir=local_dir)
        response = await _run_paperqa_query(clean_question, settings=settings, debug_dir=local_dir)
        paperqa_status, used_context_ids = get_response_facts(response)
        answer = get_clean_answer(response)
        sources = get_sources_from_response(response, used_context_ids)
        evidence = get_used_evidence_from_response(response, used_context_ids)
        try:
            retrieved_paper_count = max(0, int((getattr(response, "stats", None) or {}).get("retrieved_paper_count") or 0))
        except (TypeError, ValueError):
            retrieved_paper_count = 0
        retrieved_context_count = len(getattr(response.session, "contexts", None) or [])
        max_sources = runtime.query.answer_max_sources
        if max_sources > 0:
            sources = sources[:max_sources]
        out: dict[str, Any] = {
            "library": runtime.selected_library,
            "answer": answer,
            "sources": sources,
            "evidence": evidence,
            "boundary": BOUNDARY,
            "source_count": len(sources),
            "paperqa_status": paperqa_status,
            "retrieved_paper_count": retrieved_paper_count,
            "retrieved_context_count": retrieved_context_count,
            "used_context_count": len(used_context_ids),
            "has_cited_evidence": bool(used_context_ids),
        }
        trace_event(
            "ask_literature_guidance_async.done",
            debug_dir=local_dir,
            sec=round(time.perf_counter() - t0, 3),
            answer_len=len(answer),
            sources_len=len(sources),
            paperqa_status=paperqa_status,
            retrieved_paper_count=retrieved_paper_count,
            retrieved_context_count=retrieved_context_count,
            used_context_count=len(used_context_ids),
            library=runtime.selected_library,
        )
        return out
    except Exception as exc:
        trace_exception("ask_literature_guidance_async.failed", exc, debug_dir=local_dir, sec=round(time.perf_counter() - t0, 3))
        raise
