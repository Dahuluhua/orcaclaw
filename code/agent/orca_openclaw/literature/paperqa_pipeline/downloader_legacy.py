#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-access literature downloader used by the PaperQA ingest pipeline.

Usage:
  python downloader_legacy.py /path/to/output_dir --queries queries.txt

Recommended:
  python downloader_legacy.py /path/to/output_dir --queries queries.txt --email your.email@example.com

What it does:
  1. Search OpenAlex, Crossref, Europe PMC, and arXiv using explicit queries.
  2. Enrich DOI records through Unpaywall when an email is available.
  3. Globally deduplicate candidates by DOI, arXiv ID, OpenAlex ID, then normalized title/year.
  4. Download only open/direct PDF URLs it can access normally.
  5. Validate PDF magic bytes, skip known failures, skip existing files, and hash-dedupe identical PDFs.
  6. Write manifest/log/failure files into the target directory.

This script is for open-access / normally accessible PDFs only. It does not bypass paywalls.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import os
import re
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

SCRIPT_VERSION = "1.0.0"
DEFAULT_UA = "chem-autonomous-paper-downloader/{version} (mailto:{email})"
DEFAULT_EMAIL = os.environ.get("PAPER_EMAIL") or os.environ.get("UNPAYWALL_EMAIL") or "zby26754980@mail.ustc.edu.cn"
DEFAULT_PROVIDERS = ("openalex", "arxiv", "europepmc", "crossref")
ALL_PROVIDERS = ("openalex", "chemrxiv", "arxiv", "europepmc", "crossref")


STABLE_FAILURE_CLASSES = {"landing_url", "not_pdf", "http_403", "http_404", "no_pdf_url"}
PRINT_LOCK = threading.Lock()


@dataclass(frozen=True)
class SearchOptions:
    year_from: Optional[int] = None
    year_to: Optional[int] = None
    venue: str = ""
    issn: str = ""
    work_type: str = ""
    require_pdf: bool = False
    include_preprints: bool = True
    peer_reviewed_only: bool = False
    openalex_api_key: str = ""


def normalize_issn(issn: str) -> str:
    text = re.sub(r"[^0-9Xx]", "", str(issn or ""))
    if len(text) == 8:
        return f"{text[:4]}-{text[4:]}".upper()
    return str(issn or "").strip()


def _year_matches(year: Optional[int], options: SearchOptions | None) -> bool:
    if options is None or year is None:
        return True
    if options.year_from is not None and year < options.year_from:
        return False
    if options.year_to is not None and year > options.year_to:
        return False
    return True


def _text_contains(haystack: str, needle: str) -> bool:
    hay = normalize_title(haystack)
    nee = normalize_title(needle)
    return not nee or nee in hay


def candidate_matches_options(cand: "Candidate", options: SearchOptions | None) -> bool:
    if options is None:
        return True
    if not _year_matches(cand.year, options):
        return False
    if options.venue and not _text_contains(getattr(cand, "venue", ""), options.venue):
        # Venue matching is a post-filter only when the provider exposes venue metadata.
        # If the candidate has no venue yet, keep it so later provider/Unpaywall merges can fill it.
        if getattr(cand, "venue", ""):
            return False
    if options.work_type and options.work_type.lower() not in str(getattr(cand, "work_type", "") or "").lower():
        return False
    provider = str(getattr(cand, "provider", "") or "").lower()
    wtype = str(getattr(cand, "work_type", "") or "").lower()
    if options.peer_reviewed_only and ("arxiv" in provider or "chemrxiv" in provider or "preprint" in wtype):
        return False
    if not options.include_preprints and ("arxiv" in provider or "chemrxiv" in provider or "preprint" in wtype):
        return False
    if getattr(cand, "is_retracted", False):
        return False
    return True


def _add_date_filters(filters: list[str], options: SearchOptions | None) -> None:
    if not options:
        return
    if options.year_from is not None:
        filters.append(f"from_publication_date:{options.year_from}-01-01")
    if options.year_to is not None:
        filters.append(f"to_publication_date:{options.year_to}-12-31")



@dataclass
class Candidate:
    provider: str
    title: str = ""
    year: Optional[int] = None
    doi: str = ""
    arxiv_id: str = ""
    openalex_id: str = ""
    chemrxiv_id: str = ""
    pdf_url: str = ""
    alternate_pdf_urls: Tuple[str, ...] = ()
    oa_url: str = ""
    source_query: str = ""
    venue: str = ""
    publisher: str = ""
    work_type: str = ""
    cited_by_count: Optional[int] = None
    is_retracted: bool = False


@dataclass
class DownloadResult:
    status: str
    identity: str
    title: str = ""
    year: Optional[int] = None
    doi: str = ""
    arxiv_id: str = ""
    openalex_id: str = ""
    chemrxiv_id: str = ""
    provider: str = ""
    source_query: str = ""
    venue: str = ""
    publisher: str = ""
    work_type: str = ""
    cited_by_count: Optional[int] = None
    path: str = ""
    pdf_url: str = ""
    sha256: str = ""
    duplicate_of: str = ""
    message: str = ""
    failed_links: Tuple[Tuple[str, str], ...] = ()


class FileLock:
    def __init__(self, path: Path, stale_after: int = 3600):
        self.path = path
        self.stale_after = stale_after
        self.fd: Optional[int] = None

    def acquire(self, timeout: float = 30.0, poll: float = 0.2) -> bool:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        deadline = time.monotonic() + max(0.0, timeout)
        while True:
            try:
                self.fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(self.fd, f"pid={os.getpid()} time={time.time()}\n".encode("utf-8"))
                return True
            except FileExistsError:
                self._remove_if_stale()
                if time.monotonic() >= deadline:
                    return False
                time.sleep(poll)

    def release(self) -> None:
        if self.fd is not None:
            try:
                os.close(self.fd)
            except OSError:
                pass
            self.fd = None
        try:
            self.path.unlink()
        except FileNotFoundError:
            pass

    def _remove_if_stale(self) -> None:
        try:
            age = time.time() - self.path.stat().st_mtime
        except FileNotFoundError:
            return
        if age > self.stale_after:
            try:
                self.path.unlink()
            except FileNotFoundError:
                pass

    def __enter__(self) -> "FileLock":
        if not self.acquire():
            raise RuntimeError(f"Could not acquire lock: {self.path}")
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.release()


