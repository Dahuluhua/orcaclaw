#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Programmatic downloader wrapper for the library-based PaperQA pipeline.

The service supplies explicit query strings and keeps search, enrichment, and
download work bounded by the requested target.

Earlier changes:
- query files and built-in presets are removed; callers pass query strings;
- search can be constrained by year/venue/ISSN/type and OPENALEX_API_KEY is used automatically;
- candidates are searched page-by-page until the requested number of downloadable papers is reached;
- the loop tracks seen/attempted/failed/indexed keys to avoid repeating the same literature;
- ChemRxiv is included as an optional no-key chemistry preprint provider.
"""

from __future__ import annotations

import csv
import html
import json
import math
import re
import threading
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, as_completed, wait
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Sequence

from .downloader_legacy import (
    DEFAULT_EMAIL,
    DEFAULT_PROVIDERS,
    ALL_PROVIDERS,
    Candidate,
    DownloadResult,
    FailureCache,
    Manifest,
    SearchOptions,
    asdict as legacy_asdict,
    candidate_identity,
    candidate_key,
    candidate_urls,
    classify_failure_reason,
    merge_candidate,
    normalize_title,
    pdf_is_valid,
    search_all_queries,
    search_one_query,
    search_openalex,
    search_crossref,
    search_europepmc,
    search_arxiv,
    search_chemrxiv,
    lookup_unpaywall,
    download_all_candidates,
    download_one_candidate,
    trim_title,
    write_summary,
    utc_now_iso,
)
from .candidate_selector import (
    candidate_rank,
    candidate_source,
    candidate_direct_pdf_urls,
    is_downloadable_candidate,
    is_noise_publication,
    is_strong_downloadable_candidate,
    is_weak_downloadable_candidate,
    metadata_score,
    rank_candidates_for_enrichment,
    select_candidates,
    write_selection_report,
)

from .ledger import (
    PaperLedger,
    LedgerRecord,
    USABLE_STATUSES,
    candidate_ledger_keys,
)


@dataclass(frozen=True)
class DownloadedPaper:
    title: str
    source: str
    provider: str
    year: int | None
    status: str
    path: str = ""


@dataclass(frozen=True)
class DownloadSummary:
    out_dir: Path
    query_count: int
    searched_query_count: int
    unique_candidate_count: int
    candidate_pool_count: int
    selected_count: int
    attempted_downloads: int
    skipped_already_indexed: int
    existing_usable: int
    known_failed_skipped: int
    transient_failed_skipped: int
    noise_skipped: int
    result_counts: dict[str, int]
    downloaded_papers: list[DownloadedPaper]
    existing_papers: list[DownloadedPaper]
    usable_papers: list[DownloadedPaper]
    selected_but_unavailable: list[dict[str, Any]]
    timing: dict[str, float]
    manifest_file: Path
    summary_file: Path
    selection_report_file: Path
    query_report_file: Path
    search_rounds: int = 0
    target_reached: bool = False


def _bounded_plain_text(value: Any, max_chars: int) -> str:
    text = html.unescape(str(value or ""))
    text = re.sub(r"<[^>]+>", " ", text)
    return " ".join(text.split())[:max_chars]


def _selected_unavailable_row(item: Candidate | DownloadResult, *, reason: str) -> dict[str, Any]:
    year = getattr(item, "year", None)
    return {
        "title": _bounded_plain_text(getattr(item, "title", ""), 300),
        "doi": _bounded_plain_text(getattr(item, "doi", ""), 160),
        "year": year if isinstance(year, int) else None,
        "source": _bounded_plain_text(candidate_source(item), 160),
        "reason": _bounded_plain_text(reason, 240),
    }


def _download_failure_summary(result: DownloadResult) -> str:
    messages = [str(result.message or "")]
    messages.extend(str(message or "") for _url, message in (result.failed_links or ()))
    classes = {classify_failure_reason(message) for message in messages if message}
    labels = {
        "http_403": "PDF endpoint returned HTTP 403.",
        "http_404": "PDF endpoint returned HTTP 404.",
        "not_pdf": "The endpoint returned non-PDF content.",
        "timeout": "The PDF request timed out.",
        "ssl_error": "The PDF request failed during TLS negotiation.",
        "server_error": "The PDF endpoint returned a server error.",
        "network_error": "The PDF request failed at the network layer.",
        "landing_url": "Only a DOI or publisher landing page was available.",
        "no_pdf_url": "No PDF endpoint was available.",
        "other": "The available PDF request failed.",
    }
    order = (
        "http_403",
        "http_404",
        "not_pdf",
        "timeout",
        "ssl_error",
        "server_error",
        "network_error",
        "landing_url",
        "no_pdf_url",
        "other",
    )
    return " ".join(labels[key] for key in order if key in classes) or "The available PDF request failed."


def _candidate_pdf_name(cand: Candidate) -> str:
    return f"{candidate_identity(cand)}.pdf"


def _is_already_present(cand: Candidate, dirs: Sequence[Path]) -> bool:
    name = _candidate_pdf_name(cand)
    for d in dirs:
        p = Path(d) / name
        if p.exists() and p.is_file() and pdf_is_valid(p):
            return True
    return False


def _provider_label(provider: str) -> str:
    items = [p.strip() for p in re.split(r"\+|,|;", provider or "") if p.strip()]
    return "+".join(items) or "unknown provider"


def _display_source_for_result(r: DownloadResult) -> str:
    venue = str(getattr(r, "venue", "") or "").strip()
    publisher = str(getattr(r, "publisher", "") or "").strip()
    provider = _provider_label(str(getattr(r, "provider", "") or ""))
    base = venue or publisher or provider or "unknown source"
    # Europe PMC / Crossref / OpenAlex are discovery providers, not journal names.
    # Show the journal/venue when available and keep the discovery source explicit.
    if provider and provider.lower() not in base.lower():
        return f"{base} [via {provider}]"
    return base


def _downloaded_papers_from_results(results: Sequence[DownloadResult]) -> list[DownloadedPaper]:
    rows: list[DownloadedPaper] = []
    keep_statuses = {"downloaded", "redownloaded", "skipped_existing", "duplicate_pdf"}
    for r in results:
        if r.status not in keep_statuses:
            continue
        rows.append(
            DownloadedPaper(
                title=r.title,
                source=_display_source_for_result(r),
                provider=r.provider,
                year=r.year,
                status=r.status,
                path=r.path,
            )
        )
    return rows


def _source_from_ledger_record(rec: LedgerRecord) -> str:
    provider = _provider_label(rec.provider)
    base = rec.venue or provider or "unknown source"
    if provider and provider.lower() not in base.lower():
        return f"{base} [via {provider}]"
    return base


def _existing_papers_from_records(records: Sequence[LedgerRecord]) -> list[DownloadedPaper]:
    rows: list[DownloadedPaper] = []
    seen: set[str] = set()
    for rec in records:
        key = rec.candidate_key or rec.title
        if not key or key in seen:
            continue
        seen.add(key)
        rows.append(
            DownloadedPaper(
                title=rec.title,
                source=_source_from_ledger_record(rec),
                provider=rec.provider,
                year=rec.year if isinstance(rec.year, int) else None,
                status=rec.status,
                path=rec.path,
            )
        )
    return rows


def _write_candidate_jsonl(path: Path, candidates: Sequence[Candidate]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for cand in candidates:
            row = legacy_asdict(cand)
            row["identity"] = candidate_identity(cand)
            row["candidate_key"] = candidate_key(cand)
            row["metadata_score"] = metadata_score(cand)
            row["source"] = candidate_source(cand)
            row["downloadable"] = is_downloadable_candidate(cand)
            row["noise_like"] = is_noise_publication(cand)
            f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def _candidate_dedup_keys(cand: Candidate) -> set[str]:
    keys: set[str] = set()
    primary = candidate_key(cand)
    if primary:
        keys.add(primary)
    for attr, prefix in [
        ("doi", "doi"),
        ("arxiv_id", "arxiv"),
        ("chemrxiv_id", "chemrxiv"),
        ("openalex_id", "openalex"),
    ]:
        value = str(getattr(cand, attr, "") or "").strip().lower()
        if value:
            keys.add(f"{prefix}:{value}")
    for url in candidate_urls(cand):
        if url:
            keys.add("url:" + url.strip().lower())
    title_key = normalize_title(str(getattr(cand, "title", "") or ""))
    if title_key:
        keys.add(f"title:{title_key}:{getattr(cand, 'year', None) or ''}")
        keys.add(f"title:{title_key}:")
    return keys


def _has_any_key(cand: Candidate, key_sets: Iterable[set[str]]) -> bool:
    keys = _candidate_dedup_keys(cand)
    return any(keys & s for s in key_sets)


def _add_keys(target: set[str], cand: Candidate) -> None:
    target.update(_candidate_dedup_keys(cand))



def _existing_keys_from_dirs(dirs: Sequence[Path]) -> set[str]:
    keys: set[str] = set()
    for d in dirs:
        root = Path(d)
        manifest = root / "paperqa_manifest.csv"
        manifest_loaded = False
        if manifest.exists():
            try:
                with manifest.open("r", encoding="utf-8-sig", newline="") as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        doi = str(row.get("doi") or "").strip().lower()
                        title = str(row.get("title") or "").strip()
                        if doi:
                            keys.add("doi:" + doi)
                        title_key = normalize_title(title)
                        if title_key:
                            keys.add(f"title:{title_key}:")
                manifest_loaded = True
            except Exception:
                pass
        if manifest_loaded:
            continue
        try:
            for pdf in root.rglob("*.pdf"):
                name = pdf.name.lower()
                if name.startswith("doi_"):
                    # Best-effort inverse for filenames generated from DOI identities.
                    stem = pdf.stem[4:].replace("_", "/", 1)
                    if stem:
                        keys.add("doi:" + stem)
        except Exception:
            pass
    return keys

def _stable_failed_candidate(cand: Candidate, failure_cache: FailureCache) -> bool:
    identity = candidate_identity(cand)
    if failure_cache.should_skip_identity_no_url(identity):
        return True
    urls = candidate_urls(cand)
    if urls and all(failure_cache.should_skip_url(u) for u in urls):
        return True
    return False


def _write_search_log(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False, sort_keys=True) + "\n")


def _counts(results: Sequence[DownloadResult]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for r in results:
        counts[r.status] = counts.get(r.status, 0) + 1
    return counts


def _progress(message: str, log_file: Path | None = None) -> None:
    print(message, flush=True)
    if log_file is not None:
        try:
            log_file.parent.mkdir(parents=True, exist_ok=True)
            with log_file.open("a", encoding="utf-8") as f:
                f.write(message + "\n")
        except Exception:
            pass



_PROVIDER_SEARCH_FUNCS = {
    "openalex": search_openalex,
    "chemrxiv": search_chemrxiv,
    "arxiv": search_arxiv,
    "europepmc": search_europepmc,
    "crossref": search_crossref,
}


def _search_one_query_parallel(
    query: str,
    *,
    email: str,
    max_items: int,
    providers: Sequence[str],
    page: int,
    options: SearchOptions | None,
    provider_workers: int,
    log_file: Path,
) -> tuple[list[Candidate], dict[str, float]]:
    """Search providers for a single query concurrently.

    V5.2 optimization: search_workers now helps even when there is only one
    query, because OpenAlex / arXiv / Europe PMC / Crossref are queried in
    parallel instead of serially.
    """
    provider_timings: dict[str, float] = {}
    by_key: dict[str, Candidate] = {}
    order: list[str] = []
    clean = [p for p in providers if p in _PROVIDER_SEARCH_FUNCS]
    if not clean:
        return [], provider_timings

    def run_provider(provider: str) -> tuple[str, list[Candidate], float, str | None]:
        start = time.monotonic()
        try:
            found = _PROVIDER_SEARCH_FUNCS[provider](
                query,
                email=email,
                max_items=max_items,
                page=page,
                options=options,
            )
            return provider, found, time.monotonic() - start, None
        except Exception as exc:
            return provider, [], time.monotonic() - start, str(exc)

    with ThreadPoolExecutor(max_workers=max(1, min(int(provider_workers), len(clean)))) as ex:
        futures = {ex.submit(run_provider, provider): provider for provider in clean}
        for fut in as_completed(futures):
            provider, found, elapsed, error = fut.result()
            provider_timings[f"search_{provider}"] = elapsed
            if error:
                _progress(f"[search r{page:<2}] {provider:<9} FAILED | {query} | {error}", log_file)
                continue
            _progress(f"[search r{page:<2}] {provider:<9} {len(found):>3} candidates | {query} | {elapsed:.1f}s", log_file)
            for cand in found:
                key = candidate_key(cand)
                if key in by_key:
                    merge_candidate(by_key[key], cand)
                else:
                    by_key[key] = cand
                    order.append(key)
    return [by_key[k] for k in order], provider_timings


def _load_unpaywall_cache(path: Path) -> dict[str, dict]:
    path = Path(path)
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _save_unpaywall_cache(path: Path, cache: dict[str, dict]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(cache, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    tmp.replace(path)


def _apply_unpaywall_cache(candidates: Sequence[Candidate], cache: dict[str, dict]) -> tuple[int, int]:
    hits = 0
    enriched = 0
    for cand in candidates:
        doi = str(getattr(cand, "doi", "") or "").strip().lower()
        if not doi:
            continue
        row = cache.get(doi)
        # Version 2 records provider-designated PDF endpoints without guessing
        # from their URL suffix and preserves alternate OA copies. Older
        # negative rows may therefore be false negatives and are refreshed.
        if not isinstance(row, dict) or row.get("schema_version") != 2:
            continue
        hits += 1
        if row.get("status") != "ok":
            continue
        before = is_strong_downloadable_candidate(cand)
        alternate_pdf_urls = row.get("alternate_pdf_urls")
        if not isinstance(alternate_pdf_urls, list):
            alternate_pdf_urls = []
        merge_candidate(
            cand,
            Candidate(
                provider="unpaywall",
                pdf_url=str(row.get("pdf_url") or "").strip(),
                alternate_pdf_urls=tuple(str(url).strip() for url in alternate_pdf_urls if str(url).strip()),
                oa_url=str(row.get("oa_url") or "").strip(),
                venue=str(row.get("venue") or "").strip(),
                publisher=str(row.get("publisher") or "").strip(),
            ),
        )
        after = is_strong_downloadable_candidate(cand)
        if after and not before:
            enriched += 1
    return hits, enriched


def _strong_pdf_url_count(candidates: Sequence[Candidate]) -> int:
    return sum(1 for cand in candidates if is_strong_downloadable_candidate(cand))


def _weak_downloadable_count(candidates: Sequence[Candidate]) -> int:
    return sum(1 for cand in candidates if is_weak_downloadable_candidate(cand))

def _is_likely_unpaywall_enrichable(cand: Candidate, *, require_pdf: bool) -> bool:
    if not require_pdf:
        return False
    doi = str(getattr(cand, "doi", "") or "").strip()
    if not doi:
        return False
    # A DOI with one provider-designated PDF can still have a repository copy
    # in Unpaywall. When the selected pool lacks enough redundant endpoints,
    # collect those alternatives before download attempts begin.
    return True


def _enrich_unpaywall_limited(
    candidates: Sequence[Candidate],
    *,
    email: str,
    checked_dois: set[str],
    max_checks: int,
    workers: int,
    round_no: int,
    log_file: Path,
    cache_file: Path,
    min_downloadable_needed: int,
) -> tuple[int, int, float]:
    """Run a bounded concurrent Unpaywall enrichment pass.

    V5.2 changes:
    - use a persistent DOI cache across runs;
    - apply cache before deciding whether network enrichment is needed;
    - skip Unpaywall entirely when already-downloadable candidates are enough;
    - keep visible timing/progress logs.
    """
    started = time.monotonic()
    cache = _load_unpaywall_cache(cache_file)
    cache_hits, cache_enriched = _apply_unpaywall_cache(candidates, cache)
    strong_downloadable = _strong_pdf_url_count(candidates)
    weak_downloadable = _weak_downloadable_count(candidates)

    if max_checks <= 0:
        elapsed = time.monotonic() - started
        _progress(
            f"[enrich r{round_no:<2}] unpaywall skipped: max_checks=0 "
            f"cache_hits={cache_hits} cache_enriched={cache_enriched} "
            f"strong_downloadable={strong_downloadable} weak_downloadable={weak_downloadable} elapsed={elapsed:.1f}s",
            log_file,
        )
        return 0, cache_enriched, elapsed

    if strong_downloadable >= max(1, int(min_downloadable_needed)):
        elapsed = time.monotonic() - started
        _progress(
            f"[enrich r{round_no:<2}] unpaywall skipped: strong_downloadable={strong_downloadable} weak_downloadable={weak_downloadable} "
            f">= needed={min_downloadable_needed} cache_hits={cache_hits} "
            f"cache_enriched={cache_enriched} elapsed={elapsed:.1f}s",
            log_file,
        )
        return 0, cache_enriched, elapsed

    needs: list[Candidate] = []
    seen_local: set[str] = set()
    for cand in sorted(candidates, key=metadata_score, reverse=True):
        doi = str(getattr(cand, "doi", "") or "").strip().lower()
        if not doi or doi in checked_dois or doi in seen_local:
            continue
        cached = cache.get(doi)
        if isinstance(cached, dict) and cached.get("schema_version") == 2:
            # Cached no-PDF/transient state has already been accounted for; avoid
            # repeated calls unless the user deletes the cache.
            checked_dois.add(doi)
            continue
        if not _is_likely_unpaywall_enrichable(cand, require_pdf=True):
            continue
        needs.append(cand)
        seen_local.add(doi)
        if len(needs) >= max_checks:
            break

    _progress(
        f"[enrich r{round_no:<2}] unpaywall start: candidates={len(candidates)} "
        f"strong_downloadable={strong_downloadable} weak_downloadable={weak_downloadable} needed={min_downloadable_needed} "
        f"cache_hits={cache_hits} doi_to_check={len(needs)} limit={max_checks}",
        log_file,
    )
    if not needs:
        elapsed = time.monotonic() - started
        _progress(
            f"[enrich r{round_no:<2}] unpaywall done: checked=0 enriched={cache_enriched} elapsed={elapsed:.1f}s",
            log_file,
        )
        return 0, cache_enriched, elapsed

    enriched = cache_enriched
    checked = 0

    def run_one(cand: Candidate) -> tuple[Candidate, object | None, str | None]:
        doi = str(getattr(cand, "doi", "") or "").strip().lower()
        try:
            return cand, lookup_unpaywall(doi, email=email), None
        except Exception as exc:
            return cand, None, str(exc)

    with ThreadPoolExecutor(max_workers=max(1, int(workers))) as ex:
        future_map = {ex.submit(run_one, cand): cand for cand in needs}
        for fut in as_completed(future_map):
            cand, upw, error = fut.result()
            doi = str(getattr(cand, "doi", "") or "").strip().lower()
            if doi:
                checked_dois.add(doi)
            checked += 1
            before = is_strong_downloadable_candidate(cand)
            if upw:
                merge_candidate(cand, upw)
            after = is_strong_downloadable_candidate(cand)
            if doi:
                if upw and is_strong_downloadable_candidate(upw):
                    cache[doi] = {
                        "schema_version": 2,
                        "status": "ok",
                        "pdf_url": str(getattr(upw, "pdf_url", "") or ""),
                        "alternate_pdf_urls": list(getattr(upw, "alternate_pdf_urls", ())),
                        "oa_url": str(getattr(upw, "oa_url", "") or ""),
                        "title": str(getattr(upw, "title", "") or ""),
                        "venue": str(getattr(upw, "venue", "") or ""),
                        "publisher": str(getattr(upw, "publisher", "") or ""),
                        "updated_utc": utc_now_iso(),
                    }
                else:
                    cache[doi] = {
                        "schema_version": 2,
                        "status": "error" if error else "no_pdf",
                        "message": str(error or "unpaywall returned no usable PDF"),
                        "updated_utc": utc_now_iso(),
                    }
            if after and not before:
                enriched += 1

    _save_unpaywall_cache(cache_file, cache)
    elapsed = time.monotonic() - started
    _progress(f"[enrich r{round_no:<2}] unpaywall done: checked={checked} enriched={enriched} elapsed={elapsed:.1f}s", log_file)
    return checked, enriched, elapsed

def _eligible_for_selection(candidates: Sequence[Candidate], query_context: str) -> int:
    return sum(
        1
        for cand in candidates
        if str(getattr(cand, "title", "") or "").strip()
        and not is_noise_publication(cand)
        and is_downloadable_candidate(cand, require_pdf=True)
    )


def _success_results(results: Sequence[DownloadResult]) -> list[DownloadResult]:
    return [r for r in results if r.status in {"downloaded", "redownloaded", "skipped_existing", "duplicate_pdf"}]


def _merge_into_ordered_pool(by_key: dict[str, Candidate], order: list[str], cand: Candidate) -> None:
    key = candidate_key(cand)
    if key in by_key:
        merge_candidate(by_key[key], cand)
    else:
        by_key[key] = cand
        order.append(key)



def _download_candidates_until_target(
    candidates: Sequence[Candidate],
    *,
    out_dir: Path,
    email: str,
    download_workers: int,
    timeout: int,
    retries: int,
    max_mb: int,
    redownload: bool,
    failure_cache: FailureCache,
    manifest: Manifest,
    log_file: Path,
    target_successes: int,
) -> tuple[list[DownloadResult], list[Candidate]]:
    """Download candidates with a strict target-aware sliding window.

    Earlier V5.x versions used a window of roughly ``target + workers``. That
    kept the network busy but could over-download: target=10 could easily end
    with 15-18 successful PDFs because already-submitted futures cannot be
    reliably cancelled after the target is reached.

    This version maintains the invariant::

        successful_downloads + in_flight_downloads <= target_successes

    Therefore successful downloads should normally stop exactly at the target.
    Failures free capacity and allow the next candidate to be submitted.
    """
    results: list[DownloadResult] = []
    attempted: list[Candidate] = []
    hash_lock = threading.Lock()
    if not candidates or target_successes <= 0:
        return results, attempted

    workers = max(1, min(int(download_workers), int(target_successes)))
    success = 0
    submitted = 0
    completed = 0

    def run(cand: Candidate) -> DownloadResult:
        return download_one_candidate(
            cand,
            out_dir=out_dir,
            email=email,
            timeout=timeout,
            retries=retries,
            max_mb=max_mb,
            redownload=redownload,
            failure_cache=failure_cache,
            manifest=manifest,
            hash_lock=hash_lock,
        )

    def submit_next(executor: ThreadPoolExecutor, futures: dict) -> None:
        nonlocal submitted
        while (
            submitted < len(candidates)
            and len(futures) < workers
            and success + len(futures) < target_successes
        ):
            cand = candidates[submitted]
            fut = executor.submit(run, cand)
            futures[fut] = cand
            attempted.append(cand)
            submitted += 1

    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures: dict = {}
        submit_next(executor, futures)
        while futures:
            done, _pending = wait(set(futures), return_when=FIRST_COMPLETED)
            for fut in done:
                cand = futures.pop(fut)
                try:
                    result = fut.result()
                except Exception as exc:
                    result = DownloadResult(
                        status="failed",
                        identity=candidate_identity(cand),
                        title=cand.title,
                        year=cand.year,
                        doi=cand.doi,
                        arxiv_id=cand.arxiv_id,
                        openalex_id=cand.openalex_id,
                        chemrxiv_id=getattr(cand, "chemrxiv_id", ""),
                        provider=cand.provider,
                        source_query=cand.source_query,
                        venue=getattr(cand, "venue", ""),
                        publisher=getattr(cand, "publisher", ""),
                        work_type=getattr(cand, "work_type", ""),
                        message=str(exc),
                    )
                completed += 1
                results.append(result)
                manifest.append(result)
                failure_cache.merge_results([result])
                with log_file.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(legacy_asdict(result), ensure_ascii=False, sort_keys=True) + "\n")
                label = result.status
                if result.status in {"downloaded", "redownloaded"}:
                    label = f"{result.status}: {Path(result.path).name}"
                elif result.status == "duplicate_pdf":
                    label = f"duplicate_pdf of {result.duplicate_of}"
                elif result.status == "failed":
                    label = f"failed: {result.message[:120]}"
                _progress(f"[download {completed:>4}/{submitted:<4}] {label} | {trim_title(result.title)}", log_file)
                if result.status in {"downloaded", "redownloaded", "skipped_existing", "duplicate_pdf"}:
                    success += 1
            if success >= target_successes:
                # The strict invariant means there should be no extra in-flight
                # work here, but keep best-effort cancellation for safety.
                for fut in list(futures):
                    fut.cancel()
                for fut in list(futures):
                    if fut.cancelled():
                        futures.pop(fut, None)
                continue
            submit_next(executor, futures)
    return results, attempted

def download_papers(
    *,
    out_dir: Path,
    queries: Sequence[str],
    email: str = DEFAULT_EMAIL,
    max_per_query: int = 0,
    search_workers: int = 4,
    download_workers: int = 8,
    providers: Sequence[str] = DEFAULT_PROVIDERS,
    timeout: int = 75,
    retries: int = 2,
    max_mb: int = 120,
    redownload: bool = False,
    dry_run: bool = False,
    skip_existing_dirs: Sequence[Path] = (),
    target_papers: int = 10,
    candidate_pool_factor: int = 3,
    year_from: int | None = None,
    year_to: int | None = None,
    venue: str = "",
    issn: str = "",
    work_type: str = "",
    require_pdf: bool = True,
    include_preprints: bool = True,
    peer_reviewed_only: bool = False,
    max_search_rounds: int = 2,
    candidates_per_round: int = 0,
    retry_failed: bool = False,
    openalex_api_key: str = "",
    candidate_reranker: Callable[[Sequence[Candidate], str], tuple[list[Candidate], dict[str, Any]]] | None = None,
) -> DownloadSummary:
    started = time.monotonic()
    timing: dict[str, float] = {}

    def _timer_add(name: str, t0: float) -> None:
        timing[name] = timing.get(name, 0.0) + (time.monotonic() - t0)

    out_dir = Path(out_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    meta_dir = out_dir / ".paper_downloader"
    meta_dir.mkdir(parents=True, exist_ok=True)

    log_file = meta_dir / "download.log"
    search_log_file = meta_dir / "search_rounds.jsonl"
    manifest_file = out_dir / "_manifest.jsonl"
    failed_file = out_dir / "_failed_download_links.tsv"
    queries_file = out_dir / "_queries_used.txt"
    candidates_file = out_dir / "_candidates.jsonl"
    selected_candidates_file = out_dir / "_selected_candidates.jsonl"
    selection_report_file = out_dir / "_candidate_selection.json"
    state_dir = out_dir.parent / "state"
    ledger_file = state_dir / "paper_ledger.jsonl"
    query_runs_dir = state_dir / "query_runs"

    clean_queries = [q.strip() for q in queries if str(q).strip()]
    if not clean_queries:
        raise ValueError("download_papers received no queries")
    query_slug = re.sub(r"[^A-Za-z0-9_.-]+", "_", clean_queries[0])[:80].strip("._-") or "query"
    query_report_file = query_runs_dir / f"{time.strftime('%Y%m%d-%H%M%S')}_{query_slug}.json"

    clean_providers = [p.strip().lower() for p in providers if str(p).strip()]
    clean_providers = [p for p in clean_providers if p in ALL_PROVIDERS]
    if not clean_providers:
        raise ValueError("no valid providers selected")

    search_options = SearchOptions(
        year_from=year_from,
        year_to=year_to,
        venue=venue,
        issn=issn,
        work_type=work_type,
        require_pdf=require_pdf,
        include_preprints=include_preprints,
        peer_reviewed_only=peer_reviewed_only,
        openalex_api_key=str(openalex_api_key or "").strip(),
    )

    effective_target = max(0, int(target_papers))
    effective_max_per_query = int(max_per_query)
    if effective_max_per_query <= 0:
        # V4: the first search page should be generously redundant. In practice only
        # about one third of metadata hits tend to become usable PDFs, so we search
        # roughly target × 3 per provider/query and use later rounds only as fallback.
        if effective_target > 0:
            effective_max_per_query = min(60, max(30, effective_target * max(3, int(candidate_pool_factor))))
        else:
            effective_max_per_query = 60
    if candidates_per_round <= 0:
        candidates_per_round = max(
            effective_max_per_query * max(1, len(clean_providers)),
            (effective_target * max(3, int(candidate_pool_factor))) if effective_target else effective_max_per_query,
        )

    queries_file.write_text("\n".join(clean_queries) + "\n", encoding="utf-8")
    with log_file.open("a", encoding="utf-8") as f:
        f.write("\n" + "=" * 80 + "\n")
        f.write(f"started_utc={utc_now_iso()}\n")
        f.write(f"target_dir={out_dir}\n")
        f.write(
            f"query_count={len(clean_queries)} max_per_query={effective_max_per_query} "
            f"target_papers={effective_target} max_search_rounds={max_search_rounds} "
            f"providers={clean_providers} require_pdf={require_pdf} year_from={year_from} year_to={year_to} "
            f"venue={venue!r} issn={issn!r} work_type={work_type!r} include_preprints={include_preprints} "
            f"peer_reviewed_only={peer_reviewed_only} retry_failed={retry_failed} "
            f"openalex_api_key_present={bool(str(openalex_api_key or '').strip())} ledger={ledger_file}\n"
        )

    manifest = Manifest(manifest_file)
    failure_cache = FailureCache(failed_file)
    skip_dirs = [Path(d).expanduser().resolve() for d in skip_existing_dirs]
    ledger = PaperLedger(ledger_file)

    all_candidate_by_key: dict[str, Candidate] = {}
    all_candidate_order: list[str] = []
    selected_all: list[Candidate] = []
    results_all: list[DownloadResult] = []
    reviewed_selected_identities: set[str] = set()
    reviewed_selected_order: list[str] = []
    selected_but_unavailable_by_identity: dict[str, dict[str, Any]] = {}

    seen_keys: set[str] = set()
    attempted_keys: set[str] = set()
    failed_keys: set[str] = set()
    indexed_keys: set[str] = _existing_keys_from_dirs(skip_dirs)
    skipped_already_indexed = 0
    existing_usable = 0
    known_failed_skipped = 0
    transient_failed_skipped = 0
    noise_skipped = 0
    existing_records: list[LedgerRecord] = []
    counted_existing_keys: set[str] = set()
    searched_query_count = 0
    search_rounds_completed = 0
    empty_rounds = 0
    checked_unpaywall_dois: set[str] = set()
    candidate_reranker_used = False
    candidate_reranker_report: dict[str, Any] = {"selection_method": "lexical", "llm_used": False}

    if skip_dirs and not redownload:
        # We can cheaply pre-mark exact identity filenames already in staging during candidate filtering.
        # Broader DOI/title de-duplication is handled after candidate metadata is known.
        pass

    if effective_target <= 0:
        # Keep a no-limit path mostly for debugging/backward compatibility.
        candidates = search_all_queries(
            clean_queries,
            email=email,
            max_items_per_query=effective_max_per_query,
            search_workers=search_workers,
            providers=clean_providers,
            log_file=log_file,
        )
        searched_query_count = len(clean_queries)
        search_rounds_completed = 1
        eligible: list[Candidate] = []
        for cand in candidates:
            if not redownload and (_has_any_key(cand, [indexed_keys]) or _is_already_present(cand, skip_dirs)):
                skipped_already_indexed += 1
                _add_keys(indexed_keys, cand)
                continue
            if _stable_failed_candidate(cand, failure_cache):
                _add_keys(failed_keys, cand)
                continue
            if is_noise_publication(cand) or (require_pdf and not is_downloadable_candidate(cand, require_pdf=True)):
                continue
            eligible.append(cand)
        for cand in eligible:
            _merge_into_ordered_pool(all_candidate_by_key, all_candidate_order, cand)
        selection = select_candidates(
            eligible,
            target_count=0,
            pool_factor=candidate_pool_factor,
            query_context="\n".join(clean_queries[:8]),
        )
        write_selection_report(selection_report_file, selection)
        selected_all = selection.selected
        _write_candidate_jsonl(candidates_file, [all_candidate_by_key[k] for k in all_candidate_order])
        _write_candidate_jsonl(selected_candidates_file, selected_all)
        if not dry_run and selected_all:
            results_all = download_all_candidates(
                selected_all,
                out_dir=out_dir,
                email=email,
                download_workers=download_workers,
                timeout=timeout,
                retries=retries,
                max_mb=max_mb,
                redownload=redownload,
                failure_cache=failure_cache,
                manifest=manifest,
                log_file=log_file,
            )
    else:
        success_count = 0
        max_rounds = max(1, int(max_search_rounds))
        for round_no in range(1, max_rounds + 1):
            search_rounds_completed = round_no
            if success_count >= effective_target:
                break
            remaining = effective_target - success_count
            round_by_key: dict[str, Candidate] = {}
            round_order: list[str] = []
            round_existing_by_key: dict[str, Candidate] = {}
            round_existing_order: list[str] = []
            query_calls_this_round = 0

            for q in clean_queries:
                if len(round_order) >= max(candidates_per_round, remaining * max(2, candidate_pool_factor)):
                    break
                _t_search = time.monotonic()
                found, provider_timings = _search_one_query_parallel(
                    q,
                    email=email,
                    max_items=effective_max_per_query,
                    providers=clean_providers,
                    page=round_no,
                    options=search_options,
                    provider_workers=search_workers,
                    log_file=log_file,
                )
                _timer_add("search", _t_search)
                for _provider_timing_key, _provider_timing_value in provider_timings.items():
                    timing[_provider_timing_key] = timing.get(_provider_timing_key, 0.0) + _provider_timing_value
                searched_query_count += 1
                query_calls_this_round += 1
                _t_ledger = time.monotonic()
                for cand in found:
                    cand_keys = candidate_ledger_keys(cand)

                    # Library memory avoids duplicate downloads. When semantic
                    # selection is available, defer counting existing papers until
                    # old and new candidates have been judged together for this query.
                    rec = ledger.lookup_candidate(cand)
                    if not redownload and ledger.is_usable(rec):
                        if candidate_reranker is not None:
                            _merge_into_ordered_pool(round_existing_by_key, round_existing_order, cand)
                        elif success_count < effective_target and not (cand_keys & counted_existing_keys):
                            existing_usable += 1
                            success_count += 1
                            counted_existing_keys.update(cand_keys)
                            existing_records.append(rec)
                        _add_keys(indexed_keys, cand)
                        continue
                    if not redownload and ledger.is_stable_skip(rec):
                        # A paper-level stable record must not hide a newly
                        # discovered OA copy. The URL-level failure cache is
                        # authoritative for download endpoints; noise and bad
                        # local PDFs remain paper-level exclusions.
                        has_new_download_route = (
                            rec is not None
                            and rec.status == "failed_stable"
                            and not _stable_failed_candidate(cand, failure_cache)
                        )
                        if not has_new_download_route:
                            known_failed_skipped += 1
                            _add_keys(failed_keys, cand)
                            continue
                    if not redownload and ledger.is_transient_skip(rec, retry_failed=retry_failed):
                        transient_failed_skipped += 1
                        _add_keys(failed_keys, cand)
                        continue

                    if not redownload and (_has_any_key(cand, [indexed_keys]) or _is_already_present(cand, skip_dirs)):
                        # Backward compatibility for libraries created before the ledger existed.
                        skipped_already_indexed += 1
                        rec = ledger.record_candidate(cand, status="indexed", query=q)
                        if candidate_reranker is not None:
                            _merge_into_ordered_pool(round_existing_by_key, round_existing_order, cand)
                        elif success_count < effective_target and not (cand_keys & counted_existing_keys):
                            existing_usable += 1
                            success_count += 1
                            counted_existing_keys.update(cand_keys)
                            existing_records.append(rec)
                        _add_keys(indexed_keys, cand)
                        continue
                    if _has_any_key(cand, [seen_keys, attempted_keys, failed_keys]):
                        continue
                    _add_keys(seen_keys, cand)
                    if _stable_failed_candidate(cand, failure_cache):
                        known_failed_skipped += 1
                        ledger.record_candidate(cand, status="failed_stable", query=q, failure_class="known_failure_cache", failure_message="stable failure cache hit")
                        _add_keys(failed_keys, cand)
                        continue
                    if is_noise_publication(cand):
                        noise_skipped += 1
                        ledger.record_candidate(cand, status="skipped_noise", query=q, failure_class="noise_publication", failure_message="noise publication type/title")
                        _add_keys(failed_keys, cand)
                        continue
                    if require_pdf and not is_downloadable_candidate(cand, require_pdf=True) and not str(getattr(cand, "doi", "") or "").strip():
                        ledger.record_candidate(cand, status="failed_stable", query=q, failure_class="no_pdf_url", failure_message="no DOI or plausible PDF endpoint")
                        _add_keys(failed_keys, cand)
                        continue
                    _merge_into_ordered_pool(round_by_key, round_order, cand)
                    _merge_into_ordered_pool(all_candidate_by_key, all_candidate_order, cand)
                _timer_add("ledger_filter", _t_ledger)
                if success_count >= effective_target:
                    break

            round_candidates = [round_by_key[k] for k in round_order]
            query_context = "\n".join(clean_queries[:8])
            if success_count >= effective_target:
                _progress(
                    f"[ledger r{round_no:<2}] target satisfied from existing usable records: "
                    f"{success_count}/{effective_target}",
                    log_file,
                )
                break
            if len(clean_queries) > 8:
                query_context += f"\n... ({len(clean_queries) - 8} more queries)"

            # Bound semantic selection before Unpaywall and download work. The
            # optional callback is invoked at most once; a structured empty
            # selection means that none of this round's candidates matched.
            # Give local semantic ranking a wider, still-bounded pool. The
            # reranker reduces this to fifty before the single optional LLM call.
            if candidate_reranker is not None:
                round_candidates = [round_existing_by_key[k] for k in round_existing_order] + round_candidates
            pre_enrichment_limit = 80 if candidate_reranker is not None else 20
            if candidate_reranker is not None:
                # Existing indexed papers may no longer carry a download URL in
                # current provider metadata, but their title is enough for the
                # shared query-relevance review.
                round_candidates = sorted(
                    (
                        cand
                        for cand in round_candidates
                        if str(getattr(cand, "title", "") or "").strip()
                        and not is_noise_publication(cand)
                    ),
                    key=lambda cand: candidate_rank(cand, query_context),
                    reverse=True,
                )[:pre_enrichment_limit]
            else:
                round_candidates = rank_candidates_for_enrichment(
                    round_candidates,
                    query_context=query_context,
                )[:pre_enrichment_limit]
            llm_selection_completed = False
            semantic_selection_completed = False
            if round_candidates and candidate_reranker is not None and not candidate_reranker_used:
                candidate_reranker_used = True
                round_candidates, candidate_reranker_report = candidate_reranker(
                    round_candidates,
                    query_context,
                )
                semantic_selection_completed = True
                llm_selection_completed = candidate_reranker_report.get("selection_method") == "llm"
                if llm_selection_completed and not candidate_reranker_report.get("llm_error"):
                    for cand in round_candidates:
                        identity = candidate_identity(cand)
                        if identity not in reviewed_selected_identities:
                            reviewed_selected_identities.add(identity)
                            reviewed_selected_order.append(identity)

            # Existing papers can satisfy this query only after the same bounded
            # selector used for new papers retained them. They never enter the
            # download path.
            selected_new: list[Candidate] = []
            for cand in round_candidates:
                rec = ledger.lookup_candidate(cand)
                if not redownload and ledger.is_usable(rec):
                    cand_keys = candidate_ledger_keys(cand)
                    if (
                        semantic_selection_completed
                        and success_count < effective_target
                        and not (cand_keys & counted_existing_keys)
                    ):
                        existing_usable += 1
                        success_count += 1
                        counted_existing_keys.update(cand_keys)
                        existing_records.append(rec)
                    continue
                selected_new.append(cand)
            round_candidates = selected_new
            remaining = effective_target - success_count
            if remaining <= 0:
                _progress(
                    f"[select r{round_no:<2}] target satisfied by query-matched existing papers: "
                    f"{success_count}/{effective_target}",
                    log_file,
                )
                break

            unpaywall_checked = 0
            unpaywall_enriched = 0
            if require_pdf:
                min_downloadable_needed = max(remaining * 2, remaining + max(1, int(download_workers)))
                max_unpaywall_checks = max(remaining * max(2, int(candidate_pool_factor)), effective_target * max(2, int(candidate_pool_factor)))
                max_unpaywall_checks = min(max_unpaywall_checks, max(30, effective_max_per_query))
                unpaywall_checked, unpaywall_enriched, _unpaywall_elapsed = _enrich_unpaywall_limited(
                    round_candidates,
                    email=email,
                    checked_dois=checked_unpaywall_dois,
                    max_checks=max_unpaywall_checks,
                    workers=min(8, max(1, int(download_workers))),
                    round_no=round_no,
                    log_file=log_file,
                    cache_file=meta_dir / "unpaywall_cache.json",
                    min_downloadable_needed=min_downloadable_needed,
                )
                timing["unpaywall_enrich"] = timing.get("unpaywall_enrich", 0.0) + _unpaywall_elapsed

            for cand in round_candidates:
                identity = candidate_identity(cand)
                if (
                    identity in reviewed_selected_identities
                    and not is_strong_downloadable_candidate(cand)
                    and identity not in selected_but_unavailable_by_identity
                ):
                    selected_but_unavailable_by_identity[identity] = _selected_unavailable_row(
                        cand,
                        reason="No direct PDF endpoint was found after Open Access lookup.",
                    )

            eligible_count = _eligible_for_selection(round_candidates, query_context)
            _progress(
                f"[select r{round_no:<2}] eligible={eligible_count}",
                log_file,
            )

            # Apply deterministic downloadability checks to the candidates
            # retained by local ranking and the optional one-shot LLM selector.
            attempt_budget = max(remaining, remaining * max(2, int(candidate_pool_factor)))
            pool_limit = max(attempt_budget, min(max(remaining * max(2, int(candidate_pool_factor)), effective_target * max(2, int(candidate_pool_factor))), effective_max_per_query))
            select_started = time.monotonic()
            selection = select_candidates(
                round_candidates,
                target_count=attempt_budget,
                pool_factor=candidate_pool_factor,
                query_context=query_context,
                max_pool_count=pool_limit,
            )
            select_elapsed = time.monotonic() - select_started
            timing["selection"] = timing.get("selection", 0.0) + select_elapsed
            _progress(
                f"[select r{round_no:<2}] done: selected={len(selection.selected)} elapsed={select_elapsed:.1f}s",
                log_file,
            )
            selected_plan = selection.selected[:attempt_budget]
            if selected_plan and not dry_run:
                _progress(
                    f"[download r{round_no:<2}] start: selected_plan={len(selected_plan)} "
                    f"remaining_target={remaining} attempt_budget={attempt_budget}",
                    log_file,
                )

            round_results: list[DownloadResult] = []
            round_attempted = 0
            if selected_plan and not dry_run:
                # Final guard before scheduling network work. Candidates with only DOI
                # or publisher landing URLs should be recorded as stable failures, not
                # sent to download workers.
                downloadable_plan: list[Candidate] = []
                for cand in selected_plan:
                    if is_strong_downloadable_candidate(cand):
                        downloadable_plan.append(cand)
                    else:
                        rec = ledger.record_candidate(
                            cand,
                            status="failed_stable",
                            query=query_context,
                            failure_class="no_direct_pdf",
                            failure_message="selected candidate had no direct PDF endpoint after enrichment",
                        )
                        known_failed_skipped += 1
                        _add_keys(failed_keys, cand)
                if downloadable_plan:
                    _t_download = time.monotonic()
                    target_needed = max(1, effective_target - success_count)
                    round_results, attempted_candidates = _download_candidates_until_target(
                        downloadable_plan,
                        out_dir=out_dir,
                        email=email,
                        download_workers=download_workers,
                        timeout=timeout,
                        retries=retries,
                        max_mb=max_mb,
                        redownload=redownload,
                        failure_cache=failure_cache,
                        manifest=manifest,
                        log_file=log_file,
                        target_successes=target_needed,
                    )
                    _timer_add("download", _t_download)
                    round_attempted = len(attempted_candidates)
                    for cand in attempted_candidates:
                        _add_keys(attempted_keys, cand)
                    selected_all.extend(attempted_candidates)
                    results_all.extend(round_results)
                    selected_by_identity = {candidate_identity(cand): cand for cand in attempted_candidates}
                    for result in round_results:
                        cand = selected_by_identity.get(result.identity)
                        rec = ledger.record_result(result, query=query_context)
                        if result.status in {"downloaded", "redownloaded", "skipped_existing", "duplicate_pdf"}:
                            success_count += 1
                        elif cand is not None:
                            if (
                                result.identity in reviewed_selected_identities
                                and result.identity not in selected_but_unavailable_by_identity
                            ):
                                selected_but_unavailable_by_identity[result.identity] = _selected_unavailable_row(
                                    result,
                                    reason=_download_failure_summary(result),
                                )
                            _add_keys(failed_keys, cand)
                            if rec.status == "failed_stable":
                                known_failed_skipped += 1
                            elif rec.status == "failed_transient":
                                transient_failed_skipped += 1
            elif dry_run:
                selected_all.extend(selected_plan)
                round_attempted = len(selected_plan)
                results_all = []

            round_success = len(_success_results(round_results))
            if round_attempted or round_success:
                _progress(
                    f"[download r{round_no:<2}] done: attempted={round_attempted} "
                    f"success={round_success} total_success={success_count}/{effective_target}",
                    log_file,
                )
            if not round_candidates and not selected_plan and round_success == 0:
                empty_rounds += 1
            else:
                empty_rounds = 0
            _write_search_log(
                search_log_file,
                {
                    "timestamp_utc": utc_now_iso(),
                    "round": round_no,
                    "query_calls": query_calls_this_round,
                    "new_candidates": len(round_candidates),
                    "selected_plan": len(selected_plan),
                    "unpaywall_checked": unpaywall_checked,
                    "unpaywall_enriched": unpaywall_enriched,
                    "attempted_downloads": round_attempted,
                    "round_results": _counts(round_results),
                    "success_total": success_count,
                    "target": effective_target,
                    "existing_usable": existing_usable,
                    "known_failed_skipped": known_failed_skipped,
                    "transient_failed_skipped": transient_failed_skipped,
                    "noise_skipped": noise_skipped,
                },
            )
            if dry_run:
                break
            # A successful LLM decision is authoritative for this ingest. Do
            # not search another page to fill the target with unreviewed hits.
            if llm_selection_completed:
                break
            if success_count >= effective_target:
                break
            if empty_rounds >= 2:
                break

    # Final reports aggregate all rounds.
    all_candidates = [all_candidate_by_key[k] for k in all_candidate_order]
    _write_candidate_jsonl(candidates_file, all_candidates)
    _write_candidate_jsonl(selected_candidates_file, selected_all)
    selected_but_unavailable = [
        selected_but_unavailable_by_identity[identity]
        for identity in reviewed_selected_order
        if identity in selected_but_unavailable_by_identity
    ][:effective_target]

    final_selection = select_candidates(
        all_candidates,
        target_count=effective_target if effective_target > 0 else 0,
        pool_factor=candidate_pool_factor,
        query_context="\n".join(clean_queries[:8]),
    )
    final_selection = type(final_selection)(
        selected=selected_all,
        rejected=final_selection.rejected,
        report={
            **final_selection.report,
            "mode": "loop_until_target",
            "selection_stage": "download_after_relevance_review",
            "actual_selected_count": len(selected_all),
            "candidate_reranker": candidate_reranker_report,
            "selected_but_unavailable": selected_but_unavailable,
        },
    )
    write_selection_report(selection_report_file, final_selection)

    summary_file = write_summary(out_dir, clean_queries, selected_all, results_all, started)

    counts = _counts(results_all)
    if skipped_already_indexed:
        counts["skipped_already_indexed"] = skipped_already_indexed

    downloaded_papers = _downloaded_papers_from_results(results_all)
    existing_papers = _existing_papers_from_records(existing_records)
    usable_papers = [*existing_papers, *downloaded_papers]
    new_success_total = len(_success_results(results_all))
    usable_total = existing_usable + new_success_total
    new_downloaded_count = len(downloaded_papers)

    pipeline_summary = {
        "timestamp_utc": utc_now_iso(),
        "query_count": len(clean_queries),
        "searched_query_count": searched_query_count,
        "search_rounds": search_rounds_completed,
        "unique_candidate_count_after_skip": len(all_candidates),
        "candidate_pool_count": len(all_candidates),
        "selected_count": len(selected_all),
        "attempted_downloads": len(results_all),
        "skipped_already_indexed": skipped_already_indexed,
        "existing_usable": existing_usable,
        "new_success_total": new_success_total,
        "new_downloaded": new_downloaded_count,
        "known_failed_skipped": known_failed_skipped,
        "transient_failed_skipped": transient_failed_skipped,
        "noise_skipped": noise_skipped,
        "result_counts": counts,
        "existing_papers": [paper.__dict__ for paper in existing_papers],
        "downloaded_papers": [paper.__dict__ for paper in downloaded_papers],
        "usable_papers": [paper.__dict__ for paper in usable_papers],
        "selected_but_unavailable": selected_but_unavailable,
        "timing": {**{k: round(v, 3) for k, v in timing.items()}, "total": round(time.monotonic() - started, 3)},
        "ledger_file": str(ledger_file),
        "selection_report": str(selection_report_file),
        "query_report": str(query_report_file),
        "target_papers": effective_target,
        "target_reached": usable_total >= effective_target if effective_target > 0 else True,
    }
    (meta_dir / "pipeline_download_summary.json").write_text(
        json.dumps(pipeline_summary, ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )
    query_report_file.parent.mkdir(parents=True, exist_ok=True)
    query_report_file.write_text(
        json.dumps(pipeline_summary, ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )

    return DownloadSummary(
        out_dir=out_dir,
        query_count=len(clean_queries),
        searched_query_count=searched_query_count,
        unique_candidate_count=len(all_candidates) + skipped_already_indexed,
        candidate_pool_count=len(all_candidates),
        selected_count=len(selected_all),
        attempted_downloads=len(results_all),
        skipped_already_indexed=skipped_already_indexed,
        existing_usable=existing_usable,
        known_failed_skipped=known_failed_skipped,
        transient_failed_skipped=transient_failed_skipped,
        noise_skipped=noise_skipped,
        result_counts=counts,
        downloaded_papers=downloaded_papers,
        existing_papers=existing_papers,
        usable_papers=usable_papers,
        selected_but_unavailable=selected_but_unavailable,
        timing={**{k: round(v, 3) for k, v in timing.items()}, "total": round(time.monotonic() - started, 3)},
        manifest_file=manifest_file,
        summary_file=summary_file,
        selection_report_file=selection_report_file,
        query_report_file=query_report_file,
        search_rounds=search_rounds_completed,
        target_reached=usable_total >= effective_target if effective_target > 0 else True,
    )
