from __future__ import annotations

import json
import os
import time
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any, Optional, Sequence

from orca_openclaw.literature.paperqa_config import (
    INGEST_FRESHNESS_SECONDS,
    MAX_TOOL_TARGET_PAPERS,
    clamp_target_papers,
    load_literature_runtime_config,
)
from orca_openclaw.literature.paperqa_candidate_reranker import rerank_literature_candidates
from orca_openclaw.literature.paperqa_pipeline.common import (
    count_paperqa_manifest_rows,
    downloader_manifest_to_paperqa_manifest,
    ensure_library_dirs,
)
from orca_openclaw.literature.paperqa_pipeline.downloader_core import DownloadedPaper, download_papers
from orca_openclaw.literature.paperqa_pipeline.downloader_legacy import DEFAULT_EMAIL
from orca_openclaw.literature.paperqa_pipeline.index_core import build_or_update_index, read_existing_index_summary
from orca_openclaw.literature.paperqa_pipeline.ledger import PaperLedger


INGEST_RECEIPT_SCHEMA_VERSION = 2


def _looks_cjk(text: str) -> bool:
    return sum(1 for ch in str(text or "") if "\u4e00" <= ch <= "\u9fff") >= 3


def _clean_queries(queries: Sequence[str] | str | None) -> list[str]:
    if queries is None:
        return []
    if isinstance(queries, str):
        raw = [queries]
    else:
        raw = [str(q) for q in queries]
    out: list[str] = []
    seen: set[str] = set()
    for q in raw:
        text = str(q or "").strip()
        if not text:
            continue
        key = text.lower()
        if key not in seen:
            out.append(text)
            seen.add(key)
    return out


def _paper_status_for_prompt(status: str) -> str:
    status = str(status or "").strip().lower()
    if status in {"downloaded", "redownloaded"}:
        return "new"
    if status in {"skipped_existing", "duplicate_pdf", "indexed"}:
        return "existing"
    return status or "usable"


def _paper_for_prompt(paper: DownloadedPaper) -> dict[str, Any]:
    return {
        "title": str(paper.title or "").strip(),
        "source": str(paper.source or "unknown source").strip(),
        "year": paper.year,
        "status": _paper_status_for_prompt(paper.status),
    }


def _unique_papers(papers: Sequence[DownloadedPaper], limit: int) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    seen: set[str] = set()
    for paper in papers:
        title = str(paper.title or "").strip()
        if not title:
            continue
        key = title.lower()
        if key in seen:
            continue
        out.append(_paper_for_prompt(paper))
        seen.add(key)
        if limit > 0 and len(out) >= limit:
            break
    return out


def _jsonable(value: Any) -> Any:
    if isinstance(value, Path):
        return str(value)
    if is_dataclass(value):
        return _jsonable(asdict(value))
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(v) for v in value]
    return value


def _read_source_rows(source_manifest: Path) -> int:
    try:
        return count_paperqa_manifest_rows(source_manifest)
    except Exception:
        return 0


def _debug_dir_path(debug_dir: Optional[str | Path]) -> Path | None:
    if not debug_dir:
        return None
    return Path(debug_dir).expanduser().resolve()


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    except Exception:
        pass


def _receipt_scope(
    *,
    library: str,
    queries: Sequence[str],
    target_papers: int,
    year_from: Optional[int],
    year_to: Optional[int],
    venue: Optional[str],
    providers: Sequence[str],
) -> dict[str, Any]:
    return {
        "library": library,
        "queries": [query.casefold() for query in queries],
        "target_papers": target_papers,
        "year_from": year_from,
        "year_to": year_to,
        "venue": str(venue or "").strip().casefold(),
        "providers": list(providers),
    }


def _read_recent_receipt(path: Path, *, scope: dict[str, Any]) -> dict[str, Any] | None:
    try:
        receipt = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, OSError, ValueError, json.JSONDecodeError):
        return None
    if receipt.get("schema_version") != INGEST_RECEIPT_SCHEMA_VERSION:
        return None
    try:
        age_seconds = time.time() - float(receipt["created_at"])
    except (KeyError, TypeError, ValueError):
        return None
    if age_seconds < 0 or age_seconds > INGEST_FRESHNESS_SECONDS:
        return None
    if receipt.get("scope") != scope or not receipt.get("target_reached"):
        return None
    return receipt