class FailureCache:
    def __init__(self, path: Path):
        self.path = path
        self.rows: Dict[Tuple[str, str], Dict[str, str]] = {}
        self._load()

    def _load(self) -> None:
        if not self.path.exists():
            return
        try:
            with self.path.open("r", encoding="utf-8", newline="") as f:
                reader = csv.DictReader(f, delimiter="\t")
                for row in reader:
                    identity = row.get("identity", "")
                    url = row.get("url", "")
                    if identity and url:
                        self.rows[(identity, url)] = row
        except Exception:
            return

    def should_skip_url(self, url: str) -> bool:
        for (_identity, cached_url), row in self.rows.items():
            if cached_url == url and row.get("reason_class") in STABLE_FAILURE_CLASSES:
                return True
        return False

    def should_skip_identity_no_url(self, identity: str) -> bool:
        synthetic = f"identity:{identity}"
        row = self.rows.get((identity, synthetic))
        return bool(row and row.get("reason_class") in STABLE_FAILURE_CLASSES)

    def merge_results(self, results: Iterable[DownloadResult]) -> int:
        changed = 0
        now = utc_now_iso()
        for result in results:
            rows: List[Tuple[str, str, str, str]] = []
            if result.status == "failed" and result.message and not result.failed_links:
                rows.append((result.identity, f"identity:{result.identity}", result.message, classify_failure_reason(result.message)))
            for url, msg in result.failed_links:
                if url:
                    rows.append((result.identity, url, msg, classify_failure_reason(msg)))
            for identity, url, reason, reason_class in rows:
                safe_reason = " ".join(str(reason).split())[:1000]
                key = (identity, url)
                if key in self.rows:
                    row = self.rows[key]
                    try:
                        attempts = int(row.get("attempts", "1")) + 1
                    except ValueError:
                        attempts = 2
                    row.update({"reason": safe_reason, "reason_class": reason_class, "last_seen": now, "attempts": str(attempts)})
                else:
                    self.rows[key] = {
                        "identity": identity,
                        "url": url,
                        "reason": safe_reason,
                        "reason_class": reason_class,
                        "first_seen": now,
                        "last_seen": now,
                        "attempts": "1",
                    }
                changed += 1
        if changed:
            self.write()
        return changed

    def write(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        lock_path = self.path.parent / ".locks" / f"{self.path.name}.lock"
        with FileLock(lock_path):
            with self.path.open("w", encoding="utf-8", newline="") as f:
                fieldnames = ["identity", "url", "reason", "reason_class", "first_seen", "last_seen", "attempts"]
                writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", extrasaction="ignore")
                writer.writeheader()
                for key in sorted(self.rows):
                    writer.writerow(self.rows[key])


class Manifest:
    def __init__(self, path: Path):
        self.path = path
        self.rows_by_identity: Dict[str, Dict[str, Any]] = {}
        self.hash_to_identity: Dict[str, str] = {}
        self._load()

    def _load(self) -> None:
        if not self.path.exists():
            return
        try:
            for line in self.path.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                row = json.loads(line)
                identity = str(row.get("identity", ""))
                if not identity:
                    continue
                self.rows_by_identity[identity] = row
                sha = str(row.get("sha256", ""))
                path = str(row.get("path", ""))
                status = str(row.get("status", ""))
                if sha and path and status in {"downloaded", "skipped_existing", "redownloaded"}:
                    self.hash_to_identity.setdefault(sha, identity)
        except Exception:
            return

    def valid_existing_path(self, identity: str) -> str:
        row = self.rows_by_identity.get(identity) or {}
        path = str(row.get("path", ""))
        if path and Path(path).exists() and pdf_is_valid(Path(path)):
            return path
        return ""

    def known_hash_owner(self, sha256: str) -> str:
        return self.hash_to_identity.get(sha256, "")

    def append(self, result: DownloadResult) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        row = asdict(result)
        row["timestamp_utc"] = utc_now_iso()
        row["script_version"] = SCRIPT_VERSION
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
        self.rows_by_identity[result.identity] = row
        if result.sha256:
            self.hash_to_identity.setdefault(result.sha256, result.identity)

    def append_many(self, results: Iterable[DownloadResult]) -> None:
        for result in results:
            self.append(result)


def log_print(message: str) -> None:
    with PRINT_LOCK:
        print(message, flush=True)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def safe_filename(text: str, max_len: int = 180) -> str:
    text = html.unescape(str(text or ""))
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[\\/:*?\"<>|\x00-\x1f]+", "_", text)
    text = re.sub(r"\s+", "_", text.strip())
    text = re.sub(r"_+", "_", text).strip("._- ")
    if not text:
        text = "untitled"
    return text[:max_len].rstrip("._- ") or "untitled"


def normalize_doi(doi: str) -> str:
    doi = html.unescape(str(doi or "")).strip()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi, flags=re.I)
    doi = doi.strip().strip(".")
    return doi.lower()


def normalize_title(title: str) -> str:
    title = html.unescape(str(title or ""))
    title = unicodedata.normalize("NFKC", title).lower()
    title = re.sub(r"<[^>]+>", " ", title)
    title = re.sub(r"[^\w\s]+", " ", title, flags=re.UNICODE)
    title = re.sub(r"\b(the|a|an)\b", " ", title)
    title = re.sub(r"\s+", " ", title).strip()
    return title


def first_nonempty(*values: Any) -> str:
    for value in values:
        if isinstance(value, str) and value.strip():
            return html.unescape(value.strip())
    return ""


def first_year(*values: Any) -> Optional[int]:
    for value in values:
        if isinstance(value, int) and 1500 <= value <= 2200:
            return value
        text = str(value or "")
        m = re.search(r"(19|20|21)\d{2}", text)
        if m:
            return int(m.group(0))
    return None


def candidate_key(cand: Candidate) -> str:
    if cand.doi:
        return "doi:" + cand.doi.lower()
    if cand.arxiv_id:
        return "arxiv:" + cand.arxiv_id.lower()
    if cand.chemrxiv_id:
        return "chemrxiv:" + cand.chemrxiv_id.lower()
    if cand.openalex_id:
        return "openalex:" + cand.openalex_id.lower()
    if cand.pdf_url:
        return "pdf:" + requote_url(cand.pdf_url).lower()
    title_key = normalize_title(cand.title)
    return f"title:{title_key}:{cand.year or ''}"


def candidate_identity(cand: Candidate) -> str:
    if cand.doi:
        return "doi_" + safe_filename(cand.doi.replace("/", "_"), 180)
    if cand.arxiv_id:
        return "arxiv_" + safe_filename(cand.arxiv_id, 180)
    if cand.chemrxiv_id:
        return "chemrxiv_" + safe_filename(cand.chemrxiv_id.rsplit("/", 1)[-1], 180)
    if cand.openalex_id:
        return "openalex_" + safe_filename(cand.openalex_id.rsplit("/", 1)[-1], 180)
    title_key = safe_filename(cand.title, 120)
    suffix = hashlib.sha1(f"{cand.title}|{cand.year}".encode("utf-8", errors="ignore")).hexdigest()[:10]
    return safe_filename(f"title_{title_key}_{cand.year or 'unknown'}_{suffix}", 180)


