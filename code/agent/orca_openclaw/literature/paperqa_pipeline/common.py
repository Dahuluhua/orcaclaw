#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Shared helpers for the PaperQA library-based ingest/query pipeline.

The public scripts should expose a small surface:
- choose a library
- provide one or more explicit queries
- ingest or query

Everything else is derived from the library name so the workflow does not
turn into a pile of path/status/config arguments.
"""

from __future__ import annotations

import csv
import json
import re
from dataclasses import dataclass
from pathlib import Path

SUPPORTED_SUFFIXES = {".pdf", ".txt", ".md"}
VALID_DOWNLOAD_STATUSES = {"downloaded", "redownloaded", "skipped_existing"}
DEFAULT_LIBRARIES_ROOT = Path("literature/libraries")

PAPERQA_MANIFEST_FIELDNAMES = [
    "file_location",
    "doi",
    "title",
    "citation",
    "venue",
    "year",
    "publisher",
    "work_type",
]


def make_paperqa_citation(*, title: str = "", venue: str = "", year: str | int | None = "", doi: str = "") -> str:
    """Create a deterministic PaperQA citation from downloader metadata.

    PaperQA Docs.aadd() calls an LLM when citation is None. The downloader
    already knows title/venue/year/DOI, so indexing should pass a citation
    explicitly and avoid metadata/citation LLM calls.
    """
    title = str(title or "").strip().rstrip(".")
    venue = str(venue or "").strip().rstrip(".")
    year_text = str(year or "").strip()
    doi = str(doi or "").strip()

    if not title:
        title = "Unknown title"

    citation = title
    tail_parts: list[str] = []
    if venue:
        tail_parts.append(venue)
    if year_text:
        tail_parts.append(year_text)
    if tail_parts:
        citation += ". " + ", ".join(tail_parts)
    if doi:
        citation += f". DOI: {doi}"
    return citation.strip()


@dataclass(frozen=True)
class LibraryPaths:
    name: str
    root: Path
    inbox_dir: Path
    staging_dir: Path
    pqa_home: Path
    state_dir: Path
    source_manifest_jsonl: Path
    source_paperqa_manifest: Path
    staging_manifest: Path
    state_file: Path
    bad_log: Path
    bad_files_dir: Path
    index_name: str


def safe_library_name(name: str) -> str:
    text = str(name or "").strip()
    if not text:
        raise ValueError("library name must not be empty")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", text):
        raise ValueError(
            "library name may only contain letters, numbers, dot, underscore, and dash; "
            "it must start with a letter or number"
        )
    return text


def resolve_library(name: str, libraries_root: Path | str = DEFAULT_LIBRARIES_ROOT) -> LibraryPaths:
    lib = safe_library_name(name)
    root = Path(libraries_root).expanduser().resolve() / lib
    inbox_dir = root / "inbox"
    staging_dir = root / "staging"
    pqa_home = root / "pqa_home"
    state_dir = root / "state"
    return LibraryPaths(
        name=lib,
        root=root,
        inbox_dir=inbox_dir,
        staging_dir=staging_dir,
        pqa_home=pqa_home,
        state_dir=state_dir,
        source_manifest_jsonl=inbox_dir / "_manifest.jsonl",
        source_paperqa_manifest=inbox_dir / "paperqa_manifest.csv",
        staging_manifest=staging_dir / "paperqa_manifest.csv",
        state_file=state_dir / "batch_state.json",
        bad_log=state_dir / "bad_files.jsonl",
        bad_files_dir=state_dir / "bad_files",
        index_name=lib,
    )


def ensure_library_dirs(paths: LibraryPaths) -> None:
    for p in [paths.inbox_dir, paths.staging_dir, paths.pqa_home, paths.state_dir, paths.bad_files_dir]:
        p.mkdir(parents=True, exist_ok=True)


def downloader_manifest_to_paperqa_manifest(inbox_dir: Path) -> Path:
    """Convert downloader _manifest.jsonl into PaperQA's CSV manifest.

    This intentionally only includes files still physically present in the inbox.
    After a successful ingest, files are moved to staging; the next run rewrites
    this CSV and naturally drops already-moved files.
    """
    inbox_dir = Path(inbox_dir).expanduser().resolve()
    input_jsonl = inbox_dir / "_manifest.jsonl"
    output_csv = inbox_dir / "paperqa_manifest.csv"

    rows: list[dict[str, str]] = []
    seen_files: set[str] = set()
    seen_doi: set[str] = set()

    if not input_jsonl.exists():
        output_csv.parent.mkdir(parents=True, exist_ok=True)
        with output_csv.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=PAPERQA_MANIFEST_FIELDNAMES)
            writer.writeheader()
        return output_csv

    with input_jsonl.open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            item = json.loads(line)
            status = str(item.get("status", ""))
            path_str = str(item.get("path", ""))
            title = str(item.get("title") or "").strip()
            doi = str(item.get("doi") or "").strip().lower()
            venue = str(item.get("venue") or "").strip()
            year = str(item.get("year") or "").strip()
            publisher = str(item.get("publisher") or "").strip()
            work_type = str(item.get("work_type") or "").strip()
            citation = str(item.get("citation") or "").strip() or make_paperqa_citation(
                title=title, venue=venue, year=year, doi=doi
            )
            duplicate_of = str(item.get("duplicate_of") or "").strip()

            if status not in VALID_DOWNLOAD_STATUSES:
                continue
            if duplicate_of or not path_str or not title:
                continue

            path = Path(path_str).expanduser()
            if not path.exists() or not path.is_file():
                continue
            if path.suffix.lower() not in SUPPORTED_SUFFIXES:
                continue

            try:
                file_location = path.resolve().relative_to(inbox_dir).as_posix()
            except ValueError:
                # Downloader manifests can contain older paths that were already moved
                # into staging. Those are not current inbox rows and should not be
                # fed back to the index builder as new source files.
                continue

            if file_location in seen_files:
                continue
            if doi and doi in seen_doi:
                continue

            rows.append({
                "file_location": file_location,
                "doi": doi,
                "title": title,
                "citation": citation,
                "venue": venue,
                "year": year,
                "publisher": publisher,
                "work_type": work_type,
            })
            seen_files.add(file_location)
            if doi:
                seen_doi.add(doi)

    output_csv.parent.mkdir(parents=True, exist_ok=True)
    tmp = output_csv.with_suffix(output_csv.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=PAPERQA_MANIFEST_FIELDNAMES, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(output_csv)
    return output_csv


def count_paperqa_manifest_rows(path: Path) -> int:
    if not Path(path).exists():
        return 0
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return sum(1 for _ in reader)


def load_index_state(paths: LibraryPaths) -> dict:
    if not paths.state_file.exists():
        return {"indexed_files": [], "inflight_files": [], "bad_files": {}}
    try:
        return json.loads(paths.state_file.read_text(encoding="utf-8"))
    except Exception:
        return {"indexed_files": [], "inflight_files": [], "bad_files": {}}
