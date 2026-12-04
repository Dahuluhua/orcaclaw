# orca_openclaw/tools/literature_tools.py
from __future__ import annotations

import asyncio
import json
import os
import sys
import time
import traceback
from pathlib import Path
from typing import Any, Optional, Sequence

from orca_openclaw.core import background_tasks
from orca_openclaw.core.background_task_envelope import make_background_task_envelope
from orca_openclaw.core.run_store import write_registered_artifact, write_registered_artifact_json
from orca_openclaw.core.run_store import run_exists
from orca_openclaw.core.tool_result import artifact, result
from orca_openclaw.literature.paperqa_config import (
    INGEST_FRESHNESS_SECONDS,
    MAX_TOOL_TARGET_PAPERS,
    clamp_target_papers,
    list_literature_libraries,
    load_literature_runtime_config,
)
from orca_openclaw.literature.paperqa_service import BOUNDARY

MAX_GUIDANCE_CHARS = 6_000
MAX_PROMPT_SOURCES = 12
MAX_PROMPT_EVIDENCE = 6
MAX_STORED_EVIDENCE = 24
MAX_SEARCH_QUERIES = 4
MAX_SEARCH_QUERY_CHARS = 500


def _preview(text: Any, limit: int = MAX_GUIDANCE_CHARS) -> tuple[str, bool]:
    clean = str(text or "")
    return (clean, False) if len(clean) <= limit else (clean[:limit].rstrip() + "\n[full answer is in the registered artifact]", True)


def _clean_evidence(value: Any) -> list[dict[str, str]]:
    if not isinstance(value, list):
        return []
    evidence: list[dict[str, str]] = []
    for raw in value[:MAX_STORED_EVIDENCE]:
        if not isinstance(raw, dict):
            continue
        item = {
            key: " ".join(str(raw.get(key) or "").split())[:limit]
            for key, limit in (
                ("context_id", 80),
                ("source", 600),
                ("chunk", 240),
                ("pages", 80),
                ("excerpt", 800),
            )
            if str(raw.get(key) or "").strip()
        }
        if item.get("context_id") and item.get("excerpt"):
            evidence.append(item)
    return evidence


def _debug_log_path(run_id: str) -> Path:
    from orca_openclaw.core.run_store import require_existing_run

    return require_existing_run(run_id) / "logs" / "literature_tool.trace.jsonl"


def trace_event(event: str, **data: Any) -> None:
    run_id = str(data.get("run_id") or "").strip()
    if not run_id or not run_exists(run_id):
        return
    try:
        path = _debug_log_path(run_id)
        payload = {"event": event, "ts": time.time(), "pid": os.getpid(), **data}
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(payload, ensure_ascii=False, default=str) + "\n")
            f.flush()
    except Exception:
        pass


def trace_exception(event: str, exc: BaseException, **data: Any) -> None:
    trace_event(event, error_type=type(exc).__name__, error=str(exc), traceback=traceback.format_exc(), **data)



def _artifact_stem(prefix: str) -> str:
    """Return a compact unique artifact stem for literature outputs.

    Kept local to this tool module so background worker result finalization can
    write prompt-facing artifacts without depending on worker internals.
    """
    safe = "".join(ch if ch.isalnum() or ch in {"_", "-"} else "_" for ch in str(prefix or "artifact"))
    stamp = time.strftime("%Y%m%d_%H%M%S", time.gmtime())
    return f"{safe}_{stamp}_{os.getpid()}"


def _run_async_from_sync(coro: Any) -> Any:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro)
    raise RuntimeError("Cannot call synchronous literature wrapper from an active event loop; use the async tool wrapper instead.")


def list_literature_libraries_tool() -> dict:
    try:
        data = list_literature_libraries()
        return result("completed", "Listed available PaperQA literature libraries.", **data)
    except Exception as exc:
        trace_exception("list_literature_libraries_tool.failed", exc)
        return result("failed", f"Failed to list PaperQA literature libraries: {exc}")