def merge_candidate(existing: Candidate, new: Candidate) -> Candidate:
    providers = []
    for p in re.split(r"\+", existing.provider or "") + re.split(r"\+", new.provider or ""):
        p = p.strip()
        if p and p not in providers:
            providers.append(p)
    existing.provider = "+".join(providers)
    existing.title = first_nonempty(existing.title, new.title)
    existing.year = existing.year or new.year
    existing.doi = first_nonempty(existing.doi, new.doi)
    existing.arxiv_id = first_nonempty(existing.arxiv_id, new.arxiv_id)
    existing.openalex_id = first_nonempty(existing.openalex_id, new.openalex_id)
    existing.chemrxiv_id = first_nonempty(getattr(existing, "chemrxiv_id", ""), getattr(new, "chemrxiv_id", ""))
    pdf_urls: List[str] = []
    for url in (
        existing.pdf_url,
        *getattr(existing, "alternate_pdf_urls", ()),
        new.pdf_url,
        *getattr(new, "alternate_pdf_urls", ()),
    ):
        clean_url = first_nonempty(url)
        if clean_url and clean_url not in pdf_urls:
            pdf_urls.append(clean_url)
        if len(pdf_urls) >= 8:
            break
    existing.pdf_url = pdf_urls[0] if pdf_urls else ""
    existing.alternate_pdf_urls = tuple(pdf_urls[1:])
    existing.oa_url = first_nonempty(existing.oa_url, new.oa_url)
    existing.source_query = first_nonempty(existing.source_query, new.source_query)
    existing.venue = first_nonempty(getattr(existing, "venue", ""), getattr(new, "venue", ""))
    existing.publisher = first_nonempty(getattr(existing, "publisher", ""), getattr(new, "publisher", ""))
    existing.work_type = first_nonempty(getattr(existing, "work_type", ""), getattr(new, "work_type", ""))
    existing.cited_by_count = getattr(existing, "cited_by_count", None) if getattr(existing, "cited_by_count", None) is not None else getattr(new, "cited_by_count", None)
    existing.is_retracted = bool(getattr(existing, "is_retracted", False) or getattr(new, "is_retracted", False))
    return existing


def merge_candidates(candidates: Iterable[Candidate]) -> List[Candidate]:
    by_key: Dict[str, Candidate] = {}
    order: List[str] = []
    for cand in candidates:
        key = candidate_key(cand)
        if key in by_key:
            by_key[key] = merge_candidate(by_key[key], cand)
        else:
            by_key[key] = cand
            order.append(key)
    return [by_key[k] for k in order]


def requote_url(url: str) -> str:
    url = html.unescape(str(url or "").strip())
    if not url:
        return ""
    parts = urllib.parse.urlsplit(url)
    if not parts.scheme:
        return url
    netloc = parts.netloc.encode("idna").decode("ascii", errors="ignore")
    path = urllib.parse.quote(urllib.parse.unquote(parts.path), safe="/%:@")
    query = urllib.parse.quote(urllib.parse.unquote(parts.query), safe="=&%:+,;/?@")
    return urllib.parse.urlunsplit((parts.scheme, netloc, path, query, parts.fragment))


def http_bytes(url: str, *, email: str, accept: str = "*/*", timeout: int = 45, retries: int = 2) -> Tuple[bytes, Dict[str, str], int]:
    url = requote_url(url)
    headers = {
        "User-Agent": DEFAULT_UA.format(version=SCRIPT_VERSION, email=email),
        "Accept": accept,
        "Connection": "close",
    }
    last_error: Optional[BaseException] = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                status = getattr(resp, "status", 200)
                data = resp.read()
                return data, dict(resp.headers.items()), status
        except urllib.error.HTTPError as exc:
            # Retry transient API failures; expose stable client errors immediately.
            if exc.code in {429, 500, 502, 503, 504} and attempt < retries:
                last_error = exc
                retry_after = exc.headers.get("Retry-After") if hasattr(exc, "headers") else None
                try:
                    delay = float(retry_after)
                except Exception:
                    delay = 1.2 * (attempt + 1)
                time.sleep(min(20.0, delay))
                continue
            raise RuntimeError(f"HTTP {exc.code}: {url}") from exc
        except Exception as exc:
            last_error = exc
            if attempt < retries:
                time.sleep(0.8 * (attempt + 1))
    raise RuntimeError(f"{url}: {last_error}")


def get_json(url: str, *, email: str) -> Dict[str, Any]:
    data, _headers, status = http_bytes(url, email=email, accept="application/json,*/*")
    if status >= 400:
        raise RuntimeError(f"HTTP {status}: {url}")
    return json.loads(data.decode("utf-8", errors="replace"))


def get_text(url: str, *, email: str) -> str:
    data, _headers, status = http_bytes(url, email=email, accept="application/atom+xml,application/xml,text/xml,text/plain,*/*")
    if status >= 400:
        raise RuntimeError(f"HTTP {status}: {url}")
    return data.decode("utf-8", errors="replace")


def is_real_pdf_prefix(data: bytes) -> bool:
    return data[:2048].lstrip().startswith(b"%PDF-")


def pdf_is_valid(path: Path) -> bool:
    try:
        with path.open("rb") as f:
            return is_real_pdf_prefix(f.read(2048))
    except OSError:
        return False


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def classify_failure_reason(reason: str) -> str:
    text = str(reason or "").lower()
    if "not a direct pdf" in text or "landing url" in text or "doi/landing" in text:
        return "landing_url"
    if "not a pdf" in text or "magic bytes" in text or "content-type" in text:
        return "not_pdf"
    if "no pdf" in text or "no candidate urls" in text:
        return "no_pdf_url"
    if "http 403" in text:
        return "http_403"
    if "http 404" in text:
        return "http_404"
    if "timeout" in text or "timed out" in text:
        return "timeout"
    if "ssl" in text:
        return "ssl_error"
    if any(code in text for code in ("http 500", "http 502", "http 503", "http 504")):
        return "server_error"
    if "network" in text or "urlopen" in text or "connection" in text:
        return "network_error"
    return "other"