def _write_recent_receipt(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(path)


def _stage_event(
    debug_dir: Path | None,
    *,
    stage: str,
    event: str,
    started: float,
    **data: Any,
) -> None:
    if debug_dir is None:
        return
    payload = {
        "event": event,
        "stage": stage,
        "ts": time.time(),
        "elapsed_seconds": round(time.monotonic() - started, 3),
        **_jsonable(data),
    }
    _write_json(debug_dir / "stage_state.json", payload)


def ingest_literature_library(
    *,
    search_queries: Sequence[str] | str,
    library: Optional[str] = None,
    config_path: Optional[str | Path] = None,
    target_papers: Optional[int] = None,
    year_from: Optional[int] = None,
    year_to: Optional[int] = None,
    venue: Optional[str] = None,
    debug_dir: Optional[str | Path] = None,
) -> dict[str, Any]:
    started = time.monotonic()
    debug_path = _debug_dir_path(debug_dir)
    queries = _clean_queries(search_queries)
    if not queries:
        raise ValueError("ingest_literature_papers requires at least one English search query.")
    non_english = [q for q in queries if _looks_cjk(q)]
    if non_english:
        _stage_event(debug_path, stage="validate_queries", event="failed_non_english_queries", started=started, non_english_queries=non_english)
        return {
            "status": "failed",
            "summary": "ingest_literature_papers expects English search queries.",
            "hint": "Translate the scientific search intent into English and call the tool again.",
            "non_english_queries": non_english,
        }

    runtime = load_literature_runtime_config(config_path=config_path, library=library, create_dirs=False)
    _stage_event(
        debug_path,
        stage="config",
        event="config_loaded",
        started=started,
        library=runtime.selected_library,
        config_path=str(runtime.config_path),
        libraries_root=str(runtime.libraries_root),
    )

    paths = runtime.library_paths
    before_exists = paths.root.exists()
    ensure_library_dirs(paths)
    cfg = runtime.ingest
    effective_target = clamp_target_papers(target_papers if target_papers is not None else cfg.target_papers)
    effective_providers = list(cfg.providers)
    allowed_providers = {"openalex", "arxiv", "europepmc", "crossref"}
    effective_providers = [p for p in effective_providers if p in allowed_providers] or list(cfg.providers)
    receipt_file = paths.state_dir / "last_ingest_receipt.json"
    receipt_scope = _receipt_scope(
        library=paths.name,
        queries=queries,
        target_papers=effective_target,
        year_from=year_from,
        year_to=year_to,
        venue=venue,
        providers=effective_providers,
    )
    _stage_event(
        debug_path,
        stage="prepare",
        event="library_dirs_ready",
        started=started,
        library=paths.name,
        library_created=not before_exists,
        target_papers=effective_target,
        query_count=len(queries),
        providers=effective_providers,
        search_workers=4,
        download_workers=8,
        max_search_rounds=2,
        timeout_per_download=cfg.timeout_per_download,
        retries=2,
        openalex_api_key_env=cfg.openalex_api_key_env,
        openalex_api_key_present=bool(os.environ.get(cfg.openalex_api_key_env)),
    )

    receipt = _read_recent_receipt(receipt_file, scope=receipt_scope)
    if receipt is not None and not any(paths.inbox_dir.glob("*.pdf")):
        current_index = read_existing_index_summary(index_paths=paths)
        receipt_indexed = int(receipt.get("indexed_total") or 0)
        index_exists = current_index.index_dir.exists() and any(current_index.index_dir.iterdir())
        if (
            index_exists
            and current_index.inflight_total == 0
            and receipt_indexed > 0
            and current_index.indexed_total >= receipt_indexed
        ):
            elapsed = round(time.monotonic() - started, 3)
            _stage_event(
                debug_path,
                stage="return",
                event="recent_ingest_reused",
                started=started,
                total_seconds=elapsed,
            )
            return {
                "library": paths.name,
                "library_created": False,
                "queries_used": queries,
                "filters": {
                    "year_from": year_from,
                    "year_to": year_to,
                    "venue": str(venue or ""),
                },
                "target_papers": effective_target,
                "usable_count": int(receipt.get("usable_count") or effective_target),
                "new_downloaded_count": 0,
                "existing_usable_count": int(receipt.get("usable_count") or effective_target),
                "target_reached": True,
                "papers": list(receipt.get("papers") or [])[:effective_target],
                "index": {
                    "updated": False,
                    "status": "current",
                    "indexed_total": current_index.indexed_total,
                    "staging_manifest_rows": current_index.staging_manifest_rows,
                },
                "_raw": {
                    "reused_recent_ingest": True,
                    "freshness_seconds": INGEST_FRESHNESS_SECONDS,
                    "searched_query_count": 0,
                    "attempted_downloads": 0,
                    "source_rows_before_build": 0,
                    "index_build_status": "not_needed",
                    "timing": {"total": elapsed},
                    "files": {"receipt": str(receipt_file)},
                },
            }

    download_summary = None
    index_summary = None
    source_manifest = paths.inbox_dir / "paperqa_manifest.csv"
    source_rows = 0
    index_updated = False
    index_build_status = "not_started"
    indexed_ledger_updates = 0
    llm_api_key = str(os.environ.get(runtime.llm.api_key_env) or "").strip()
    if not llm_api_key:
        key_name = runtime.llm.api_key_env or "the configured LLM API key variable"
        message = f"PaperQA candidate selection cannot run because {key_name} is missing from the worker environment."
        _stage_event(
            debug_path,
            stage="candidate_selection",
            event="candidate_reranker_unavailable",
            started=started,
            error=message,
        )
        raise RuntimeError(message)

    def candidate_reranker(candidates, query):
        return rerank_literature_candidates(
            candidates,
            query,
            embedding_model=runtime.embedding_model,
            llm_model=runtime.llm.model,
            api_base=runtime.llm.api_base,
            api_key=llm_api_key,
            temperature=runtime.llm.temperature,
            timeout_seconds=runtime.llm.timeout_seconds,
        )

    try:
        _stage_event(
            debug_path,
            stage="download",
            event="download_start",
            started=started,
            queries=queries,
            year_from=year_from,
            year_to=year_to,
            venue=str(venue or ""),
        )
        download_summary = download_papers(
            out_dir=paths.inbox_dir,
            queries=queries,
            email=DEFAULT_EMAIL,
            max_per_query=0,
            search_workers=4,
            download_workers=8,
            providers=effective_providers,
            timeout=cfg.timeout_per_download,
            retries=2,
            max_mb=cfg.max_mb,
            redownload=False,
            dry_run=False,
            skip_existing_dirs=[paths.staging_dir],
            target_papers=effective_target,
            candidate_pool_factor=3,
            year_from=year_from,
            year_to=year_to,
            venue=str(venue or ""),
            require_pdf=True,
            include_preprints=True,
            peer_reviewed_only=False,
            max_search_rounds=2,
            retry_failed=False,
            openalex_api_key=os.environ.get(cfg.openalex_api_key_env, ""),
            candidate_reranker=candidate_reranker,
        )
        _stage_event(
            debug_path,
            stage="download",
            event="download_done",
            started=started,
            searched_query_count=download_summary.searched_query_count,
            unique_candidate_count=download_summary.unique_candidate_count,
            candidate_pool_count=download_summary.candidate_pool_count,
            selected_count=download_summary.selected_count,
            attempted_downloads=download_summary.attempted_downloads,
            usable_count=len(download_summary.usable_papers),
            downloaded_count=len(download_summary.downloaded_papers),
            existing_count=len(download_summary.existing_papers),
            target_reached=download_summary.target_reached,
            timing=download_summary.timing,
        )

        _stage_event(debug_path, stage="manifest", event="manifest_start", started=started)
        source_manifest = downloader_manifest_to_paperqa_manifest(paths.inbox_dir)
        source_rows = _read_source_rows(source_manifest)
        _stage_event(debug_path, stage="manifest", event="manifest_done", started=started, source_manifest=str(source_manifest), source_rows=source_rows)

        if source_rows > 0:
            _stage_event(
                debug_path,
                stage="index",
                event="index_start",
                started=started,
                index_mode="sync",
                index_batch_size=10,
                index_concurrency=1,
            )
            index_summary = build_or_update_index(
                source_paths=paths,
                index_paths=paths,
                batch_size=20,
                batches=0,
                index_mode="sync",
                index_batch_size=10,
                index_concurrency=1,
                embedding=runtime.embedding_model,
                embedding_config={"local_files_only": True},
                verbose=False,
                debug_dir=debug_path,
            )
            index_updated = True
            index_build_status = (
                f"built_{index_summary.effective_index_mode}_fallback_from_sync"
                if index_summary.effective_index_mode != "sync"
                else "built_sync"
            )
            _stage_event(
                debug_path,
                stage="index",
                event="index_done",
                started=started,
                index_status=index_build_status,
                indexed_total=index_summary.indexed_total,
                staging_manifest_rows=index_summary.staging_manifest_rows,
                index_timing=index_summary.timing,
            )
        else:
            _stage_event(debug_path, stage="index", event="index_skipped_no_new_papers", started=started)
            index_summary = read_existing_index_summary(index_paths=paths)
            index_build_status = "skipped_no_new_papers"

        if source_rows > 0:
            _stage_event(debug_path, stage="ledger", event="ledger_start", started=started)
            indexed_ledger_updates = PaperLedger(paths.state_dir / "paper_ledger.jsonl").sync_indexed_from_manifest(paths.staging_manifest)
            _stage_event(debug_path, stage="ledger", event="ledger_done", started=started, ledger_indexed_updates=indexed_ledger_updates)

    except Exception as exc:
        _stage_event(
            debug_path,
            stage="failed",
            event="ingest_failed",
            started=started,
            error_type=type(exc).__name__,
            error=str(exc),
        )
        raise

    assert download_summary is not None
    assert index_summary is not None
    timing = {**(download_summary.timing or {})}
    timing.update({f"index_{k}": round(v, 3) for k, v in (index_summary.timing or {}).items()})
    timing["total"] = round(time.monotonic() - started, 3)

    papers = _unique_papers(download_summary.usable_papers, effective_target)
    filters = {
        "year_from": year_from,
        "year_to": year_to,
        "venue": str(venue or ""),
    }
    raw_files = {
        "query_report": str(download_summary.query_report_file),
        "selection_report": str(download_summary.selection_report_file),
        "summary_file": str(download_summary.summary_file),
        "source_manifest": str(source_manifest),
        "staging_manifest": str(paths.staging_manifest),
        "debug_dir": str(debug_path) if debug_path else "",
        "stage_state": str(debug_path / "stage_state.json") if debug_path else "",
        "timeout_policy": str(debug_path / "timeout_policy.json") if debug_path else "",
    }

    payload = {
        "library": paths.name,
        "library_created": not before_exists,
        "queries_used": queries,
        "filters": filters,
        "target_papers": effective_target,
        "usable_count": len(download_summary.usable_papers),
        "new_downloaded_count": sum(1 for p in download_summary.downloaded_papers if _paper_status_for_prompt(p.status) == "new"),
        "existing_usable_count": len(download_summary.existing_papers),
        "target_reached": bool(download_summary.target_reached),
        "papers": papers,
        "selected_but_unavailable": list(download_summary.selected_but_unavailable)[:effective_target],
        "selected_but_unavailable_note": (
            "Discovery metadata only: these papers were not downloaded or indexed and are not cited evidence."
        ),
        "index": {
            "updated": bool(index_updated),
            "status": index_build_status,
            "indexed_total": index_summary.indexed_total,
            "staging_manifest_rows": index_summary.staging_manifest_rows,
        },
        "_raw": _jsonable(
            {
                "source_rows_before_build": source_rows,
                "searched_query_count": download_summary.searched_query_count,
                "unique_candidate_count": download_summary.unique_candidate_count,
                "candidate_pool_count": download_summary.candidate_pool_count,
                "selected_count": download_summary.selected_count,
                "selected_but_unavailable_count": len(download_summary.selected_but_unavailable),
                "attempted_downloads": download_summary.attempted_downloads,
                "skipped_already_indexed": download_summary.skipped_already_indexed,
                "existing_usable": download_summary.existing_usable,
                "known_failed_skipped": download_summary.known_failed_skipped,
                "transient_failed_skipped": download_summary.transient_failed_skipped,
                "noise_skipped": download_summary.noise_skipped,
                "result_counts": download_summary.result_counts,
                "index_build_status": index_build_status,
                "effective_index_mode": index_summary.effective_index_mode,
                "bad_total": index_summary.bad_total,
                "inflight_total": index_summary.inflight_total,
                "ledger_indexed_updates": indexed_ledger_updates,
                "timing": timing,
                "files": raw_files,
            }
        ),
    }
    if payload["target_reached"] and index_summary.indexed_total > 0 and index_summary.inflight_total == 0:
        _write_recent_receipt(
            receipt_file,
            {
                "schema_version": INGEST_RECEIPT_SCHEMA_VERSION,
                "created_at": time.time(),
                "scope": receipt_scope,
                "target_reached": True,
                "usable_count": payload["usable_count"],
                "indexed_total": index_summary.indexed_total,
                "papers": papers,
            },
        )
    _stage_event(
        debug_path,
        stage="return",
        event="ingest_return_ready",
        started=started,
        total_seconds=timing["total"],
        usable_count=payload["usable_count"],
        index_status=index_build_status,
    )
    return payload
