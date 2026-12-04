#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Small library-level ledger for repeated paper ingestion runs.

The downloader manifest is an append-only run log for files in the inbox.  This
ledger is the library memory: it remembers papers that were already downloaded,
indexed, known-stable failures, transient failures, and noise records across
multiple invocations.
"""

from __future__ import annotations

import csv
import json
import re
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable, Sequence

from .downloader_legacy import (
    Candidate,
    DownloadResult,
    STABLE_FAILURE_CLASSES,
    candidate_key,
    candidate_urls,
    classify_failure_reason,
    normalize_title,
    utc_now_iso,
)

USABLE_STATUSES = {"downloaded", "indexed", "duplicate_pdf", "skipped_existing"}
STABLE_SKIP_STATUSES = {"failed_stable", "bad_pdf", "skipped_noise"}
TRANSIENT_STATUS = "failed_transient"


@dataclass(frozen=True)
class LedgerRecord:
    candidate_key: str
    keys: list[str]
    status: str
    title: str = ""
    year: int | None = None
    venue: str = ""
    provider: str = ""
    doi: str = ""
    path: str = ""
    sha256: str = ""
    failure_class: str = ""
    failure_message: str = ""
    first_seen_at: str = ""
    last_seen_at: str = ""
    last_query: str = ""


def _title_key(title: str, year: int | str | None = None) -> str:
    norm = normalize_title(str(title or ""))
    if not norm:
        return ""
    return f"title:{norm}:{year or ''}"


def candidate_ledger_keys(cand: Candidate) -> set[str]:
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
    pmcid = str(getattr(cand, "pmcid", "") or "").strip().lower()
    if pmcid:
        keys.add(f"pmcid:{pmcid}")
    for url in candidate_urls(cand):
        if url:
            keys.add("url:" + url.strip().lower())
    tk = _title_key(str(getattr(cand, "title", "") or ""), getattr(cand, "year", None))
    if tk:
        keys.add(tk)
        # yearless alias helps match manifest rows that may not store year.
        keys.add(tk.rsplit(":", 1)[0] + ":")
    return keys


def result_ledger_keys(result: DownloadResult) -> set[str]:
    cand = Candidate(
        provider=str(getattr(result, "provider", "") or ""),
        title=str(getattr(result, "title", "") or ""),
        year=getattr(result, "year", None),
        doi=str(getattr(result, "doi", "") or ""),
        arxiv_id=str(getattr(result, "arxiv_id", "") or ""),
        openalex_id=str(getattr(result, "openalex_id", "") or ""),
        chemrxiv_id=str(getattr(result, "chemrxiv_id", "") or ""),
        pdf_url=str(getattr(result, "pdf_url", "") or ""),
        source_query=str(getattr(result, "source_query", "") or ""),
        venue=str(getattr(result, "venue", "") or ""),
        publisher=str(getattr(result, "publisher", "") or ""),
        work_type=str(getattr(result, "work_type", "") or ""),
        cited_by_count=getattr(result, "cited_by_count", None),
    )
    return candidate_ledger_keys(cand)


def _classify_download_result(result: DownloadResult) -> tuple[str, str, str]:
    status = str(getattr(result, "status", "") or "")
    message = str(getattr(result, "message", "") or "")
    if status in {"downloaded", "redownloaded", "skipped_existing"}:
        return "downloaded", "", message
    if status == "duplicate_pdf":
        return "duplicate_pdf", "", message
    if status == "skipped_known_failed":
        return "failed_stable", "known_stable_failure", message
    if status == "failed":
        reasons: list[str] = []
        if message:
            reasons.append(message)
        for _url, msg in getattr(result, "failed_links", ()) or ():
            if msg:
                reasons.append(str(msg))
        combined = " | ".join(reasons) or message or "download failed"
        classes = {classify_failure_reason(r) for r in reasons or [combined]}
        stable = bool(classes & set(STABLE_FAILURE_CLASSES))
        return ("failed_stable" if stable else "failed_transient"), ",".join(sorted(classes)), combined[:1000]
    return status or "seen", "", message


class PaperLedger:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.records_by_primary: dict[str, LedgerRecord] = {}
        self.records_by_key: dict[str, LedgerRecord] = {}
        self._load()

    def _load(self) -> None:
        if not self.path.exists():
            return
        for line in self.path.read_text(encoding="utf-8", errors="replace").splitlines():
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                rec = LedgerRecord(
                    candidate_key=str(row.get("candidate_key") or ""),
                    keys=[str(x) for x in row.get("keys") or [] if str(x)],
                    status=str(row.get("status") or "seen"),
                    title=str(row.get("title") or ""),
                    year=row.get("year"),
                    venue=str(row.get("venue") or ""),
                    provider=str(row.get("provider") or ""),
                    doi=str(row.get("doi") or ""),
                    path=str(row.get("path") or ""),
                    sha256=str(row.get("sha256") or ""),
                    failure_class=str(row.get("failure_class") or ""),
                    failure_message=str(row.get("failure_message") or ""),
                    first_seen_at=str(row.get("first_seen_at") or ""),
                    last_seen_at=str(row.get("last_seen_at") or ""),
                    last_query=str(row.get("last_query") or ""),
                )
            except Exception:
                continue
            if not rec.candidate_key:
                continue
            self.records_by_primary[rec.candidate_key] = rec
            for key in [rec.candidate_key, *rec.keys]:
                if key:
                    self.records_by_key[key] = rec

    def lookup_candidate(self, cand: Candidate) -> LedgerRecord | None:
        for key in candidate_ledger_keys(cand):
            rec = self.records_by_key.get(key)
            if rec is not None:
                return rec
        return None

    def _append(self, row: dict[str, Any]) -> LedgerRecord:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        now = utc_now_iso()
        candidate_key_value = str(row.get("candidate_key") or "")
        old = self.records_by_primary.get(candidate_key_value)
        if old and not row.get("first_seen_at"):
            row["first_seen_at"] = old.first_seen_at or now
        row.setdefault("first_seen_at", now)
        row["last_seen_at"] = now
        keys = [str(k) for k in row.get("keys") or [] if str(k)]
        if candidate_key_value and candidate_key_value not in keys:
            keys.insert(0, candidate_key_value)
        row["keys"] = sorted(set(keys))
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
        rec = LedgerRecord(
            candidate_key=candidate_key_value,
            keys=row["keys"],
            status=str(row.get("status") or "seen"),
            title=str(row.get("title") or ""),
            year=row.get("year"),
            venue=str(row.get("venue") or ""),
            provider=str(row.get("provider") or ""),
            doi=str(row.get("doi") or ""),
            path=str(row.get("path") or ""),
            sha256=str(row.get("sha256") or ""),
            failure_class=str(row.get("failure_class") or ""),
            failure_message=str(row.get("failure_message") or ""),
            first_seen_at=str(row.get("first_seen_at") or ""),
            last_seen_at=str(row.get("last_seen_at") or ""),
            last_query=str(row.get("last_query") or ""),
        )
        self.records_by_primary[rec.candidate_key] = rec
        for key in [rec.candidate_key, *rec.keys]:
            self.records_by_key[key] = rec
        return rec

    def record_candidate(self, cand: Candidate, *, status: str = "seen", query: str = "", failure_class: str = "", failure_message: str = "") -> LedgerRecord:
        keys = sorted(candidate_ledger_keys(cand))
        primary = candidate_key(cand) or (keys[0] if keys else "")
        return self._append({
            "candidate_key": primary,
            "keys": keys,
            "status": status,
            "title": str(getattr(cand, "title", "") or ""),
            "year": getattr(cand, "year", None),
            "venue": str(getattr(cand, "venue", "") or ""),
            "provider": str(getattr(cand, "provider", "") or ""),
            "doi": str(getattr(cand, "doi", "") or ""),
            "path": "",
            "sha256": "",
            "failure_class": failure_class,
            "failure_message": failure_message,
            "last_query": query,
        })

    def record_result(self, result: DownloadResult, *, query: str = "") -> LedgerRecord:
        keys = sorted(result_ledger_keys(result))
        primary = keys[0] if keys else str(getattr(result, "identity", "") or "")
        status, failure_class, failure_message = _classify_download_result(result)
        return self._append({
            "candidate_key": primary,
            "keys": keys,
            "status": status,
            "title": str(getattr(result, "title", "") or ""),
            "year": getattr(result, "year", None),
            "venue": str(getattr(result, "venue", "") or ""),
            "provider": str(getattr(result, "provider", "") or ""),
            "doi": str(getattr(result, "doi", "") or ""),
            "path": str(getattr(result, "path", "") or ""),
            "sha256": str(getattr(result, "sha256", "") or ""),
            "failure_class": failure_class,
            "failure_message": failure_message,
            "last_query": query,
        })

    def sync_indexed_from_manifest(self, manifest_path: Path) -> int:
        manifest_path = Path(manifest_path)
        if not manifest_path.exists():
            return 0
        count = 0
        with manifest_path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                title = str(row.get("title") or "").strip()
                doi = str(row.get("doi") or "").strip().lower()
                if not title and not doi:
                    continue
                cand = Candidate(
                    provider="indexed",
                    title=title,
                    year=row.get("year") or None,
                    doi=doi,
                    venue=str(row.get("venue") or ""),
                    publisher=str(row.get("publisher") or ""),
                    work_type=str(row.get("work_type") or ""),
                )
                old = self.lookup_candidate(cand)
                if old is not None and old.status == "indexed":
                    continue
                candidate_keys = candidate_ledger_keys(cand)
                keys = sorted(candidate_keys | set(old.keys if old else []))
                primary = old.candidate_key if old else (candidate_key(cand) or (keys[0] if keys else ""))
                file_location = str(row.get("file_location") or "").strip()
                self._append({
                    "candidate_key": primary,
                    "keys": keys,
                    "status": "indexed",
                    "title": title or (old.title if old else ""),
                    "year": row.get("year") or (old.year if old else None),
                    "venue": str(row.get("venue") or (old.venue if old else "")),
                    "provider": old.provider if old else "indexed",
                    "doi": doi or (old.doi if old else ""),
                    "path": old.path if old and old.path else str(manifest_path.parent / file_location) if file_location else "",
                    "sha256": old.sha256 if old else "",
                    "failure_class": "",
                    "failure_message": "",
                    "last_query": old.last_query if old else "",
                })
                count += 1
        return count

    def is_usable(self, rec: LedgerRecord | None) -> bool:
        return bool(rec and rec.status in USABLE_STATUSES)

    def is_stable_skip(self, rec: LedgerRecord | None) -> bool:
        return bool(rec and rec.status in STABLE_SKIP_STATUSES)

    def is_transient_skip(self, rec: LedgerRecord | None, *, retry_failed: bool = False) -> bool:
        return bool(rec and rec.status == TRANSIENT_STATUS and not retry_failed)