def is_probably_non_pdf_landing_url(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc.lower()
    path = parsed.path.lower().rstrip("/")
    if host in {"doi.org", "dx.doi.org"}:
        return True
    if path.endswith("/abstract") or "/abstract/" in path:
        return True
    return False


def derive_extra_pdf_urls(cand: Candidate) -> List[str]:
    urls: List[str] = []
    # Europe PMC / PubMed Central: if a PMCID appears in any URL, try the canonical PMC PDF endpoint.
    source_urls = [cand.pdf_url, *getattr(cand, "alternate_pdf_urls", ()), cand.oa_url]
    combined = " ".join(source_urls)
    for pmcid in sorted(set(re.findall(r"\bPMC\d+\b", combined, flags=re.I))):
        pmcid = pmcid.upper()
        urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/pdf/")
    # arXiv: normalize abs URLs to pdf URLs.
    for value in source_urls:
        m = re.search(r"arxiv\.org/(?:abs|html)/(\d{4}\.\d{4,5}(?:v\d+)?)", value or "", flags=re.I)
        if m:
            urls.append(f"https://arxiv.org/pdf/{m.group(1)}")
    return urls


def candidate_urls(cand: Candidate) -> List[str]:
    out: List[str] = []
    for url in [
        cand.pdf_url,
        *getattr(cand, "alternate_pdf_urls", ()),
        *derive_extra_pdf_urls(cand),
        cand.oa_url,
    ]:
        url = requote_url(url)
        if url and url not in out:
            out.append(url)
    return out



def _openalex_filter(options: SearchOptions | None) -> str:
    filters: list[str] = []
    if options:
        _add_date_filters(filters, options)
        if options.require_pdf:
            filters.extend(["is_oa:true", "has_pdf_url:true"])
        else:
            filters.append("is_oa:true")
        filters.append("is_retracted:false")
        if options.issn:
            filters.append("primary_location.source.issn:" + normalize_issn(options.issn))
        if options.work_type:
            filters.append("type:" + options.work_type)
        elif options.peer_reviewed_only:
            filters.append("type:article")
    return ",".join(filters)


def _crossref_filter(options: SearchOptions | None) -> str:
    parts: list[str] = []
    if options:
        if options.year_from is not None:
            parts.append(f"from-pub-date:{options.year_from}-01-01")
        if options.year_to is not None:
            parts.append(f"until-pub-date:{options.year_to}-12-31")
        if options.require_pdf:
            parts.append("has-full-text:true")
        if options.issn:
            parts.append("issn:" + normalize_issn(options.issn))
        if options.venue:
            parts.append("container-title:" + options.venue)
        if options.work_type:
            wtype = options.work_type
            if wtype == "article":
                wtype = "journal-article"
            parts.append("type:" + wtype)
    return ",".join(parts)


def _europepmc_query(query: str, options: SearchOptions | None) -> str:
    q = query
    if options:
        if options.require_pdf:
            q = f"({q}) AND (OPEN_ACCESS:y)"
        if options.year_from is not None or options.year_to is not None:
            start = options.year_from if options.year_from is not None else 1500
            end = options.year_to if options.year_to is not None else 2200
            q = f"({q}) AND FIRST_PDATE:[{start}-01-01 TO {end}-12-31]"
        if options.venue:
            q = f"({q}) AND JOURNAL:\"{options.venue}\""
    return q


def _arxiv_query(query: str, options: SearchOptions | None) -> str:
    if re.search(r"\b(all|ti|au|abs|cat|id|submittedDate):", query):
        search_query = query
    else:
        words = [w for w in re.split(r"\s+", query.strip()) if w]
        search_query = " AND ".join(f"all:{w}" for w in words[:8]) or f'all:"{query}"'
    if options and (options.year_from is not None or options.year_to is not None):
        start = f"{options.year_from or 1500}01010000"
        end = f"{options.year_to or 2200}12312359"
        search_query = f"({search_query}) AND submittedDate:[{start} TO {end}]"
    return search_query


def _find_urls_recursive(obj: Any) -> list[str]:
    urls: list[str] = []
    if isinstance(obj, dict):
        for value in obj.values():
            urls.extend(_find_urls_recursive(value))
    elif isinstance(obj, list):
        for value in obj:
            urls.extend(_find_urls_recursive(value))
    elif isinstance(obj, str):
        if obj.startswith("http://") or obj.startswith("https://"):
            urls.append(obj)
    return urls


def _first_pdf_like_url(obj: Any) -> str:
    for url in _find_urls_recursive(obj):
        lower = url.lower()
        if ".pdf" in lower or "/pdf" in lower or "download" in lower:
            return first_nonempty(url)
    return ""


def _first_landing_url(obj: Any) -> str:
    for url in _find_urls_recursive(obj):
        if "chemrxiv" in url.lower():
            return first_nonempty(url)
    urls = _find_urls_recursive(obj)
    return first_nonempty(urls[0] if urls else "")


def search_openalex(query: str, *, email: str, max_items: int, page: int = 1, options: SearchOptions | None = None) -> List[Candidate]:
    params = {
        "search": query,
        "per-page": str(max_items),
        "page": str(max(1, int(page))),
        "sort": "relevance_score:desc",
    }
    if email:
        params["mailto"] = email
    api_key = (options.openalex_api_key if options and options.openalex_api_key else os.environ.get("OPENALEX_API_KEY", "")).strip()
    if api_key:
        params["api_key"] = api_key
    filter_text = _openalex_filter(options)
    if filter_text:
        params["filter"] = filter_text
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
    payload = get_json(url, email=email)
    out: List[Candidate] = []
    for work in payload.get("results", [])[:max_items]:
        doi = normalize_doi(work.get("doi") or "")
        title = first_nonempty(work.get("display_name", ""), work.get("title", ""))
        pdf_urls: List[str] = []
        oa_url = ""
        locations: List[Dict[str, Any]] = []
        for key in ("best_oa_location", "primary_location"):
            loc = work.get(key)
            if isinstance(loc, dict):
                locations.append(loc)
        if isinstance(work.get("locations"), list):
            locations.extend([loc for loc in work["locations"] if isinstance(loc, dict)])
        for loc in locations:
            location_pdf_url = first_nonempty(loc.get("pdf_url", ""))
            if location_pdf_url and location_pdf_url not in pdf_urls and len(pdf_urls) < 8:
                pdf_urls.append(location_pdf_url)
            oa_url = first_nonempty(oa_url, loc.get("landing_page_url", ""))
        oa = work.get("open_access")
        if isinstance(oa, dict):
            oa_url = first_nonempty(oa_url, oa.get("oa_url", ""))
        venue = ""
        publisher = ""
        for loc in locations:
            source = loc.get("source") if isinstance(loc, dict) else None
            if isinstance(source, dict):
                venue = first_nonempty(venue, source.get("display_name", ""))
                publisher = first_nonempty(publisher, source.get("host_organization_name", ""), source.get("host_organization", ""))
        cand = Candidate(
            provider="openalex",
            title=title,
            year=first_year(work.get("publication_year")),
            doi=doi,
            openalex_id=first_nonempty(work.get("id", "")),
            pdf_url=pdf_urls[0] if pdf_urls else "",
            alternate_pdf_urls=tuple(pdf_urls[1:]),
            oa_url=oa_url,
            source_query=query,
            venue=venue,
            publisher=publisher,
            work_type=first_nonempty(work.get("type", "")),
            cited_by_count=work.get("cited_by_count") if isinstance(work.get("cited_by_count"), int) else None,
            is_retracted=bool(work.get("is_retracted", False)),
        )
        if candidate_matches_options(cand, options):
            out.append(cand)
    return out


def lookup_unpaywall(doi: str, *, email: str) -> Optional[Candidate]:
    doi = normalize_doi(doi)
    if not doi or not email:
        return None
    url = f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}?" + urllib.parse.urlencode({"email": email})
    payload = get_json(url, email=email)
    best = payload.get("best_oa_location")
    best = best if isinstance(best, dict) else {}
    locations: List[Dict[str, Any]] = [best] if best else []
    if isinstance(payload.get("oa_locations"), list):
        locations.extend(location for location in payload["oa_locations"] if isinstance(location, dict))
    pdf_urls: List[str] = []
    for location in locations:
        location_pdf_url = first_nonempty(location.get("url_for_pdf", ""))
        if location_pdf_url and location_pdf_url not in pdf_urls and len(pdf_urls) < 8:
            pdf_urls.append(location_pdf_url)
    return Candidate(
        provider="unpaywall",
        title=first_nonempty(payload.get("title", "")),
        year=first_year(payload.get("year")),
        doi=doi,
        pdf_url=pdf_urls[0] if pdf_urls else "",
        alternate_pdf_urls=tuple(pdf_urls[1:]),
        oa_url=first_nonempty(best.get("url", ""), payload.get("doi_url", "")),
        venue=first_nonempty(payload.get("journal_name", "")),
        publisher=first_nonempty(payload.get("publisher", "")),
        work_type=first_nonempty(payload.get("genre", "")),
    )