def _literature_query_task_key(*, question: str, library: Optional[str]) -> str:
    import hashlib
    index_revision = "unavailable"
    try:
        paths = load_literature_runtime_config(library=library, create_dirs=False).library_paths
        revisions = []
        for path in (paths.state_file, paths.staging_manifest):
            stat = path.stat()
            revisions.append((path.name, stat.st_mtime_ns, stat.st_size))
        index_revision = revisions
    except (FileNotFoundError, OSError, ValueError):
        pass
    payload = json.dumps(
        {"question": question, "library": library or "", "index_revision": index_revision},
        ensure_ascii=False,
        sort_keys=True,
    )
    return hashlib.sha1(payload.encode("utf-8", errors="replace")).hexdigest()


def _literature_ingest_task_key(*, queries: Sequence[str], library: Optional[str], target_papers: int, year_from: Optional[int], year_to: Optional[int], venue: Optional[str]) -> str:
    import hashlib
    payload = json.dumps(
        {
            "queries": list(queries),
            "library": library or "",
            "target_papers": target_papers,
            "year_from": year_from,
            "year_to": year_to,
            "venue": venue or "",
            "freshness_bucket": int(time.time() // INGEST_FRESHNESS_SECONDS),
        },
        ensure_ascii=False,
        sort_keys=True,
    )
    return hashlib.sha1(payload.encode("utf-8", errors="replace")).hexdigest()


def _finalize_literature_query_payload(
    payload: dict[str, Any],
    *,
    question_text: str,
    run_id: Optional[str],
    library: Optional[str],
    literature_query_id: str,
) -> dict:
    answer = str(payload.get("answer") or "")
    paperqa_status = str(payload.get("paperqa_status") or "").strip().casefold()
    try:
        used_context_count = max(0, int(payload.get("used_context_count") or 0))
        retrieved_paper_count = max(0, int(payload.get("retrieved_paper_count") or 0))
        retrieved_context_count = max(0, int(payload.get("retrieved_context_count") or 0))
    except (TypeError, ValueError):
        return result("failed", "PaperQA returned invalid structured retrieval information.", run_id=run_id, boundary=BOUNDARY, literature_query_id=literature_query_id)
    if paperqa_status not in {"success", "fail", "truncated", "unsure"}:
        return result("failed", "PaperQA returned no recognized structured completion status.", run_id=run_id, boundary=BOUNDARY, literature_query_id=literature_query_id)
    has_cited_evidence = used_context_count > 0
    # Persist the full answer below, but keep the prompt-facing result bounded.
    sources = [str(src) for src in payload.get("sources") or [] if str(src).strip()]
    evidence = _clean_evidence(payload.get("evidence"))
    library_name = str(payload.get("library") or library or "")
    debug_dir = str(payload.get("_debug_dir") or "")
    artifacts = []
    if run_id:
        try:
            stem = _artifact_stem("literature_guidance")
            md_relpath = f"literature/{stem}.md"
            json_relpath = f"literature/{stem}.json"
            evidence_lines = "\n".join(
                f"- `{item['context_id']}` — {item.get('source') or 'unknown source'}"
                f"{'; ' + item['chunk'] if item.get('chunk') else ''}: {item['excerpt']}"
                for item in evidence
            ) or "No used-context excerpts were returned."
            md = "\n\n".join([
                "# Literature Guidance",
                "## Library\n\n" + (library_name or "default"),
                "## Question\n\n" + question_text,
                "## Answer\n\n" + answer,
                "## Sources\n\n" + ("\n".join(f"- {s}" for s in sources) if sources else "No sources were extracted from the PaperQA response."),
                "## Evidence Used\n\n" + evidence_lines,
                "## Boundary\n\n" + str(payload.get("boundary") or BOUNDARY),
            ])
            item = write_registered_artifact(run_id, kind="literature_guidance", relpath=md_relpath, content=md, name=f"{stem}.md")
            write_registered_artifact_json(
                run_id,
                kind="literature_guidance_raw",
                relpath=json_relpath,
                data={
                    "library": library_name,
                    "question": question_text,
                    "answer": answer,
                    "sources": sources,
                    "evidence": evidence,
                    "paperqa_status": paperqa_status,
                    "retrieved_paper_count": retrieved_paper_count,
                    "retrieved_context_count": retrieved_context_count,
                    "used_context_count": used_context_count,
                    "has_cited_evidence": has_cited_evidence,
                    "boundary": str(payload.get("boundary") or BOUNDARY),
                    "debug_dir": debug_dir,
                    "literature_query_id": literature_query_id,
                    "raw": payload.get("raw") or {},
                },
                name=f"{stem}.json",
            )
            artifacts.append(artifact(item["kind"], item["relpath"], item.get("name")))
        except Exception as exc:
            trace_exception("query_literature_guidance_tool.artifact_write_failed", exc, run_id=run_id)
            return result("failed", f"PaperQA literature guidance completed, but artifact registration failed: {exc}", run_id=run_id, boundary=BOUNDARY, literature_query_id=literature_query_id)
    answer_preview, answer_truncated = _preview(answer)
    data = {
        "library": library_name,
        "answer": answer_preview,
        "answer_truncated": answer_truncated,
        "sources": sources[:MAX_PROMPT_SOURCES],
        "evidence": [
            {**item, "excerpt": item.get("excerpt", "")[:350]}
            for item in evidence[:MAX_PROMPT_EVIDENCE]
        ],
        "source_count": len(sources),
        "paperqa_status": paperqa_status,
        "retrieved_paper_count": retrieved_paper_count,
        "retrieved_context_count": retrieved_context_count,
        "used_context_count": used_context_count,
        "has_cited_evidence": has_cited_evidence,
        "boundary": str(payload.get("boundary") or BOUNDARY),
        "literature_query_id": literature_query_id,
    }
    if paperqa_status == "success" and has_cited_evidence:
        return result("completed", "Retrieved cited local literature guidance using PaperQA.", run_id=run_id, artifacts=artifacts, **data)
    if paperqa_status == "fail":
        summary = "PaperQA failed while answering the literature query."
    elif paperqa_status == "truncated":
        summary = "PaperQA stopped before completing the literature query."
    elif not has_cited_evidence:
        summary = (
            "PaperQA returned no cited local literature evidence for this query. "
            "Revise the English search terms, ingest a small focused paper set, then query the updated library."
        )
        data["hint"] = "Call ingest_literature_papers with focused English queries, then call query_literature_guidance again."
    else:
        summary = "PaperQA did not return a successful literature answer."
    return result("failed", summary, run_id=run_id, artifacts=artifacts, **data)


async def query_literature_guidance_tool(
    question: Optional[str] = None,
    run_id: str = "",
    library: Optional[str] = None,
    literature_query_id: Optional[str] = None,
) -> dict:
    """Start or inspect one PaperQA query through the core background runner."""

    if not run_id or not run_exists(run_id):
        return result("failed", "A current initialized ORCA run is required for PaperQA background work. Call create_orca_run first.")
    t0 = time.perf_counter()
    question_text = (question or "").strip()

    if literature_query_id:
        task_state = background_tasks.inspect(run_id, literature_query_id)
        state = background_tasks.normalize_task_state(task_state.get("state"))
        task_input = {}
        try:
            input_file = task_state.get("input_file")
            if input_file:
                task_input = json.loads(Path(str(input_file)).read_text(encoding="utf-8"))
        except Exception:
            task_input = {}
        question_text = question_text or str(task_input.get("question") or "")
        library = library or task_input.get("library")
        if background_tasks.task_state_is_active(state):
            return result(
                "observed",
                "PaperQA literature guidance is still running; its terminal result will be sent to this Session.",
                run_id=run_id,
                literature_query_id=literature_query_id,
                state=background_tasks.normalize_task_state(state),
            )
        if state == "completed":
            raw = background_tasks.read_result(run_id, literature_query_id)
            payload = raw.get("payload") or {}
            if not isinstance(payload, dict):
                return result("failed", "PaperQA worker returned a non-dict payload.", run_id=run_id, boundary=BOUNDARY, literature_query_id=literature_query_id)
            payload["_debug_dir"] = str(Path(str(task_state.get("output_file") or "")).parent) if task_state.get("output_file") else ""
            out = _finalize_literature_query_payload(payload, question_text=question_text, run_id=run_id, library=library, literature_query_id=literature_query_id)
            trace_event("query_literature_guidance_tool.return_ready", run_id=run_id, sec=round(time.perf_counter() - t0, 3), status=out.get("status"), literature_query_id=literature_query_id)
            return out
        if state == "failed":
            raw = background_tasks.read_result(run_id, literature_query_id)
            return result(
                "failed",
                f"PaperQA literature guidance worker failed: {raw.get('error_type') or task_state.get('error_type')}: {raw.get('error') or task_state.get('error')}",
                run_id=run_id,
                boundary=BOUNDARY,
                literature_query_id=literature_query_id,
                debug_dir=str(Path(str(task_state.get("output_file") or "")).parent) if task_state.get("output_file") else "",
            )
        if state == "cancelled":
            return result("failed", "PaperQA literature query background task was cancelled.", run_id=run_id, boundary=BOUNDARY, literature_query_id=literature_query_id)
        return result("failed", "No PaperQA literature query state was found for this literature_query_id.", run_id=run_id, boundary=BOUNDARY, literature_query_id=literature_query_id)

    trace_event("query_literature_guidance_tool.start", run_id=run_id, question_len=len(question_text), library=library, execution_mode="background_task")
    if not question_text:
        return result("failed", "Literature guidance question is required unless literature_query_id is provided.", run_id=run_id, boundary=BOUNDARY)
    if len(question_text) > 4_000:
        return result("failed", "Literature guidance question must be 4000 characters or fewer.", run_id=run_id, boundary=BOUNDARY)

    query_key = _literature_query_task_key(question=question_text, library=library)
    base_task_id = background_tasks.task_id_for("paperqa_query", query_key)
    base_state = background_tasks.inspect(run_id, base_task_id)
    if background_tasks.normalize_task_state(base_state.get("state")) == "failed" and base_state.get("error_type") == "WorkerExitedWithoutResult":
        query_key = f"{query_key}:retry:{int(time.time())}"
    task_state = background_tasks.start_once(
        run_id=run_id,
        kind="paperqa_query",
        task_key=query_key,
        worker_module="orca_openclaw.literature.paperqa_worker_once",
        payload={"question": question_text, "library": library},
    )
    literature_query_id = str(task_state.get("task_id") or background_tasks.task_id_for("paperqa_query", query_key))
    if background_tasks.normalize_task_state(task_state.get("state")) == "completed":
        raw = background_tasks.read_result(run_id, literature_query_id)
        payload = raw.get("payload") or {}
        if isinstance(payload, dict):
            payload["_debug_dir"] = str(Path(str(task_state.get("output_file") or "")).parent) if task_state.get("output_file") else ""
            return _finalize_literature_query_payload(payload, question_text=question_text, run_id=run_id, library=library, literature_query_id=literature_query_id)
    if background_tasks.normalize_task_state(task_state.get("state")) == "cancelled":
        return result("failed", "PaperQA literature query background task was cancelled.", run_id=run_id, boundary=BOUNDARY, literature_query_id=literature_query_id)
    if background_tasks.normalize_task_state(task_state.get("state")) == "failed":
        raw = background_tasks.read_result(run_id, literature_query_id)
        return result(
            "failed",
            f"PaperQA literature guidance worker failed: {raw.get('error_type') or task_state.get('error_type')}: {raw.get('error') or task_state.get('error')}",
            run_id=run_id,
            boundary=BOUNDARY,
            literature_query_id=literature_query_id,
            debug_dir=str(Path(str(task_state.get("output_file") or "")).parent) if task_state.get("output_file") else "",
        )
    return result(
        "observed",
        "PaperQA literature guidance was accepted; its terminal result will be sent to this Session.",
        run_id=run_id,
        literature_query_id=literature_query_id,
        state=str(task_state.get("state") or "running"),
        background_task=make_background_task_envelope(
            task_id=literature_query_id,
            kind="paperqa_query",
            state=str(task_state.get("state") or "running"),
            first_tool="query_literature_guidance",
            id_arg_name="literature_query_id",
            run_id=run_id,
            label="PaperQA literature query",
            end_turn=False,
        ),
    )


def _finalize_literature_ingest_payload(payload: dict[str, Any], *, run_id: Optional[str], library: Optional[str], queries: Sequence[str], literature_ingest_id: str) -> dict:
    if payload.get("status") == "failed":
        return result("failed", str(payload.get("summary") or "ingest_literature_papers failed."), run_id=run_id, hint=payload.get("hint"), non_english_queries=payload.get("non_english_queries"), literature_ingest_id=literature_ingest_id)
    debug_dir = str(payload.get("_debug_dir") or "")
    raw = payload.pop("_raw", {}) if isinstance(payload, dict) else {}
    payload.pop("_debug_dir", None)
    artifacts = []
    if run_id:
        try:
            stem = _artifact_stem("literature_ingest")
            md_relpath = f"literature/{stem}.md"
            json_relpath = f"literature/{stem}.json"
            papers = payload.get("papers") or []
            unavailable = list(payload.get("selected_but_unavailable") or [])[:MAX_PROMPT_SOURCES]
            paper_lines = "\n".join(f"- {p.get('title', '')} ({p.get('year') or 'n.d.'}) — {p.get('source', 'unknown source')} [{p.get('status', 'usable')}]" for p in papers) or "No usable papers were returned."
            sections = [
                "# Literature Ingest",
                "## Library\n\n" + str(payload.get("library") or library or "default"),
                "## Queries Used\n\n" + "\n".join(f"- {q}" for q in payload.get("queries_used") or queries),
                "## Papers\n\n" + paper_lines,
            ]
            if unavailable:
                unavailable_lines = "\n".join(
                    f"- {item.get('title', '')} ({item.get('year') or 'n.d.'}; DOI: {item.get('doi') or 'not supplied'}) — {item.get('reason', '')}"
                    for item in unavailable
                )
                sections.append(
                    "## Selected Metadata Candidates Not Downloaded\n\n"
                    "These records are discovery metadata only. They were not indexed and are not cited evidence.\n\n"
                    + unavailable_lines
                )
            sections.append("## Index\n\n" + json.dumps(payload.get("index") or {}, ensure_ascii=False, indent=2))
            md = "\n\n".join(sections)
            item = write_registered_artifact(run_id, kind="literature_ingest", relpath=md_relpath, content=md, name=f"{stem}.md")
            raw_data = {"prompt_facing": payload, "raw": raw, "debug_dir": debug_dir, "literature_ingest_id": literature_ingest_id}
            write_registered_artifact_json(run_id, kind="literature_ingest_raw", relpath=json_relpath, data=raw_data, name=f"{stem}.json")
            artifacts.append(artifact(item["kind"], item["relpath"], item.get("name")))
        except Exception as exc:
            trace_exception("ingest_literature_papers_tool.artifact_write_failed", exc, run_id=run_id)
            return result("failed", f"PaperQA literature ingest completed, but artifact registration failed: {exc}", run_id=run_id, literature_ingest_id=literature_ingest_id)
    index = payload.get("index") or {}
    found_count = int(payload.get("usable_count") or 0)
    downloaded_count = int(payload.get("new_downloaded_count") or 0)
    indexed_count = int(index.get("indexed_total") or 0)
    target_reached = bool(payload.get("target_reached"))
    unavailable = list(payload.get("selected_but_unavailable") or [])[:MAX_PROMPT_SOURCES]
    summary = (
        f"Found {found_count} usable papers, downloaded {downloaded_count} new files, and the PaperQA index contains "
        f"{indexed_count} papers. The requested download target was {'reached' if target_reached else 'not reached'}. "
    )
    if unavailable:
        summary += f"{len(unavailable)} query-relevant metadata candidates were selected but could not be downloaded. "
    summary += "Query the updated library to obtain a cited answer before using papers in a scientific decision."
    prompt_payload = {
        "library": payload.get("library") or library,
        "queries_used": payload.get("queries_used") or list(queries),
        "filters": payload.get("filters") or {},
        "target_papers": payload.get("target_papers"),
        "found_count": found_count,
        "downloaded_count": downloaded_count,
        "indexed_count": indexed_count,
        "target_reached": target_reached,
        "index_updated": bool(index.get("updated")),
        "hint": (
            "Use the returned title or DOI to search for an accessible version; these metadata records are not cited evidence."
            if unavailable
            else "Call query_literature_guidance with the unresolved scientific question and this library."
        ),
    }
    prompt_payload["papers"] = list(payload.get("papers") or [])[:MAX_PROMPT_SOURCES]
    if unavailable:
        prompt_payload["selected_but_unavailable"] = unavailable
        prompt_payload["selected_but_unavailable_note"] = str(
            payload.get("selected_but_unavailable_note")
            or "Discovery metadata only: these papers were not downloaded or indexed and are not cited evidence."
        )
    return result("completed", summary, run_id=run_id, artifacts=artifacts, literature_ingest_id=literature_ingest_id, **prompt_payload)


async def ingest_literature_papers_tool(
    search_queries: Optional[Sequence[str] | str] = None,
    run_id: str = "",
    library: Optional[str] = None,
    target_papers: int = MAX_TOOL_TARGET_PAPERS,
    year_from: Optional[int] = None,
    year_to: Optional[int] = None,
    venue: Optional[str] = None,
    literature_ingest_id: Optional[str] = None,
) -> dict:
    if not run_id or not run_exists(run_id):
        return result("failed", "A current initialized ORCA run is required for PaperQA background work. Call create_orca_run first.")
    if literature_ingest_id:
        task_state = background_tasks.inspect(run_id, literature_ingest_id)
        state = background_tasks.normalize_task_state(task_state.get("state"))
        task_input = {}
        try:
            input_file = task_state.get("input_file")
            if input_file:
                task_input = json.loads(Path(str(input_file)).read_text(encoding="utf-8"))
        except Exception:
            task_input = {}
        queries = [str(q) for q in task_input.get("search_queries") or []]
        library = library or task_input.get("library")
        if background_tasks.task_state_is_active(state):
            return result(
                "observed",
                "PaperQA literature ingest is still running; its terminal result will be sent to this Session.",
                run_id=run_id,
                literature_ingest_id=literature_ingest_id,
                state=background_tasks.normalize_task_state(state),
            )
        if state == "completed":
            raw = background_tasks.read_result(run_id, literature_ingest_id)
            payload = raw.get("payload") or {}
            if not isinstance(payload, dict):
                return result("failed", "PaperQA ingest worker returned a non-dict payload.", run_id=run_id, literature_ingest_id=literature_ingest_id)
            payload["_debug_dir"] = str(Path(str(task_state.get("output_file") or "")).parent) if task_state.get("output_file") else ""
            return _finalize_literature_ingest_payload(payload, run_id=run_id, library=library, queries=queries, literature_ingest_id=literature_ingest_id)
        if state == "failed":
            raw = background_tasks.read_result(run_id, literature_ingest_id)
            return result("failed", f"PaperQA literature ingest worker failed: {raw.get('error_type') or task_state.get('error_type')}: {raw.get('error') or task_state.get('error')}", run_id=run_id, literature_ingest_id=literature_ingest_id, debug_dir=str(Path(str(task_state.get("output_file") or "")).parent) if task_state.get("output_file") else "")
        if state == "cancelled":
            return result("failed", "PaperQA literature ingest background task was cancelled.", run_id=run_id, literature_ingest_id=literature_ingest_id)
        return result("failed", "No PaperQA literature ingest state was found for this literature_ingest_id.", run_id=run_id, literature_ingest_id=literature_ingest_id)

    if isinstance(search_queries, str):
        queries = [search_queries]
    else:
        queries = [str(q) for q in (search_queries or [])]
    queries = [q.strip() for q in queries if q and q.strip()]
    if not queries:
        return result("failed", "ingest_literature_papers requires at least one English search query unless literature_ingest_id is provided.", run_id=run_id)
    if len(queries) > MAX_SEARCH_QUERIES or any(len(query) > MAX_SEARCH_QUERY_CHARS for query in queries):
        return result(
            "failed",
            f"Literature ingest accepts at most {MAX_SEARCH_QUERIES} queries of {MAX_SEARCH_QUERY_CHARS} characters each.",
            run_id=run_id,
        )

    effective_target = clamp_target_papers(target_papers)
    query_key = _literature_ingest_task_key(
        queries=queries,
        library=library,
        target_papers=effective_target,
        year_from=year_from,
        year_to=year_to,
        venue=venue,
    )
    task_state = background_tasks.start_once(
        run_id=run_id,
        kind="paperqa_ingest",
        task_key=query_key,
        worker_module="orca_openclaw.literature.paperqa_ingest_worker_once",
        payload={
            "search_queries": queries,
            "library": library,
            "target_papers": effective_target,
            "year_from": year_from,
            "year_to": year_to,
            "venue": venue,
        },
    )
    literature_ingest_id = str(task_state.get("task_id") or background_tasks.task_id_for("paperqa_ingest", query_key))
    if background_tasks.normalize_task_state(task_state.get("state")) == "completed":
        raw = background_tasks.read_result(run_id, literature_ingest_id)
        payload = raw.get("payload") or {}
        if isinstance(payload, dict):
            payload["_debug_dir"] = str(Path(str(task_state.get("output_file") or "")).parent) if task_state.get("output_file") else ""
            return _finalize_literature_ingest_payload(payload, run_id=run_id, library=library, queries=queries, literature_ingest_id=literature_ingest_id)
    if background_tasks.normalize_task_state(task_state.get("state")) == "failed":
        raw = background_tasks.read_result(run_id, literature_ingest_id)
        return result("failed", f"PaperQA literature ingest worker failed: {raw.get('error_type') or task_state.get('error_type')}: {raw.get('error') or task_state.get('error')}", run_id=run_id, literature_ingest_id=literature_ingest_id, debug_dir=str(Path(str(task_state.get("output_file") or "")).parent) if task_state.get("output_file") else "")
    if background_tasks.normalize_task_state(task_state.get("state")) == "cancelled":
        return result("failed", "PaperQA literature ingest background task was cancelled.", run_id=run_id, literature_ingest_id=literature_ingest_id)
    return result(
        "observed",
        "PaperQA literature ingest was accepted; its terminal result will be sent to this Session.",
        run_id=run_id,
        literature_ingest_id=literature_ingest_id,
        state=str(task_state.get("state") or "running"),
        background_task=make_background_task_envelope(
            task_id=literature_ingest_id,
            kind="paperqa_ingest",
            state=str(task_state.get("state") or "running"),
            first_tool="ingest_literature_papers",
            id_arg_name="literature_ingest_id",
            run_id=run_id,
            label="PaperQA literature ingest",
            end_turn=False,
        ),
    )


def query_literature_guidance_tool_sync(
    question: Optional[str] = None,
    run_id: str = "",
    library: Optional[str] = None,
    literature_query_id: Optional[str] = None,
) -> dict:
    return _run_async_from_sync(query_literature_guidance_tool(question=question, run_id=run_id, library=library, literature_query_id=literature_query_id))


def ingest_literature_papers_tool_sync(
    search_queries: Sequence[str] | str,
    run_id: Optional[str] = None,
    library: Optional[str] = None,
    target_papers: int = MAX_TOOL_TARGET_PAPERS,
    year_from: Optional[int] = None,
    year_to: Optional[int] = None,
    venue: Optional[str] = None,
    literature_ingest_id: Optional[str] = None,
) -> dict:
    return _run_async_from_sync(ingest_literature_papers_tool(search_queries=search_queries, run_id=run_id, library=library, target_papers=target_papers, year_from=year_from, year_to=year_to, venue=venue, literature_ingest_id=literature_ingest_id))