def search_crossref(query: str, *, email: str, max_items: int, page: int = 1, options: SearchOptions | None = None) -> List[Candidate]:
    params = {
        "query.bibliographic": query,
        "rows": str(max_items),
        "offset": str(max(0, int(page) - 1) * max_items),
        "sort": "relevance",
        "order": "desc",
    }
    if email:
        params["mailto"] = email
    filter_text = _crossref_filter(options)
    if filter_text:
        params["filter"] = filter_text
    payload = get_json("https://api.crossref.org/works?" + urllib.parse.urlencode(params), email=email)
    out: List[Candidate] = []
    for item in payload.get("message", {}).get("items", [])[:max_items]:
        title = first_nonempty(*((item.get("title") or [""])[:1]))
        doi = normalize_doi(item.get("DOI", ""))
        pdf_url = ""
        for link in item.get("link") or []:
            if isinstance(link, dict) and "pdf" in str(link.get("content-type", "")).lower():
                pdf_url = first_nonempty(link.get("URL", ""))
                break
        year = None
        issued = item.get("issued", {}).get("date-parts", [])
        if issued and issued[0]:
            year = first_year(issued[0][0])
        venue = first_nonempty(*((item.get("container-title") or [""])[:1]))
        cand = Candidate(
            provider="crossref",
            title=title,
            year=year,
            doi=doi,
            pdf_url=pdf_url,
            oa_url=first_nonempty(item.get("URL", ""), f"https://doi.org/{doi}" if doi else ""),
            source_query=query,
            venue=venue,
            publisher=first_nonempty(item.get("publisher", "")),
            work_type=first_nonempty(item.get("type", "")),
            cited_by_count=item.get("is-referenced-by-count") if isinstance(item.get("is-referenced-by-count"), int) else None,
        )
        if candidate_matches_options(cand, options):
            out.append(cand)
    return out


def _europepmc_journal(item: dict[str, Any]) -> dict[str, Any]:
    """Return Europe PMC's nested journal object when available.

    Europe PMC usually does not expose the venue in a top-level `journalTitle`
    field for core JSON results. The reliable location is:
        item["journalInfo"]["journal"]
    with keys such as title, issn, essn, medlineAbbreviation, and isoabbreviation.
    """
    journal_info = item.get("journalInfo")
    if not isinstance(journal_info, dict):
        return {}
    journal = journal_info.get("journal")
    return journal if isinstance(journal, dict) else {}


def _europepmc_venue(item: dict[str, Any]) -> str:
    journal = _europepmc_journal(item)
    return first_nonempty(
        journal.get("title", ""),
        journal.get("isoabbreviation", ""),
        journal.get("medlineAbbreviation", ""),
        item.get("journalTitle", ""),
    )


def _europepmc_issn(item: dict[str, Any]) -> str:
    journal = _europepmc_journal(item)
    return first_nonempty(
        journal.get("issn", ""),
        journal.get("essn", ""),
        item.get("journalIssn", ""),
    )


def _europepmc_pub_types(item: dict[str, Any]) -> list[str]:
    pub_types: list[str] = []
    pub_type_list = item.get("pubTypeList")
    if isinstance(pub_type_list, dict):
        raw = pub_type_list.get("pubType", [])
        if isinstance(raw, str):
            raw = [raw]
        if isinstance(raw, list):
            pub_types.extend(str(x) for x in raw if x)
    raw_top = item.get("pubType", "")
    if raw_top:
        pub_types.append(str(raw_top))
    # Preserve order while deduplicating.
    out: list[str] = []
    for value in pub_types:
        value = value.strip()
        if value and value not in out:
            out.append(value)
    return out


def _europepmc_work_type(item: dict[str, Any]) -> str:
    return "; ".join(_europepmc_pub_types(item))


def _europepmc_cited_by_count(item: dict[str, Any]) -> Optional[int]:
    value = item.get("citedByCount")
    if isinstance(value, int):
        return value
    try:
        return int(str(value))
    except Exception:
        return None


def search_europepmc(query: str, *, email: str, max_items: int, page: int = 1, options: SearchOptions | None = None) -> List[Candidate]:
    params = {
        "query": _europepmc_query(query, options),
        "format": "json",
        "pageSize": str(max_items),
        "page": str(max(1, int(page))),
        "resultType": "core",
    }
    payload = get_json("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(params), email=email)
    out: List[Candidate] = []
    for item in payload.get("resultList", {}).get("result", [])[:max_items]:
        pdf_url = ""
        oa_url = ""
        ft_list = item.get("fullTextUrlList", {}).get("fullTextUrl", [])
        if isinstance(ft_list, dict):
            ft_list = [ft_list]
        for ft in ft_list:
            if not isinstance(ft, dict):
                continue
            url_candidate = first_nonempty(ft.get("url", ""))
            style = str(ft.get("documentStyle", "")).lower()
            availability = str(ft.get("availability", "")).lower()
            if "pdf" in style:
                pdf_url = first_nonempty(pdf_url, url_candidate)
            if "open" in availability or url_candidate:
                oa_url = first_nonempty(oa_url, url_candidate)
        pmcid = first_nonempty(item.get("pmcid", ""))
        if pmcid and not pdf_url:
            pdf_url = f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/pdf/"

        venue = _europepmc_venue(item)
        issn = _europepmc_issn(item)
        work_type = _europepmc_work_type(item)
        publisher = ""  # Europe PMC core results normally expose journal metadata, not publisher.
        if issn and venue:
            # Keep ISSN visible for reports/LLM selection without adding another public field.
            publisher = f"ISSN {issn}"

        cand = Candidate(
            provider="europepmc",
            title=first_nonempty(item.get("title", "")),
            year=first_year(item.get("pubYear", ""), item.get("firstPublicationDate", "")),
            doi=normalize_doi(item.get("doi", "")),
            pdf_url=pdf_url,
            oa_url=oa_url,
            source_query=query,
            venue=venue,
            publisher=publisher,
            work_type=work_type,
            cited_by_count=_europepmc_cited_by_count(item),
        )
        if options and options.issn:
            wanted = normalize_issn(options.issn).lower()
            got_values = {normalize_issn(x).lower() for x in [issn, _europepmc_journal(item).get("essn", "")] if x}
            if wanted and wanted not in got_values:
                continue
        if candidate_matches_options(cand, options):
            out.append(cand)
    return out


def search_arxiv(query: str, *, email: str, max_items: int, page: int = 1, options: SearchOptions | None = None) -> List[Candidate]:
    if options and options.peer_reviewed_only:
        return []
    search_query = _arxiv_query(query, options)
    params = {
        "search_query": search_query,
        "start": str(max(0, int(page) - 1) * max_items),
        "max_results": str(max_items),
        "sortBy": "relevance",
        "sortOrder": "descending",
    }
    xml_text = get_text("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(params), email=email)
    root = ET.fromstring(xml_text)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    out: List[Candidate] = []
    for entry in root.findall("atom:entry", ns)[:max_items]:
        title = " ".join(entry.findtext("atom:title", default="", namespaces=ns).split())
        entry_id = entry.findtext("atom:id", default="", namespaces=ns).strip()
        arxiv_id = entry_id.rstrip("/").split("/")[-1]
        pdf_url = ""
        for link in entry.findall("atom:link", ns):
            if link.attrib.get("title") == "pdf" or link.attrib.get("type") == "application/pdf":
                pdf_url = first_nonempty(link.attrib.get("href", ""))
        published = entry.findtext("atom:published", default="", namespaces=ns)
        cand = Candidate(
            provider="arxiv",
            title=title,
            year=first_year(published),
            arxiv_id=arxiv_id,
            pdf_url=pdf_url,
            oa_url=pdf_url or entry_id,
            source_query=query,
            venue="arXiv",
            publisher="arXiv",
            work_type="preprint",
        )
        if candidate_matches_options(cand, options):
            out.append(cand)
    return out


def _extract_chemrxiv_items(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, dict):
        for key in ("itemHits", "items", "results", "data"):
            value = payload.get(key)
            if isinstance(value, list):
                return [x for x in value if isinstance(x, dict)]
            if isinstance(value, dict):
                nested = _extract_chemrxiv_items(value)
                if nested:
                    return nested
    if isinstance(payload, list):
        return [x for x in payload if isinstance(x, dict)]
    return []


def _chemrxiv_field(item: dict[str, Any], *names: str) -> str:
    for name in names:
        value = item.get(name)
        if isinstance(value, str) and value.strip():
            return html.unescape(value.strip())
        if isinstance(value, dict):
            for nested_name in ("title", "name", "value"):
                nested = value.get(nested_name)
                if isinstance(nested, str) and nested.strip():
                    return html.unescape(nested.strip())
    return ""


def search_chemrxiv(query: str, *, email: str, max_items: int, page: int = 1, options: SearchOptions | None = None) -> List[Candidate]:
    if options and options.peer_reviewed_only:
        return []
    params = {
        "term": query,
        "limit": str(max_items),
        "skip": str(max(0, int(page) - 1) * max_items),
    }
    url = "https://chemrxiv.org/engage/chemrxiv/public-api/v1/items?" + urllib.parse.urlencode(params)
    payload = get_json(url, email=email)
    out: List[Candidate] = []
    for item in _extract_chemrxiv_items(payload)[:max_items]:
        title = _chemrxiv_field(item, "title", "name")
        year = first_year(item.get("publishedDate"), item.get("postedDate"), item.get("versionDate"), item.get("createdDate"), item.get("date"))
        doi = normalize_doi(_chemrxiv_field(item, "doi", "DOI"))
        cid = first_nonempty(str(item.get("id", "") or ""), str(item.get("itemId", "") or ""), str(item.get("uuid", "") or ""))
        pdf_url = _first_pdf_like_url(item)
        landing = _first_landing_url(item)
        categories = item.get("categories") or item.get("category") or item.get("subject") or ""
        if isinstance(categories, list):
            venue = "; ".join(_chemrxiv_field(x, "name", "title") if isinstance(x, dict) else str(x) for x in categories if x)
        else:
            venue = str(categories or "ChemRxiv")
        cand = Candidate(
            provider="chemrxiv",
            title=title,
            year=year,
            doi=doi,
            chemrxiv_id=cid,
            pdf_url=pdf_url,
            oa_url=landing,
            source_query=query,
            venue=venue or "ChemRxiv",
            publisher="ChemRxiv",
            work_type="preprint",
        )
        if candidate_matches_options(cand, options):
            out.append(cand)
    return out


def search_one_query(
    query: str,
    *,
    email: str,
    max_items: int,
    providers: Sequence[str],
    page: int = 1,
    options: SearchOptions | None = None,
    enrich_unpaywall: bool = True,
) -> List[Candidate]:
    funcs = {
        "openalex": search_openalex,
        "chemrxiv": search_chemrxiv,
        "arxiv": search_arxiv,
        "europepmc": search_europepmc,
        "crossref": search_crossref,
    }
    all_candidates: List[Candidate] = []
    for provider in providers:
        func = funcs.get(provider)
        if not func:
            continue
        try:
            found = func(query, email=email, max_items=max_items, page=page, options=options)
            all_candidates.extend(found)
            log_print(f"[search r{page:<2}] {provider:<9} {len(found):>3} candidates | {query}")
        except Exception as exc:
            log_print(f"[search r{page:<2}] {provider:<9} FAILED | {query} | {exc}")
    candidates = merge_candidates(all_candidates)
    if enrich_unpaywall:
        checked = 0
        seen_doi: set[str] = set()
        # Unpaywall can be expensive. Library wrapper code should normally call
        # search_one_query(..., enrich_unpaywall=False), pre-filter candidates,
        # then run a limited concurrent enrichment pass with visible progress.
        for cand in candidates:
            if checked >= max_items * max(1, len(providers)):
                break
            doi = cand.doi.lower()
            if not doi or doi in seen_doi:
                continue
            if cand.pdf_url and not is_probably_non_pdf_landing_url(cand.pdf_url):
                continue
            seen_doi.add(doi)
            checked += 1
            try:
                upw = lookup_unpaywall(doi, email=email)
            except Exception:
                continue
            if upw:
                merge_candidate(cand, upw)
    if options:
        candidates = [cand for cand in candidates if candidate_matches_options(cand, options)]
    return candidates

def search_all_queries(
    queries: Sequence[str],
    *,
    email: str,
    max_items_per_query: int,
    search_workers: int,
    providers: Sequence[str],
    log_file: Path,
) -> List[Candidate]:
    queries = unique_nonempty(queries)
    by_key: Dict[str, Candidate] = {}
    order: List[str] = []
    lock = threading.Lock()
    log_file.parent.mkdir(parents=True, exist_ok=True)

    def run(q: str) -> Tuple[str, List[Candidate], str]:
        start = time.monotonic()
        try:
            found = search_one_query(q, email=email, max_items=max_items_per_query, providers=providers)
            return q, found, f"found={len(found)} elapsed={time.monotonic() - start:.1f}s"
        except Exception as exc:
            return q, [], f"search_failed={exc}"

    with ThreadPoolExecutor(max_workers=max(1, int(search_workers))) as executor:
        futures = {executor.submit(run, q): q for q in queries}
        for fut in as_completed(futures):
            q, found, message = fut.result()
            with lock:
                with log_file.open("a", encoding="utf-8") as f:
                    f.write(f"\n## query\n{q}\n{message}\n")
                for cand in found:
                    key = candidate_key(cand)
                    if key in by_key:
                        merge_candidate(by_key[key], cand)
                        with log_file.open("a", encoding="utf-8") as f:
                            f.write(json.dumps({"candidate": candidate_identity(cand), "status": "duplicate_merged", "query": q}, ensure_ascii=False) + "\n")
                    else:
                        by_key[key] = cand
                        order.append(key)
                        with log_file.open("a", encoding="utf-8") as f:
                            f.write(json.dumps({"candidate": candidate_identity(cand), "status": "candidate_added", "query": q}, ensure_ascii=False) + "\n")
    return [by_key[k] for k in order]


def target_pdf_path(cand: Candidate, out_dir: Path) -> Path:
    return out_dir / f"{candidate_identity(cand)}.pdf"


def target_lock_path(target: Path) -> Path:
    return target.parent / ".paper_downloader" / "locks" / "papers" / f"{target.name}.lock"


def download_pdf_streaming(
    url: str,
    target: Path,
    *,
    email: str,
    timeout: int,
    retries: int,
    max_mb: int,
    redownload: bool,
) -> str:
    if target.exists() and pdf_is_valid(target) and not redownload:
        return str(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    lock = FileLock(target_lock_path(target))
    if not lock.acquire(timeout=45):
        if target.exists() and pdf_is_valid(target) and not redownload:
            return str(target)
        raise RuntimeError(f"Could not acquire file lock for {target.name}")
    try:
        if target.exists() and pdf_is_valid(target) and not redownload:
            return str(target)
        url = requote_url(url)
        headers = {
            "User-Agent": DEFAULT_UA.format(version=SCRIPT_VERSION, email=email),
            "Accept": "application/pdf,*/*",
            "Connection": "close",
        }
        max_bytes = max(1, int(max_mb)) * 1024 * 1024
        last_error: Optional[BaseException] = None
        for attempt in range(retries + 1):
            tmp = target.with_name(f".{target.name}.part.{os.getpid()}.{threading.get_ident()}.{attempt}")
            try:
                req = urllib.request.Request(url, headers=headers)
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    status = getattr(resp, "status", 200)
                    if status >= 400:
                        raise RuntimeError(f"HTTP {status}: {url}")
                    content_length = resp.headers.get("Content-Length")
                    if content_length and content_length.isdigit() and int(content_length) > max_bytes:
                        raise RuntimeError(f"file too large: {int(content_length) / 1024 / 1024:.1f} MB > {max_mb} MB")
                    first = resp.read(2048)
                    if not is_real_pdf_prefix(first):
                        ctype = resp.headers.get("Content-Type", "")
                        sample = first[:80].decode("utf-8", errors="replace").replace("\n", " ")
                        raise RuntimeError(f"not a PDF by magic bytes; content-type={ctype!r}; sample={sample!r}")
                    total = len(first)
                    with tmp.open("wb") as f:
                        f.write(first)
                        while True:
                            chunk = resp.read(256 * 1024)
                            if not chunk:
                                break
                            total += len(chunk)
                            if total > max_bytes:
                                raise RuntimeError(f"file too large: > {max_mb} MB")
                            f.write(chunk)
                os.replace(tmp, target)
                return str(target)
            except urllib.error.HTTPError as exc:
                try:
                    tmp.unlink()
                except FileNotFoundError:
                    pass
                raise RuntimeError(f"HTTP {exc.code}: {url}") from exc
            except Exception as exc:
                last_error = exc
                try:
                    tmp.unlink()
                except FileNotFoundError:
                    pass
                if attempt < retries:
                    time.sleep(0.9 * (attempt + 1))
                    continue
        raise RuntimeError(f"{url}: {last_error}")
    finally:
        lock.release()


def download_one_candidate(
    cand: Candidate,
    *,
    out_dir: Path,
    email: str,
    timeout: int,
    retries: int,
    max_mb: int,
    redownload: bool,
    failure_cache: FailureCache,
    manifest: Manifest,
    hash_lock: threading.Lock,
) -> DownloadResult:
    identity = candidate_identity(cand)
    target = target_pdf_path(cand, out_dir)
    base = dict(
        identity=identity,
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
        cited_by_count=getattr(cand, "cited_by_count", None),
    )

    existing_manifest_path = manifest.valid_existing_path(identity)
    if existing_manifest_path and not redownload:
        sha = sha256_file(Path(existing_manifest_path))
        return DownloadResult(status="skipped_existing", path=existing_manifest_path, sha256=sha, **base)

    if target.exists() and pdf_is_valid(target) and not redownload:
        sha = sha256_file(target)
        with hash_lock:
            owner = manifest.known_hash_owner(sha)
            if owner and owner != identity:
                return DownloadResult(status="duplicate_pdf", path=str(target), sha256=sha, duplicate_of=owner, message="existing local PDF content duplicates another identity", **base)
        return DownloadResult(status="skipped_existing", path=str(target), sha256=sha, **base)

    urls = candidate_urls(cand)
    if not urls:
        if failure_cache.should_skip_identity_no_url(identity):
            return DownloadResult(status="skipped_known_failed", message="known stable no-PDF candidate", **base)
        return DownloadResult(status="failed", message="no PDF/OA URL", **base)

    live_urls = [u for u in urls if not failure_cache.should_skip_url(u)]
    if not live_urls:
        return DownloadResult(status="skipped_known_failed", message="all candidate URLs are known stable failures", **base)

    failed_links: List[Tuple[str, str]] = []
    last_error = ""
    for url in live_urls:
        if is_probably_non_pdf_landing_url(url):
            msg = "skipped DOI/landing URL because it is not a direct PDF"
            failed_links.append((url, msg))
            last_error = msg
            continue
        try:
            path = download_pdf_streaming(
                url,
                target,
                email=email,
                timeout=timeout,
                retries=retries,
                max_mb=max_mb,
                redownload=redownload,
            )
            if not pdf_is_valid(Path(path)):
                raise RuntimeError("downloaded file failed PDF validation")
            sha = sha256_file(Path(path))
            with hash_lock:
                owner = manifest.known_hash_owner(sha)
                if owner and owner != identity:
                    # Remove duplicate content to keep the directory clean.
                    try:
                        Path(path).unlink()
                    except OSError:
                        pass
                    return DownloadResult(
                        status="duplicate_pdf",
                        path="",
                        pdf_url=url,
                        sha256=sha,
                        duplicate_of=owner,
                        message="downloaded PDF duplicates existing file; duplicate removed",
                        failed_links=tuple(failed_links),
                        **base,
                    )
                # Reserve this hash immediately so concurrent downloads of the same PDF
                # can be removed even before the manifest line is appended by the main thread.
                manifest.hash_to_identity.setdefault(sha, identity)
            return DownloadResult(
                status="downloaded" if not redownload else "redownloaded",
                path=path,
                pdf_url=url,
                sha256=sha,
                failed_links=tuple(failed_links),
                **base,
            )
        except Exception as exc:
            last_error = str(exc)
            failed_links.append((url, last_error))
    return DownloadResult(status="failed", message=last_error, failed_links=tuple(failed_links), **base)


def download_all_candidates(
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
) -> List[DownloadResult]:
    results: List[DownloadResult] = []
    hash_lock = threading.Lock()
    total = len(candidates)
    if total == 0:
        return results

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

    with ThreadPoolExecutor(max_workers=max(1, int(download_workers))) as executor:
        futures = {executor.submit(run, cand): cand for cand in candidates}
        done = 0
        for fut in as_completed(futures):
            cand = futures[fut]
            try:
                result = fut.result()
            except Exception as exc:
                result = DownloadResult(status="failed", identity=candidate_identity(cand), title=cand.title, year=cand.year, doi=cand.doi, arxiv_id=cand.arxiv_id, openalex_id=cand.openalex_id, chemrxiv_id=getattr(cand, "chemrxiv_id", ""), provider=cand.provider, source_query=cand.source_query, message=str(exc))
            done += 1
            results.append(result)
            manifest.append(result)
            failure_cache.merge_results([result])
            with log_file.open("a", encoding="utf-8") as f:
                f.write(json.dumps(asdict(result), ensure_ascii=False, sort_keys=True) + "\n")
            label = result.status
            if result.status in {"downloaded", "redownloaded"}:
                label = f"{result.status}: {Path(result.path).name}"
            elif result.status == "duplicate_pdf":
                label = f"duplicate_pdf of {result.duplicate_of}"
            elif result.status == "failed":
                label = f"failed: {result.message[:120]}"
            log_print(f"[download {done:>4}/{total:<4}] {label} | {trim_title(result.title)}")
    return results


def trim_title(title: str, n: int = 90) -> str:
    title = " ".join(str(title or "").split())
    return title if len(title) <= n else title[: n - 1] + "…"


def unique_nonempty(items: Iterable[str]) -> List[str]:
    out: List[str] = []
    seen: set[str] = set()
    for item in items:
        text = str(item or "").strip()
        if not text or text.startswith("#"):
            continue
        key = text.lower()
        if key not in seen:
            seen.add(key)
            out.append(text)
    return out


def read_queries(path: Optional[Path]) -> List[str]:
    if not path:
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    return unique_nonempty(lines)


def write_summary(out_dir: Path, queries: Sequence[str], candidates: Sequence[Candidate], results: Sequence[DownloadResult], started: float) -> Path:
    counts: Dict[str, int] = {}
    for r in results:
        counts[r.status] = counts.get(r.status, 0) + 1
    elapsed = time.monotonic() - started
    summary = {
        "script_version": SCRIPT_VERSION,
        "timestamp_utc": utc_now_iso(),
        "elapsed_seconds": round(elapsed, 2),
        "query_count": len(queries),
        "unique_candidate_count": len(candidates),
        "result_counts": counts,
        "pdf_count_in_target": len([p for p in out_dir.glob("*.pdf") if pdf_is_valid(p)]),
    }
    path = out_dir / "_summary.json"
    path.write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    return path


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download open-access papers for explicit literature search queries.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("target_dir", type=Path, help="目标目录。PDF、manifest、日志都会写到这里。")
    parser.add_argument("--email", default=DEFAULT_EMAIL, help="API User-Agent / Unpaywall email。建议填真实邮箱，能提高 API 友好度。也可用 PAPER_EMAIL 环境变量。")
    parser.add_argument("--queries", type=Path, required=True, help="检索词文件，每行一个 query。")
    parser.add_argument("--max-per-query", type=int, default=60, help="每个 provider 每个 query 最多返回多少候选。数量越大越慢，也越容易遇到限流。")
    parser.add_argument("--search-workers", type=int, default=4, help="并发搜索 query 数。")
    parser.add_argument("--download-workers", type=int, default=4, help="并发下载 PDF 数。建议 3-6，过大容易 403/限流。")
    parser.add_argument("--providers", default=",".join(DEFAULT_PROVIDERS), help="逗号分隔：openalex,arxiv,europepmc,crossref；chemrxiv 可显式启用但默认关闭")
    parser.add_argument("--timeout", type=int, default=75, help="单次 HTTP 请求超时秒数。")
    parser.add_argument("--retries", type=int, default=2, help="下载重试次数。")
    parser.add_argument("--max-mb", type=int, default=120, help="单个 PDF 最大 MB，防止误下超大文件。")
    parser.add_argument("--redownload", action="store_true", help="即使本地已有合法 PDF，也重新下载。")
    parser.add_argument("--limit-queries", type=int, default=0, help="只跑前 N 个 query，调试用；0 表示不限制。")
    parser.add_argument("--dry-run", action="store_true", help="只搜索和去重，不下载。")
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parse_args(argv)
    started = time.monotonic()
    out_dir: Path = args.target_dir.expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    meta_dir = out_dir / ".paper_downloader"
    meta_dir.mkdir(parents=True, exist_ok=True)
    log_file = meta_dir / "download.log"
    manifest_file = out_dir / "_manifest.jsonl"
    failed_file = out_dir / "_failed_download_links.tsv"
    queries_file = out_dir / "_queries_used.txt"

    queries = read_queries(args.queries)
    if args.limit_queries and args.limit_queries > 0:
        queries = queries[: args.limit_queries]
    providers = [p.strip().lower() for p in args.providers.split(",") if p.strip()]
    providers = [p for p in providers if p in ALL_PROVIDERS]
    if not providers:
        print("No valid providers selected.", file=sys.stderr)
        return 2
    if not queries:
        print("No queries provided.", file=sys.stderr)
        return 2

    queries_file.write_text("\n".join(queries) + "\n", encoding="utf-8")
    with log_file.open("a", encoding="utf-8") as f:
        f.write("\n" + "=" * 80 + "\n")
        f.write(f"started_utc={utc_now_iso()}\n")
        f.write(f"script_version={SCRIPT_VERSION}\n")
        f.write(f"target_dir={out_dir}\n")
        f.write(f"query_count={len(queries)} max_per_query={args.max_per_query} providers={providers}\n")
        f.write(f"search_workers={args.search_workers} download_workers={args.download_workers}\n")

    log_print(f"Target directory: {out_dir}")
    log_print(f"Queries: {len(queries)} | providers: {', '.join(providers)} | max-per-query: {args.max_per_query}")
    if args.email == "paper-downloader@example.com":
        log_print("Tip: use --email your.email@example.com or PAPER_EMAIL=... for better Unpaywall/OpenAlex behavior.")

    log_print("\nStep 1/2: searching and globally deduplicating candidates...")
    candidates = search_all_queries(
        queries,
        email=args.email,
        max_items_per_query=args.max_per_query,
        search_workers=args.search_workers,
        providers=providers,
        log_file=log_file,
    )
    candidates = merge_candidates(candidates)
    log_print(f"Unique candidates after global dedupe: {len(candidates)}")

    # Save candidate snapshot for transparency/debugging.
    candidates_file = out_dir / "_candidates.jsonl"
    with candidates_file.open("w", encoding="utf-8") as f:
        for cand in candidates:
            f.write(json.dumps(asdict(cand), ensure_ascii=False, sort_keys=True) + "\n")

    if args.dry_run:
        write_summary(out_dir, queries, candidates, [], started)
        log_print(f"Dry run complete. Candidate list: {candidates_file}")
        return 0

    log_print("\nStep 2/2: downloading open/direct PDFs, skipping duplicates and known failures...")
    manifest = Manifest(manifest_file)
    failure_cache = FailureCache(failed_file)
    results = download_all_candidates(
        candidates,
        out_dir=out_dir,
        email=args.email,
        download_workers=args.download_workers,
        timeout=args.timeout,
        retries=args.retries,
        max_mb=args.max_mb,
        redownload=args.redownload,
        failure_cache=failure_cache,
        manifest=manifest,
        log_file=log_file,
    )
    summary_file = write_summary(out_dir, queries, candidates, results, started)

    counts: Dict[str, int] = {}
    for r in results:
        counts[r.status] = counts.get(r.status, 0) + 1
    log_print("\nDone.")
    log_print("Result counts: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    log_print(f"PDF directory: {out_dir}")
    log_print(f"Manifest: {manifest_file}")
    log_print(f"Failed cache: {failed_file}")
    log_print(f"Summary: {summary_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
