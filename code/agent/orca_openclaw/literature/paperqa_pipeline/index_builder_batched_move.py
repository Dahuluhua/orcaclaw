#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Safe batched PaperQA index builder with real-file staging and move-mode inbox workflow.

Main behavior:
- source-paper-dir is treated as an INBOX for newly added papers.
- staging-dir is treated as the cumulative PaperQA corpus.
- No symlink/hardlink/shortcut mode is supported.
- Default stage mode is move: files are atomically moved from source into staging.
- Before moving a batch, the batch is written to state["inflight_files"] so a crash can be resumed.
- Source files are deleted only by a successful same-filesystem move, or by explicit pruning.
- Bad PDFs are skipped and optionally quarantined outside source/staging.
- PaperQA only sees staging_dir and its cumulative staging manifest.
- If PaperQA fails and a bad file can be extracted from the traceback, it is marked bad,
  moved to quarantine when possible, the previous checkpoint is restored, and the loop continues.
- pqa_home should preferably be on Linux-native filesystem, e.g. /path/on/linux/pqa_home.

Typical move-mode run:
python build_paperqa_index_batched_MOVE.py \
    --source-paper-dir literature/chem_literatures \
    --source-manifest paperqa_manifest.csv \
    --staging-dir literature/chem_literatures_pqa_staging \
    --pqa-home literature/pqa_home \
    --batch-size 20 \
    --batches 0 \
    --stage-mode move

Backward-compatible spelling also works:
    --link-mode move

One-time cleanup of old source copies after previous copy-mode runs:
python build_paperqa_index_batched_MOVE.py \
    --source-paper-dir literature/chem_literatures \
    --source-manifest paperqa_manifest.csv \
    --staging-dir literature/chem_literatures_pqa_staging \
    --pqa-home literature/pqa_home \
    --prune-source-indexed

Dry-run cleanup first:
python build_paperqa_index_batched_MOVE.py ... --prune-source-indexed --dry-run

Reset from scratch is dangerous in move mode because staging is the cumulative corpus.
Only do this if you still have another full copy/backup:
    rm -rf literature/chem_literatures_pqa_staging
    rm -rf literature/pqa_home/.pqa/indexes/chem-literatures
    rm -f literature/paperqa_batches/chem-literatures_batch_state.json
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import errno
import inspect
import json
import os
import re
import shutil
import sys
import time
import traceback
from pathlib import Path
from typing import Any

from paperqa import Settings
from paperqa.settings import AgentSettings, AnswerSettings, IndexSettings, ParsingSettings

from orca_openclaw.literature.paperqa_parse_export import parse_pdf_with_page_export
from orca_openclaw.literature.paperqa_embedding import build_local_embedding_model

SUPPORTED_SUFFIXES = {".pdf", ".txt", ".md"}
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


def make_manifest_citation(row: dict[str, str]) -> str:
    title = str(row.get("title") or "").strip().rstrip(".") or "Unknown title"
    venue = str(row.get("venue") or "").strip().rstrip(".")
    year = str(row.get("year") or "").strip()
    doi = str(row.get("doi") or "").strip()
    citation = title
    tail: list[str] = []
    if venue:
        tail.append(venue)
    if year:
        tail.append(year)
    if tail:
        citation += ". " + ", ".join(tail)
    if doi:
        citation += f". DOI: {doi}"
    return citation
STATE_VERSION = 4


# -----------------------------
# Path helpers
# -----------------------------

def abs_lexical(p: Path) -> Path:
    """Absolute path without following symlinks."""
    return Path(os.path.abspath(os.fspath(p)))


def is_relative_to_lexical(path: Path, base: Path) -> bool:
    try:
        abs_lexical(path).relative_to(abs_lexical(base))
        return True
    except ValueError:
        return False


def resolve_source_manifest(source_dir: Path, manifest_arg: str) -> Path:
    p = Path(manifest_arg)
    if not p.is_absolute():
        p = source_dir / p
    return abs_lexical(p)


def staging_manifest_path(staging_dir: Path, name: str) -> Path:
    p = Path(name)
    if not p.is_absolute():
        p = staging_dir / p
    return abs_lexical(p)


def index_dir(pqa_home: Path, index_name: str) -> Path:
    return pqa_home / ".pqa" / "indexes" / index_name


def checkpoint_dir(pqa_home: Path, index_name: str) -> Path:
    return pqa_home / ".pqa" / "indexes" / f"{index_name}.checkpoint"


def add_suffix_before_ext(path: Path, suffix: str) -> Path:
    return path.with_name(f"{path.stem}{suffix}{path.suffix}")


def unique_path(path: Path) -> Path:
    if not path.exists() and not path.is_symlink():
        return path
    stamp = time.strftime("%Y%m%d-%H%M%S")
    candidate = add_suffix_before_ext(path, f".{stamp}")
    i = 1
    while candidate.exists() or candidate.is_symlink():
        candidate = add_suffix_before_ext(path, f".{stamp}.{i}")
        i += 1
    return candidate


# -----------------------------
# CLI
# -----------------------------

def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description=(
            "Safely build PaperQA index by cumulative batches. "
            "Move mode treats source as an inbox and staging as the cumulative corpus."
        )
    )
    p.add_argument("--source-paper-dir", default="literature/chem_literatures")
    p.add_argument(
        "--source-manifest",
        default="paperqa_manifest.csv",
        help="If relative, resolved under --source-paper-dir. Columns include file_location,doi,title,citation,venue,year",
    )
    p.add_argument("--staging-dir", default="literature/chem_literatures_pqa_staging")
    p.add_argument("--staging-manifest-name", default="paperqa_manifest.csv")

    # Keep --link-mode as a backwards-compatible alias, but it no longer means symlink.
    p.add_argument(
        "--stage-mode",
        "--link-mode",
        dest="stage_mode",
        choices=["copy", "move"],
        default="move",
        help=(
            "copy = copy real files into staging; "
            "move = atomically move real files into staging. "
            "No symlink/hardlink/shortcut mode is supported."
        ),
    )

    p.add_argument("--pqa-home", default="literature/pqa_home")
    p.add_argument("--index-name", default="chem-literatures")
    p.add_argument("--state-file", default="literature/paperqa_batches/chem-literatures_batch_state.json")
    p.add_argument("--bad-log", default="literature/paperqa_batches/chem-literatures_bad_files.jsonl")
    p.add_argument("--bad-files-dir", default="literature/paperqa_batches/chem-literatures_bad_files")

    p.add_argument("--batch-size", type=int, default=20)
    p.add_argument(
        "--batches",
        type=int,
        default=0,
        help="How many successful batches to build in this invocation. 0 = all remaining.",
    )
    p.add_argument(
        "--prepare-only",
        action="store_true",
        help=(
            "Update staging and staging manifest only; do not call PaperQA. "
            "In move mode, files are moved into staging and recorded as inflight for later resume."
        ),
    )
    p.add_argument("--validate-only", action="store_true")
    p.add_argument(
        "--mark-bad",
        nargs="*",
        default=[],
        help="Manually mark files as bad by file_location or basename, then exclude/quarantine them.",
    )

    p.add_argument("--checkpoint", action=argparse.BooleanOptionalAction, default=False)
    p.add_argument("--restore-checkpoint-on-failure", action=argparse.BooleanOptionalAction, default=True)
    p.add_argument("--restore-checkpoint-now", action="store_true")

    # Bad-PDF handling
    p.add_argument(
        "--preflight-pdf",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Before PaperQA, parse PDFs with pypdf and automatically skip failures. Default true.",
    )
    p.add_argument(
        "--preflight-max-pages",
        type=int,
        default=1,
        help="Number of pages to sample before PaperQA's authoritative full parse. Use 0 only for an explicit full preflight.",
    )
    p.add_argument(
        "--auto-mark-bad-on-build-failure",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="If PaperQA still fails and a file is found in traceback, mark it bad and continue. Default true.",
    )
    p.add_argument(
        "--quarantine-bad",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Move bad files out of source/staging into --bad-files-dir when possible. Default true.",
    )
    p.add_argument(
        "--max-build-failures",
        type=int,
        default=200,
        help="Maximum PaperQA build failures to tolerate in one invocation before stopping.",
    )

    # Maintenance / cleanup
    p.add_argument(
        "--prune-source-indexed",
        action="store_true",
        help=(
            "Delete source copies for files already indexed and present as real files in staging. "
            "Use this once to clean up old copy-mode duplicates."
        ),
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="Currently applies to --prune-source-indexed only.",
    )
    p.add_argument(
        "--strict-staging-cleanup",
        action="store_true",
        help=(
            "Remove staging paper files not in the target cumulative manifest. "
            "Default false because move mode makes staging the authoritative corpus."
        ),
    )
    p.add_argument(
        "--clean-staging",
        action="store_true",
        help="Delete/recreate staging directory before preparing/building. Dangerous in move mode.",
    )
    p.add_argument(
        "--force-clean-staging",
        action="store_true",
        help="Required with --clean-staging when --stage-mode move.",
    )

    # PaperQA settings
    p.add_argument("--embedding", default="st-multi-qa-MiniLM-L6-cos-v1")
    p.add_argument("--model-name", default="openclaw-chat")
    p.add_argument("--litellm-model", default='openai/deepseek-v4.1-flash')
    p.add_argument("--api-base", default='https://api.openai-proxy.org/v1')
    p.add_argument("--api-key-env", default="THIRD_PARTY_API2")
    p.add_argument("--allow-llm-metadata", action="store_true")
    p.add_argument("--rebuild-index", action="store_true", default=True)
    p.add_argument("--no-rebuild-index", dest="rebuild_index", action="store_false")
    p.add_argument(
        "--index-batch-size",
        type=int,
        default=10,
        help=(
            "PaperQA IndexSettings.batch_size when supported. "
            "This is separate from --batch-size, which controls the external file batch size."
        ),
    )
    p.add_argument(
        "--index-concurrency",
        type=int,
        default=1,
        help=(
            "PaperQA IndexSettings.concurrency when supported. "
            "Controls concurrent filesystem reads during index construction/sync."
        ),
    )
    p.add_argument(
        "--embedding-local-files-only",
        action=argparse.BooleanOptionalAction,
        default=True,
        help=(
            "Pass embedding_config={local_files_only: True} to PaperQA Settings when supported. "
            "This avoids surprise model downloads during index construction."
        ),
    )

    return p.parse_args()


# -----------------------------
# Safety checks
# -----------------------------

def safety_check_dirs(
    source_dir: Path,
    staging_dir: Path,
    pqa_home: Path,
    state_file: Path,
    bad_log: Path,
    bad_files_dir: Path,
) -> None:
    source_abs = abs_lexical(source_dir)
    staging_abs = abs_lexical(staging_dir)
    pqa_abs = abs_lexical(pqa_home)
    state_abs = abs_lexical(state_file)
    bad_log_abs = abs_lexical(bad_log)
    bad_files_abs = abs_lexical(bad_files_dir)

    if source_abs == staging_abs:
        raise RuntimeError(
            f"DANGER: source-paper-dir and staging-dir are the same:\n  {source_abs}\n"
            "Refusing to run because staging changes would affect source PDFs."
        )

    if is_relative_to_lexical(staging_abs, source_abs):
        raise RuntimeError(
            f"DANGER: staging-dir is inside source-paper-dir:\n  source={source_abs}\n  staging={staging_abs}\n"
            "Use a sibling directory instead, e.g. literature/chem_literatures_pqa_staging."
        )

    if is_relative_to_lexical(source_abs, staging_abs):
        raise RuntimeError(
            f"DANGER: source-paper-dir is inside staging-dir:\n  source={source_abs}\n  staging={staging_abs}\n"
            "Use sibling directories."
        )

    if is_relative_to_lexical(pqa_abs, source_abs):
        raise RuntimeError(
            f"DANGER: pqa-home is inside source-paper-dir:\n  source={source_abs}\n  pqa_home={pqa_abs}\n"
            "Use a separate directory, preferably Linux-native, e.g. /path/on/linux/pqa_home."
        )

    for label, path_abs in [("state_file", state_abs), ("bad_log", bad_log_abs), ("bad_files_dir", bad_files_abs)]:
        if is_relative_to_lexical(path_abs, source_abs):
            raise RuntimeError(
                f"DANGER: {label} is inside source-paper-dir:\n  source={source_abs}\n  {label}={path_abs}\n"
                "Put batch state/log/quarantine under literature/paperqa_batches or another non-source directory."
            )

    if is_relative_to_lexical(bad_files_abs, staging_abs):
        raise RuntimeError(
            f"DANGER: bad-files-dir is inside staging-dir:\n  staging={staging_abs}\n  bad_files_dir={bad_files_abs}\n"
            "PaperQA should not see quarantined bad files."
        )


# -----------------------------
# Manifest/state
# -----------------------------

def read_csv_manifest(path: Path) -> list[dict[str, str]]:
    """
    Read manifest metadata.
    This validates path syntax and required fields, but does NOT require files to exist in source.
    In move mode, old files are expected to be absent from source and present in staging.
    """
    if not path.exists():
        raise FileNotFoundError(f"Manifest not found: {path}")

    rows: list[dict[str, str]] = []
    required = {"file_location", "doi", "title"}
    seen_files: set[str] = set()

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise RuntimeError(f"Empty manifest: {path}")
        missing = required - set(reader.fieldnames)
        if missing:
            raise RuntimeError(f"Manifest missing columns {sorted(missing)}; found {reader.fieldnames}")

        for line_no, row in enumerate(reader, start=2):
            file_location = (row.get("file_location") or "").strip()
            doi = (row.get("doi") or "").strip().lower()
            title = (row.get("title") or "").strip()

            if not file_location:
                raise RuntimeError(f"Manifest line {line_no}: empty file_location")
            if Path(file_location).is_absolute():
                raise RuntimeError(f"Manifest line {line_no}: file_location must be relative: {file_location}")
            if ".." in Path(file_location).parts:
                raise RuntimeError(f"Manifest line {line_no}: file_location must not contain '..': {file_location}")
            if not title:
                raise RuntimeError(f"Manifest line {line_no}: empty title for {file_location}")
            if Path(file_location).suffix.lower() not in SUPPORTED_SUFFIXES:
                raise RuntimeError(f"Manifest line {line_no}: unsupported file type: {file_location}")
            if file_location in seen_files:
                raise RuntimeError(f"Manifest line {line_no}: duplicate file_location: {file_location}")

            out_row = {k: str(row.get(k) or "").strip() for k in PAPERQA_MANIFEST_FIELDNAMES}
            out_row["file_location"] = file_location
            out_row["doi"] = doi
            out_row["title"] = title
            if not out_row.get("citation"):
                out_row["citation"] = make_manifest_citation(out_row)
            seen_files.add(file_location)
            rows.append(out_row)

    if not rows:
        raise RuntimeError(f"Manifest has no rows: {path}")
    return rows


def read_csv_manifest_if_exists(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    return read_csv_manifest(path)


def merge_manifest_rows(*row_lists: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    """
    Merge manifests by file_location.
    Later lists override metadata from earlier lists, while dict insertion order keeps first appearance.
    """
    merged: dict[str, dict[str, str]] = {}
    for rows in row_lists:
        for row in rows:
            merged[row["file_location"]] = row
    return merged


def load_state(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {
            "version": STATE_VERSION,
            "indexed_files": [],
            "bad_files": {},
            "inflight_files": [],
            "history": [],
        }

    with path.open("r", encoding="utf-8") as f:
        state = json.load(f)

    state.setdefault("version", STATE_VERSION)
    state.setdefault("indexed_files", [])
    state.setdefault("bad_files", {})
    state.setdefault("inflight_files", [])
    state.setdefault("history", [])

    # Normalize types.
    state["indexed_files"] = sorted(set(state.get("indexed_files") or []))
    state["inflight_files"] = sorted(set(state.get("inflight_files") or []))
    if not isinstance(state.get("bad_files"), dict):
        raise RuntimeError(f"Invalid state bad_files; expected dict: {path}")

    return state


def save_state_atomic(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    state["version"] = STATE_VERSION
    state["indexed_files"] = sorted(set(state.get("indexed_files") or []))
    state["inflight_files"] = sorted(set(state.get("inflight_files") or []))
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
        f.write("\n")
    tmp.replace(path)


def append_bad_log(path: Path, file_location: str, reason: str, source: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    item = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "file_location": file_location,
        "reason": reason,
        "source": source,
    }
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")


def mark_bad(state: dict[str, Any], bad_log: Path, file_location: str, reason: str, source: str) -> None:
    bad = dict(state.get("bad_files") or {})
    indexed = set(state.get("indexed_files", []))
    inflight = set(state.get("inflight_files", []))

    if file_location not in bad:
        bad[file_location] = reason
        append_bad_log(bad_log, file_location, reason, source)

    indexed.discard(file_location)
    inflight.discard(file_location)

    state["bad_files"] = bad
    state["indexed_files"] = sorted(indexed)
    state["inflight_files"] = sorted(inflight)


def write_manifest_atomic(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=PAPERQA_MANIFEST_FIELDNAMES, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            out_row = {k: str(row.get(k) or "") for k in PAPERQA_MANIFEST_FIELDNAMES}
            out_row["file_location"] = row["file_location"]
            out_row["doi"] = row.get("doi", "")
            out_row["title"] = row["title"]
            if not out_row.get("citation"):
                out_row["citation"] = make_manifest_citation(out_row)
            writer.writerow(out_row)
    tmp.replace(path)


def select_rows_by_files(rows_by_file: dict[str, dict[str, str]], files: set[str]) -> list[dict[str, str]]:
    return [row for rel, row in rows_by_file.items() if rel in files]


def find_mark_bad_matches(rows_by_file: dict[str, dict[str, str]], patterns: list[str]) -> set[str]:
    if not patterns:
        return set()

    by_file = set(rows_by_file)
    by_base: dict[str, list[str]] = {}
    for rel in rows_by_file:
        by_base.setdefault(Path(rel).name, []).append(rel)

    matched: set[str] = set()
    for raw in patterns:
        p = raw.strip()
        if not p:
            continue
        if p in by_file:
            matched.add(p)
            continue
        base = Path(p).name
        if base in by_base:
            matched.update(by_base[base])
        else:
            print(f"WARNING: --mark-bad did not match any manifest file: {raw}")

    return matched


def ensure_rows_exist_for_files(rows_by_file: dict[str, dict[str, str]], files: set[str], label: str) -> None:
    missing = sorted(files - set(rows_by_file))
    if missing:
        preview = "\n".join(f"  - {x}" for x in missing[:30])
        more = "" if len(missing) <= 30 else f"\n  ... {len(missing) - 30} more"
        raise RuntimeError(
            f"State contains {len(missing)} {label} file(s) that are missing from both source/staging manifests.\n"
            f"{preview}{more}\n"
            "Refusing to rewrite staging manifest because that could drop already staged/indexed files.\n"
            "Fix by restoring the staging manifest, restoring the source manifest rows, or manually editing the state."
        )


# -----------------------------
# Preflight bad-PDF detection
# -----------------------------

def preflight_pdf_with_pypdf(pdf_path: Path, max_pages: int = 0) -> tuple[bool, str]:
    """
    Try to parse/extract text from a PDF before PaperQA sees it.
    Returns (ok, reason). Does not call any LLM.
    """
    try:
        from pypdf import PdfReader
    except Exception as exc:
        return False, f"pypdf import failed: {type(exc).__name__}: {exc}"

    try:
        reader = PdfReader(str(pdf_path))
        n_pages = len(reader.pages)
        limit = n_pages if max_pages <= 0 else min(max_pages, n_pages)
        for i in range(limit):
            _ = reader.pages[i].extract_text()
        return True, f"preflight ok ({limit}/{n_pages} pages)"
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}"


# -----------------------------
# File movement / cleanup
# -----------------------------

def safe_remove_path_under(path: Path, base: Path) -> None:
    path_abs = abs_lexical(path)
    base_abs = abs_lexical(base)

    if not is_relative_to_lexical(path_abs, base_abs):
        raise RuntimeError(f"Refusing to remove path outside base:\n  path={path_abs}\n  base={base_abs}")

    if path_abs.is_symlink() or path_abs.is_file():
        path_abs.unlink(missing_ok=True)
    elif path_abs.is_dir():
        shutil.rmtree(path_abs)


def remove_empty_dirs(root: Path) -> None:
    if not root.exists():
        return
    dirs = [p for p in root.rglob("*") if p.is_dir() and not p.is_symlink()]
    for d in sorted(dirs, key=lambda x: len(x.parts), reverse=True):
        try:
            d.rmdir()
        except OSError:
            pass


def atomic_move_same_filesystem(src: Path, dst: Path) -> None:
    """
    Move a file by os.replace only. This is real move, not symlink/hardlink.
    It intentionally refuses cross-filesystem copy-delete fallback.
    """
    try:
        os.replace(src, dst)
    except OSError as exc:
        if exc.errno == errno.EXDEV:
            raise RuntimeError(
                "Atomic move failed because source and destination are on different filesystems.\n"
                f"  src={src}\n"
                f"  dst={dst}\n"
                "Put chem_literatures, chem_literatures_pqa_staging, and bad-files-dir on the same filesystem, "
                "or use --stage-mode copy followed by --prune-source-indexed."
            ) from exc
        raise


def quarantine_existing_file(
    *,
    rel: str,
    candidates: list[Path],
    quarantine_dir: Path,
    reason: str,
) -> bool:
    """
    Move the first existing candidate into quarantine_dir/rel.
    Uses atomic same-filesystem move. If cross-filesystem, leaves the original in place.
    """
    for src in candidates:
        src = abs_lexical(src)
        if not src.exists() or src.is_symlink() or not src.is_file():
            continue

        dst = unique_path(abs_lexical(quarantine_dir / rel))
        dst.parent.mkdir(parents=True, exist_ok=True)

        try:
            atomic_move_same_filesystem(src, dst)
            print(f"Quarantined bad file: {src} -> {dst} :: {reason}")
            return True
        except Exception as exc:
            print(
                f"WARNING: failed to quarantine bad file; leaving it in place:\n"
                f"  src={src}\n  dst={dst}\n  reason={reason}\n  error={exc!r}",
                file=sys.stderr,
            )
            return False

    return False


def stage_file(src: Path, dst: Path, stage_mode: str, staging_dir: Path) -> None:
    src = abs_lexical(src)
    dst = abs_lexical(dst)
    staging_abs = abs_lexical(staging_dir)

    if not is_relative_to_lexical(dst, staging_abs):
        raise RuntimeError(f"Destination is outside staging:\n  dst={dst}\n  staging={staging_abs}")

    if abs_lexical(src) == abs_lexical(dst):
        raise RuntimeError(
            f"Refusing to stage a file onto itself:\n  src={src}\n  dst={dst}\n"
            "Check source-paper-dir and staging-dir."
        )

    if src.is_symlink():
        raise RuntimeError(
            f"Source file is a symlink/shortcut, refusing to stage it: {src}\n"
            "Your source directory should contain real files."
        )

    if not src.exists():
        raise FileNotFoundError(f"Source file missing while staging: {src}")

    dst.parent.mkdir(parents=True, exist_ok=True)

    if dst.is_symlink():
        # User explicitly does not want shortcuts in staging.
        safe_remove_path_under(dst, staging_dir)

    if dst.exists():
        if not dst.is_file():
            raise RuntimeError(f"Destination exists but is not a regular file: {dst}")

        try:
            same_size = dst.stat().st_size == src.stat().st_size
        except OSError:
            same_size = False

        if same_size:
            # Already staged as a real file. Leave source untouched here; --prune-source-indexed can delete it safely.
            print(f"Already staged as real file, skipping placement: {dst}")
            return

        raise RuntimeError(
            f"Destination conflict: staging already has a different file.\n"
            f"  src={src}\n"
            f"  dst={dst}\n"
            "Refusing to overwrite the cumulative staging corpus."
        )

    if stage_mode == "copy":
        shutil.copy2(src, dst)
    elif stage_mode == "move":
        atomic_move_same_filesystem(src, dst)
    else:
        raise ValueError(stage_mode)


def sync_staging_dir(
    *,
    source_dir: Path,
    staging_dir: Path,
    target_rows: list[dict[str, str]],
    protected_files: set[str],
    stage_mode: str,
    strict_cleanup: bool,
) -> None:
    """
    Ensure all target rows are present in staging as real files.

    In move mode, staging is the cumulative corpus, so default behavior does NOT delete untracked
    files from staging. If strict_cleanup is enabled, files not in protected_files are removed.
    """
    staging_dir.mkdir(parents=True, exist_ok=True)

    if strict_cleanup:
        for suffix in SUPPORTED_SUFFIXES:
            for existing in staging_dir.rglob(f"*{suffix}"):
                if existing.is_dir() and not existing.is_symlink():
                    continue
                rel = existing.relative_to(staging_dir).as_posix()
                if rel not in protected_files:
                    print(f"Strict cleanup removing unprotected staging file: {rel}")
                    safe_remove_path_under(existing, staging_dir)

    for row in target_rows:
        rel = row["file_location"]
        src = abs_lexical(source_dir / rel)
        dst = abs_lexical(staging_dir / rel)

        if dst.exists() and not dst.is_symlink():
            if not dst.is_file():
                raise RuntimeError(f"Staging path exists but is not a regular file: {dst}")
            continue

        if dst.is_symlink():
            # Replace old shortcut with a real file if source exists.
            safe_remove_path_under(dst, staging_dir)

        if not src.exists():
            raise FileNotFoundError(
                f"Neither staging nor source contains required file:\n"
                f"  rel={rel}\n"
                f"  staging={dst}\n"
                f"  source={src}\n"
                "This usually means a file was moved/deleted without being recorded in state."
            )

        stage_file(src, dst, stage_mode, staging_dir)

    remove_empty_dirs(staging_dir)


def prune_source_indexed_files(
    *,
    source_dir: Path,
    staging_dir: Path,
    indexed_files: set[str],
    dry_run: bool,
    quiet: bool = False,
) -> tuple[int, int]:
    """
    Delete source copies of files that are already indexed and present as real files in staging.
    This is for cleaning up old copy-mode duplicates.
    """
    deleted = 0
    skipped = 0

    for rel in sorted(indexed_files):
        src = abs_lexical(source_dir / rel)
        dst = abs_lexical(staging_dir / rel)

        if not src.exists():
            continue

        if src.is_symlink():
            if not quiet:
                print(f"SKIP prune, source is symlink/shortcut: {rel}")
            skipped += 1
            continue

        if not dst.exists() or dst.is_symlink() or not dst.is_file():
            if not quiet:
                print(f"SKIP prune, staging file missing or not a real file: {rel}")
            skipped += 1
            continue

        try:
            if src.stat().st_size != dst.stat().st_size:
                if not quiet:
                    print(f"SKIP prune, size mismatch: {rel}")
                skipped += 1
                continue
        except OSError as exc:
            if not quiet:
                print(f"SKIP prune, stat failed: {rel}: {exc}")
            skipped += 1
            continue

        if dry_run:
            if not quiet:
                print(f"DRY-RUN prune would delete source copy: {src}")
        else:
            src.unlink()
        deleted += 1

    if not dry_run:
        remove_empty_dirs(source_dir)

    if not quiet:
        action = "would delete" if dry_run else "deleted"
        print(f"Pruned source indexed files: {action}={deleted}, skipped={skipped}")

    return deleted, skipped


# -----------------------------
# Batch row selection
# -----------------------------

def file_available_for_new_batch(source_dir: Path, rel: str) -> bool:
    src = abs_lexical(source_dir / rel)
    return src.exists() and src.is_file() and not src.is_symlink()


def collect_good_batch_rows(
    *,
    args: argparse.Namespace,
    state: dict[str, Any],
    rows_by_file: dict[str, dict[str, str]],
    source_dir: Path,
    staging_dir: Path,
    bad_log: Path,
    bad_files_dir: Path,
) -> list[dict[str, str]]:
    """
    Select up to batch_size rows that are not indexed/bad/inflight and are currently present in source.
    If preflight finds bad PDFs, mark them bad and keep scanning to fill the batch.
    """
    indexed_files = set(state.get("indexed_files", []))
    bad_files = set((state.get("bad_files") or {}).keys())
    inflight_files = set(state.get("inflight_files", []))
    batch: list[dict[str, str]] = []

    for rel, row in rows_by_file.items():
        if len(batch) >= args.batch_size:
            break
        if rel in indexed_files or rel in bad_files or rel in inflight_files:
            continue

        src = abs_lexical(source_dir / rel)

        # In move mode, old source-manifest rows may point to files already moved out of source.
        # Such rows are not currently processable as new inbox files.
        if not file_available_for_new_batch(source_dir, rel):
            continue

        if args.preflight_pdf and src.suffix.lower() == ".pdf":
            ok, reason = preflight_pdf_with_pypdf(src, max_pages=args.preflight_max_pages)
            if not ok:
                print(f"BAD PDF preflight failed, excluding: {rel} :: {reason}")
                mark_bad(state, bad_log, rel, f"preflight failed: {reason}", "preflight")
                if args.quarantine_bad:
                    quarantine_existing_file(
                        rel=rel,
                        candidates=[src, abs_lexical(staging_dir / rel)],
                        quarantine_dir=bad_files_dir,
                        reason=f"preflight failed: {reason}",
                    )
                continue

        batch.append(row)

    return batch


# -----------------------------
# Checkpoints
# -----------------------------

def robust_rmtree(path: Path, retries: int = 3) -> None:
    if not path.exists():
        return
    last_exc: Exception | None = None
    for _ in range(retries):
        try:
            shutil.rmtree(path)
            return
        except Exception as exc:
            last_exc = exc
            time.sleep(0.5)
    raise RuntimeError(f"Failed to remove directory after retries: {path}: {last_exc}") from last_exc


def copytree_replace(src: Path, dst: Path) -> None:
    if not src.exists():
        raise FileNotFoundError(f"Cannot copy missing directory: {src}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(dst.name + f".tmp.{int(time.time())}")
    if tmp.exists():
        robust_rmtree(tmp)
    shutil.copytree(src, tmp, symlinks=True)
    if dst.exists():
        robust_rmtree(dst)
    tmp.replace(dst)


def save_checkpoint(pqa_home: Path, index_name: str) -> None:
    """Skip optional checkpoint copying.

    PaperQA writes the real index before this function would run. On WSL/FUSE
    mounts, copying the live Tantivy/index directory can encounter transient
    .fuse_hidden* files and fail even though indexing already succeeded. The
    pipeline already has manifest/ledger/state for recovery, so checkpointing is
    best skipped by default for a simple and reliable ingest path.
    """
    print("Checkpoint skipped: PaperQA index has already been written.")
    return


def restore_checkpoint(pqa_home: Path, index_name: str) -> bool:
    src = checkpoint_dir(pqa_home, index_name)
    dst = index_dir(pqa_home, index_name)
    if not src.exists():
        print(f"No checkpoint found to restore: {src}")
        return False
    print(f"Restoring checkpoint: {src} -> {dst}")
    copytree_replace(src, dst)
    return True


# -----------------------------
# PaperQA settings/build
# -----------------------------

def make_llm_config(
    *,
    allow_llm_metadata: bool,
    model_name: str,
    litellm_model: str,
    api_base: str,
    api_key_env: str,
) -> dict[str, Any]:
    if allow_llm_metadata:
        api_key = os.environ.get(api_key_env)
        if not api_key:
            raise RuntimeError(f"--allow-llm-metadata was set, but env var {api_key_env} is missing.")
        effective_api_base = api_base
        effective_api_key = api_key
        timeout = 300
    else:
        effective_api_base = "http://127.0.0.1:9/v1"
        effective_api_key = "BLOCKED_DURING_INDEX_BUILD"
        timeout = 5

    return {
        "model_list": [
            {
                "model_name": model_name,
                "litellm_params": {
                    "model": litellm_model,
                    "api_base": effective_api_base,
                    "api_key": effective_api_key,
                    "temperature": 0.1,
                    "timeout": timeout,
                },
            }
        ]
    }


def make_index_settings_for_build(args: argparse.Namespace, staging_dir: Path, manifest_file: Path) -> IndexSettings:
    """Build IndexSettings while staying compatible across PaperQA versions."""
    kwargs: dict[str, Any] = {
        "name": args.index_name,
        "paper_directory": staging_dir,
        "manifest_file": manifest_file,
    }

    sig = inspect.signature(IndexSettings)
    params = sig.parameters

    if "sync_with_paper_directory" in params:
        # In sync mode (rebuild_index=False), this asks PaperQA to load the existing
        # local index and synchronize the paper directory instead of forcing a full rebuild.
        kwargs["sync_with_paper_directory"] = True

    if "batch_size" in params and args.index_batch_size > 0:
        kwargs["batch_size"] = args.index_batch_size

    if "concurrency" in params and args.index_concurrency > 0:
        kwargs["concurrency"] = args.index_concurrency

    if "index_directory" in params:
        kwargs["index_directory"] = Path(args.pqa_home) / ".pqa" / "indexes"

    return IndexSettings(**kwargs)


def supported_kwargs(cls: Any, kwargs: dict[str, Any]) -> dict[str, Any]:
    try:
        params = inspect.signature(cls).parameters
    except Exception:
        return kwargs
    return {k: v for k, v in kwargs.items() if k in params}


def make_settings(args: argparse.Namespace, staging_dir: Path, manifest_file: Path) -> Settings:
    llm_config = make_llm_config(
        allow_llm_metadata=args.allow_llm_metadata,
        model_name=args.model_name,
        litellm_model=args.litellm_model,
        api_base=args.api_base,
        api_key_env=args.api_key_env,
    )
    # Keep index construction lightweight. The manifest already provides title/DOI metadata,
    # so default indexing should not call an LLM for metadata enrichment or multimodal parsing.
    settings_kwargs: dict[str, Any] = {
        "llm": args.model_name,
        "llm_config": llm_config,
        "summary_llm": args.model_name,
        "summary_llm_config": llm_config,
        "embedding": args.embedding,
        "parsing": ParsingSettings(multimodal=False, use_doc_details=False, parse_pdf=parse_pdf_with_page_export),
        "agent": AgentSettings(
            agent_llm=args.model_name,
            agent_llm_config=llm_config,
            agent_type="ToolSelector",
            rebuild_index=args.rebuild_index,
            index=make_index_settings_for_build(args, staging_dir, manifest_file),
        ),
        "answer": AnswerSettings(evidence_k=5, answer_max_sources=3),
    }
    if args.embedding_local_files_only:
        settings_kwargs["embedding_config"] = {"local_files_only": True}
    return Settings(**supported_kwargs(Settings, settings_kwargs))


async def maybe_await(value: Any) -> Any:
    if inspect.isawaitable(value):
        return await value
    return value


class NoCallLLM:
    """Fail-fast guard for unexpected LLM calls during indexing."""

    async def call_single(self, *args: Any, **kwargs: Any) -> Any:
        raise RuntimeError(
            "Unexpected LLM call during PaperQA indexing. "
            "The manifest should provide citation/title/doi metadata."
        )


def _stable_docname_from_row(row: dict[str, str]) -> str:
    stem = Path(row.get("file_location", "paper")).stem
    text = re.sub(r"[^A-Za-z0-9_.-]+", "_", stem).strip("._-")
    return text[:180] or "paper"


def load_manifest_metadata_by_abs_path(staging_dir: Path, manifest_file: Path) -> dict[Path, dict[str, str]]:
    rows = read_csv_manifest_if_exists(manifest_file)
    out: dict[Path, dict[str, str]] = {}
    for row in rows:
        rel = row.get("file_location", "")
        if not rel:
            continue
        try:
            out[(staging_dir / rel).resolve()] = row
        except Exception:
            continue
    return out


def install_manifest_driven_docs_aadd_patch(
    *,
    staging_dir: Path,
    manifest_file: Path,
    allow_llm_metadata: bool,
    embedding_model: Any,
) -> None:
    """Patch PaperQA Docs.aadd so directory indexing receives manifest metadata.

    PaperQA Docs.aadd() calls an LLM whenever citation is None.  During this
    pipeline's index build we already have downloader metadata in the manifest,
    so inject citation/title/doi/docname by absolute path and pass a no-call LLM
    guard by default.  This keeps index construction deterministic and prevents
    slow/fragile citation LLM retries.
    """
    from paperqa import Docs

    if getattr(Docs, "_manifest_driven_aadd_installed", False):
        # The builder runs in a short-lived subprocess; this mainly avoids double
        # patching in tests.
        return

    metadata_by_path = load_manifest_metadata_by_abs_path(staging_dir, manifest_file)
    original_aadd = Docs.aadd
    guard = NoCallLLM()

    async def manifest_driven_aadd(self: Any, path: str | os.PathLike, *args: Any, **kwargs: Any) -> Any:
        row = metadata_by_path.get(Path(path).expanduser().resolve())
        if row:
            kwargs.setdefault("citation", row.get("citation") or make_manifest_citation(row))
            if row.get("title"):
                kwargs.setdefault("title", row.get("title"))
            if row.get("doi"):
                kwargs.setdefault("doi", row.get("doi"))
            kwargs.setdefault("docname", _stable_docname_from_row(row))
        if not allow_llm_metadata:
            kwargs.setdefault("llm_model", guard)
        kwargs.setdefault("embedding_model", embedding_model)
        return await original_aadd(self, path, *args, **kwargs)

    Docs.aadd = manifest_driven_aadd
    Docs._manifest_driven_aadd_installed = True
    print(
        f"Manifest-driven PaperQA Docs.aadd patch installed for {len(metadata_by_path)} manifest row(s)."
    )


async def build_index_only(settings: Settings) -> Any:
    from paperqa.agents.search import get_directory_index
    return await get_directory_index(settings=settings)


async def print_index_summary(built_index: Any) -> dict[str, str]:
    print("\n--- PaperQA index build returned ---")
    print("type:", type(built_index))
    obj = getattr(built_index, "index_files", None)
    if obj is None:
        raise RuntimeError("PaperQA index result has no index_files mapping")
    if callable(obj):
        obj = obj()
    index_files = await maybe_await(obj)
    if not isinstance(index_files, dict):
        raise RuntimeError("PaperQA index_files result is not a mapping")
    print("indexed files:", len(index_files))
    return index_files


def classify_batch_index_files(
    index_files: dict[str, str],
    batch_files: set[str],
    staging_dir: Path,
) -> tuple[set[str], set[str], set[str]]:
    """Classify batch files from PaperQA's authoritative index mapping."""
    from paperqa.agents.search import FAILED_DOCUMENT_ADD_ID

    indexed: set[str] = set()
    failed: set[str] = set()
    missing: set[str] = set()
    for rel in batch_files:
        keys = (rel, Path(rel).as_posix(), str((staging_dir / rel).resolve()))
        present_key = next((key for key in keys if key in index_files), None)
        if present_key is None:
            missing.add(rel)
        elif index_files[present_key] == FAILED_DOCUMENT_ADD_ID:
            failed.add(rel)
        else:
            indexed.add(rel)
    return indexed, failed, missing


# -----------------------------
# Error extraction
# -----------------------------

def extract_probable_bad_files(trace: str, known_files: set[str]) -> list[str]:
    found: list[str] = []
    by_base: dict[str, list[str]] = {}
    for rel in known_files:
        by_base.setdefault(Path(rel).name, []).append(rel)

    patterns = [
        r"Error parsing\s+([^,\n]+),\s+skipping index for this file",
        r"Error parsing\s+([^\s,]+)",
        r"([A-Za-z0-9_.\-()/]+\.pdf)",
    ]

    for pat in patterns:
        for m in re.finditer(pat, trace):
            candidate = m.group(1).strip().strip("'\"")
            candidate_path = Path(candidate)
            candidate_posix = candidate_path.as_posix()
            base = candidate_path.name

            for rel in known_files:
                if candidate_posix == rel or candidate == rel:
                    if rel not in found:
                        found.append(rel)

            for rel in by_base.get(base, []):
                if rel not in found:
                    found.append(rel)

    return found


def print_rows(label: str, rows: list[dict[str, str]], limit: int = 20) -> None:
    print(f"{label}: {len(rows)} file(s)")
    for row in rows[:limit]:
        print(f"  - {row['file_location']} | {row.get('doi', '')} | {row.get('title', '')[:100]}")
    if len(rows) > limit:
        print(f"  ... {len(rows) - limit} more")


# -----------------------------
# Batch build
# -----------------------------

async def run_one_batch(
    *,
    args: argparse.Namespace,
    state: dict[str, Any],
    state_file: Path,
    source_dir: Path,
    staging_dir: Path,
    pqa_home: Path,
    staging_manifest: Path,
    rows_by_file: dict[str, dict[str, str]],
    bad_log: Path,
    bad_files_dir: Path,
    batch_index: int,
    build_failures_seen: int,
) -> tuple[str, int]:
    """
    Returns status:
      - "success": a PaperQA build succeeded and batch_index should advance.
      - "retry": bad files were marked/quarantined; retry without advancing successful batch count.
      - "done": no processable batch remains, or prepare-only stopped after preparing.
    """
    indexed_files = set(state.get("indexed_files", []))
    bad_files = set((state.get("bad_files") or {}).keys())

    ensure_rows_exist_for_files(rows_by_file, indexed_files, "indexed")

    raw_inflight = set(state.get("inflight_files", []))
    inflight_files = raw_inflight - indexed_files - bad_files
    missing_inflight_rows = inflight_files - set(rows_by_file)
    if missing_inflight_rows:
        ensure_rows_exist_for_files(rows_by_file, missing_inflight_rows, "inflight")

    if inflight_files:
        print(f"\nResuming unfinished moved/prepared batch with {len(inflight_files)} inflight file(s).")
        batch_rows = select_rows_by_files(rows_by_file, inflight_files)
    else:
        batch_rows = collect_good_batch_rows(
            args=args,
            state=state,
            rows_by_file=rows_by_file,
            source_dir=source_dir,
            staging_dir=staging_dir,
            bad_log=bad_log,
            bad_files_dir=bad_files_dir,
        )
        save_state_atomic(state_file, state)

    if not batch_rows:
        print("\nAll currently available source files are already indexed, marked bad, inflight, or unavailable.")
        return "done", build_failures_seen

    batch_files = {row["file_location"] for row in batch_rows}

    # Journal BEFORE moving. If the process crashes during/after move, next run resumes this set.
    if not inflight_files:
        state["inflight_files"] = sorted(batch_files)
        save_state_atomic(state_file, state)
    else:
        batch_files = inflight_files

    indexed_files = set(state.get("indexed_files", []))
    bad_files = set((state.get("bad_files") or {}).keys())

    protected_files = indexed_files | batch_files
    target_rows = select_rows_by_files(rows_by_file, protected_files)

    print("\n" + "=" * 80)
    print(f"Batch {batch_index}: adding/resuming {len(batch_rows)} file(s).")
    print(f"Previously indexed according to state: {len(indexed_files)}")
    print(f"Bad/excluded according to state: {len(bad_files)}")
    print(f"Inflight according to state: {len(state.get('inflight_files', []))}")
    print(f"Staging manifest target total: {len(target_rows)}")
    print_rows("Current batch", batch_rows)

    _t_staging_sync = time.monotonic()
    sync_staging_dir(
        source_dir=source_dir,
        staging_dir=staging_dir,
        target_rows=target_rows,
        protected_files=protected_files,
        stage_mode=args.stage_mode,
        strict_cleanup=args.strict_staging_cleanup,
    )
    staging_sync_elapsed = time.monotonic() - _t_staging_sync

    _t_manifest_write = time.monotonic()
    write_manifest_atomic(staging_manifest, target_rows)
    manifest_write_elapsed = time.monotonic() - _t_manifest_write
    print("\nStaging updated:", staging_dir)
    print("Staging manifest:", staging_manifest)
    print(f"[index_timing] staging_sync: {staging_sync_elapsed:.3f}s")
    print(f"[index_timing] staging_manifest_write: {manifest_write_elapsed:.3f}s")

    if args.prepare_only:
        print("prepare-only is set; no PaperQA build was run.")
        print("The prepared batch is recorded as inflight and will be resumed next run.")
        return "done", build_failures_seen

    settings = make_settings(args, staging_dir, staging_manifest)
    print("\nBuilding PaperQA index only. No paperqa.ask() call will be made.")
    print("PaperQA will see only staging_dir, not the source inbox.")
    if not args.allow_llm_metadata:
        print("LLM calls are blocked by default; unexpected metadata LLM calls should fail closed.")

    try:
        shared_embedding_model = build_local_embedding_model(args.embedding)
        install_manifest_driven_docs_aadd_patch(
            staging_dir=staging_dir,
            manifest_file=staging_manifest,
            allow_llm_metadata=args.allow_llm_metadata,
            embedding_model=shared_embedding_model,
        )
        _t_paperqa_build = time.monotonic()
        built_index = await build_index_only(settings)
        paperqa_build_elapsed = time.monotonic() - _t_paperqa_build
        print(f"[index_timing] paperqa_build_index: {paperqa_build_elapsed:.3f}s")
        built_index_files = await print_index_summary(built_index)
    except Exception as exc:
        build_failures_seen += 1
        tb = traceback.format_exc()
        probable_bad = extract_probable_bad_files(tb, set(rows_by_file))

        print("\nERROR during PaperQA batch build:", repr(exc), file=sys.stderr)

        state.setdefault("history", []).append(
            {
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                "status": "failed",
                "batch_index": batch_index,
                "batch_files": sorted(batch_files),
                "error": repr(exc),
                "probable_bad_files": probable_bad,
            }
        )

        if probable_bad and args.auto_mark_bad_on_build_failure:
            print(f"Auto-marking {len(probable_bad)} probable bad file(s): {probable_bad}", file=sys.stderr)

            for rel in probable_bad:
                mark_bad(state, bad_log, rel, f"PaperQA build failed: {repr(exc)}", "paperqa_build_failure")
                if args.quarantine_bad:
                    quarantine_existing_file(
                        rel=rel,
                        candidates=[abs_lexical(staging_dir / rel), abs_lexical(source_dir / rel)],
                        quarantine_dir=bad_files_dir,
                        reason=f"PaperQA build failed: {repr(exc)}",
                    )

            # If all inflight files were bad, clear inflight; otherwise leave remaining inflight to retry.
            remaining_inflight = set(state.get("inflight_files", [])) - set(probable_bad)
            state["inflight_files"] = sorted(remaining_inflight)
            save_state_atomic(state_file, state)

            if args.restore_checkpoint_on_failure:
                try:
                    restore_checkpoint(pqa_home, args.index_name)
                    print("Restored previous successful checkpoint after failure.", file=sys.stderr)
                except Exception as restore_exc:
                    print(f"WARNING: checkpoint restore failed: {restore_exc!r}", file=sys.stderr)
                    print("You may need to delete the current index directory manually before continuing.", file=sys.stderr)

            if build_failures_seen >= args.max_build_failures:
                raise RuntimeError(f"Reached --max-build-failures={args.max_build_failures}") from exc

            return "retry", build_failures_seen

        save_state_atomic(state_file, state)
        if args.restore_checkpoint_on_failure:
            try:
                restore_checkpoint(pqa_home, args.index_name)
            except Exception as restore_exc:
                print(f"WARNING: checkpoint restore failed: {restore_exc!r}", file=sys.stderr)
        raise

    indexed_batch_files, failed_batch_files, missing_batch_files = classify_batch_index_files(
        built_index_files,
        batch_files,
        staging_dir,
    )
    if missing_batch_files:
        state.setdefault("history", []).append(
            {
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                "status": "failed",
                "batch_index": batch_index,
                "missing_index_files": sorted(missing_batch_files),
            }
        )
        save_state_atomic(state_file, state)
        raise RuntimeError(
            "PaperQA returned without recording expected batch files: "
            + ", ".join(sorted(missing_batch_files))
        )

    for rel in sorted(failed_batch_files):
        reason = "PaperQA parser marked this document as failed"
        mark_bad(state, bad_log, rel, reason, "paperqa_index_files")
        if args.quarantine_bad:
            quarantine_existing_file(
                rel=rel,
                candidates=[abs_lexical(staging_dir / rel), abs_lexical(source_dir / rel)],
                quarantine_dir=bad_files_dir,
                reason=reason,
            )

    # Mark only documents with a real PaperQA file hash as indexed.
    target_files = indexed_files | indexed_batch_files
    state["indexed_files"] = sorted(target_files)
    state["inflight_files"] = []
    state.setdefault("history", []).append(
        {
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "status": "success" if not failed_batch_files else ("partial" if indexed_batch_files else "failed"),
            "batch_index": batch_index,
            "new_files": sorted(indexed_batch_files),
            "failed_files": sorted(failed_batch_files),
            "indexed_total": len(target_files),
        }
    )
    save_state_atomic(state_file, state)

    # If a same-name real file already existed in staging and the source copy remained,
    # remove the source duplicate now that the build succeeded.
    if args.stage_mode == "move":
        _t_prune = time.monotonic()
        prune_source_indexed_files(
            source_dir=source_dir,
            staging_dir=staging_dir,
            indexed_files=indexed_batch_files,
            dry_run=False,
            quiet=True,
        )
        print(f"[index_timing] prune_source_indexed: {time.monotonic() - _t_prune:.3f}s")

    if args.checkpoint:
        _t_checkpoint = time.monotonic()
        save_checkpoint(pqa_home, args.index_name)
        print(f"[index_timing] checkpoint_save: {time.monotonic() - _t_checkpoint:.3f}s")

    print("\nBatch finished.")
    print(f"Indexed in this batch: {len(indexed_batch_files)}")
    print(f"Failed in this batch: {len(failed_batch_files)}")
    print(f"Indexed according to state: {len(target_files)}")
    return ("success" if indexed_batch_files else "retry"), build_failures_seen


# -----------------------------
# Main
# -----------------------------

async def main_async() -> None:
    args = parse_args()

    if args.batch_size <= 0:
        raise RuntimeError("--batch-size must be positive")
    if args.index_batch_size <= 0:
        raise RuntimeError("--index-batch-size must be positive")
    if args.index_concurrency <= 0:
        raise RuntimeError("--index-concurrency must be positive")
    if args.max_build_failures <= 0:
        raise RuntimeError("--max-build-failures must be positive")
    if args.clean_staging and args.stage_mode == "move" and not args.force_clean_staging:
        raise RuntimeError(
            "--clean-staging is dangerous in move mode because staging is the cumulative corpus.\n"
            "If you really have another full backup and want to do this, add --force-clean-staging."
        )

    os.environ.pop("OPENAI_API_KEY", None)

    source_dir = abs_lexical(Path(args.source_paper_dir))
    source_manifest = resolve_source_manifest(source_dir, args.source_manifest)
    staging_dir = abs_lexical(Path(args.staging_dir))
    staging_manifest = staging_manifest_path(staging_dir, args.staging_manifest_name)
    pqa_home = abs_lexical(Path(args.pqa_home))
    state_file = abs_lexical(Path(args.state_file))
    bad_log = abs_lexical(Path(args.bad_log))
    bad_files_dir = abs_lexical(Path(args.bad_files_dir))

    safety_check_dirs(
        source_dir=source_dir,
        staging_dir=staging_dir,
        pqa_home=pqa_home,
        state_file=state_file,
        bad_log=bad_log,
        bad_files_dir=bad_files_dir,
    )

    source_dir.mkdir(parents=True, exist_ok=True)
    pqa_home.mkdir(parents=True, exist_ok=True)
    state_file.parent.mkdir(parents=True, exist_ok=True)
    bad_log.parent.mkdir(parents=True, exist_ok=True)
    bad_files_dir.mkdir(parents=True, exist_ok=True)

    if args.clean_staging and staging_dir.exists():
        print(f"Cleaning staging directory only: {staging_dir}")
        safe_remove_path_under(staging_dir, staging_dir.parent)
    staging_dir.mkdir(parents=True, exist_ok=True)

    os.environ["PQA_HOME"] = str(pqa_home)

    if args.restore_checkpoint_now:
        if not restore_checkpoint(pqa_home, args.index_name):
            raise RuntimeError("No checkpoint available to restore.")
        return

    source_rows = read_csv_manifest(source_manifest)
    staging_rows = read_csv_manifest_if_exists(staging_manifest)
    rows_by_file = merge_manifest_rows(
        staging_rows,  # cumulative metadata already used by staging
        source_rows,   # current/new metadata can override
    )

    state = load_state(state_file)

    matched_bad = find_mark_bad_matches(rows_by_file, args.mark_bad)
    if matched_bad:
        for rel in sorted(matched_bad):
            mark_bad(
                state,
                bad_log,
                rel,
                f"marked bad by user at {time.strftime('%Y-%m-%dT%H:%M:%S%z')}",
                "manual",
            )
            if args.quarantine_bad:
                quarantine_existing_file(
                    rel=rel,
                    candidates=[abs_lexical(staging_dir / rel), abs_lexical(source_dir / rel)],
                    quarantine_dir=bad_files_dir,
                    reason="manual mark-bad",
                )
        state.setdefault("history", []).append(
            {
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                "status": "mark_bad",
                "files": sorted(matched_bad),
            }
        )
        save_state_atomic(state_file, state)
        print(f"Marked {len(matched_bad)} file(s) as bad.")

    indexed = set(state.get("indexed_files", []))
    inflight = set(state.get("inflight_files", []))
    bad = set((state.get("bad_files") or {}).keys())

    ensure_rows_exist_for_files(rows_by_file, indexed, "indexed")
    ensure_rows_exist_for_files(rows_by_file, inflight - indexed - bad, "inflight")

    if args.prune_source_indexed:
        prune_source_indexed_files(
            source_dir=source_dir,
            staging_dir=staging_dir,
            indexed_files=indexed,
            dry_run=args.dry_run,
        )
        return

    source_available_unprocessed = [
        rel for rel in rows_by_file
        if rel not in indexed
        and rel not in bad
        and rel not in inflight
        and file_available_for_new_batch(source_dir, rel)
    ]

    missing_or_already_moved_unprocessed = [
        rel for rel in rows_by_file
        if rel not in indexed
        and rel not in bad
        and rel not in inflight
        and not file_available_for_new_batch(source_dir, rel)
    ]

    print("--- PaperQA batched index configuration ---")
    print("source_paper_dir:", source_dir)
    print("source_manifest:", source_manifest)
    print("staging_dir:", staging_dir)
    print("staging_manifest:", staging_manifest)
    print("pqa_home:", pqa_home)
    print("index_name:", args.index_name)
    print("state_file:", state_file)
    print("bad_log:", bad_log)
    print("bad_files_dir:", bad_files_dir)
    print("embedding:", args.embedding)
    print("batch_size:", args.batch_size)
    print("rebuild_index:", args.rebuild_index)
    print("index_batch_size:", args.index_batch_size)
    print("successful batches this run:", args.batches if args.batches else "all remaining")
    print("stage_mode:", args.stage_mode)
    print("strict_staging_cleanup:", args.strict_staging_cleanup)
    print("preflight_pdf:", args.preflight_pdf)
    print("preflight_max_pages:", args.preflight_max_pages)
    print("auto_mark_bad_on_build_failure:", args.auto_mark_bad_on_build_failure)
    print("quarantine_bad:", args.quarantine_bad)
    print("allow_llm_metadata:", args.allow_llm_metadata)
    print("source manifest rows:", len(source_rows))
    print("staging manifest rows:", len(staging_rows))
    print("known manifest rows:", len(rows_by_file))
    print("state indexed files:", len(indexed))
    print("state inflight files:", len(inflight))
    print("state bad files:", len(bad))
    print("available unprocessed source files:", len(source_available_unprocessed))
    print("unprocessed but not currently in source:", len(missing_or_already_moved_unprocessed))

    if missing_or_already_moved_unprocessed:
        print(
            "NOTE: Some manifest rows are not indexed/bad/inflight and are not present in source. "
            "This is normal only if those rows are stale metadata or files moved manually."
        )

    if args.validate_only:
        print("\nValidation OK. No staging changes and no index build were performed.")
        return

    max_batches = args.batches
    batch_index = 1
    built_any = False
    build_failures_seen = 0

    while True:
        if max_batches and batch_index > max_batches:
            break

        status, build_failures_seen = await run_one_batch(
            args=args,
            state=state,
            state_file=state_file,
            source_dir=source_dir,
            staging_dir=staging_dir,
            pqa_home=pqa_home,
            staging_manifest=staging_manifest,
            rows_by_file=rows_by_file,
            bad_log=bad_log,
            bad_files_dir=bad_files_dir,
            batch_index=batch_index,
            build_failures_seen=build_failures_seen,
        )

        state = load_state(state_file)

        if status == "done":
            break
        if status == "success":
            built_any = True
            batch_index += 1
            continue
        if status == "retry":
            # Retry the same successful-batch slot. Inflight may now be smaller or empty.
            continue

        raise RuntimeError(f"Unexpected batch status: {status}")

    indexed_total = len(state.get("indexed_files", []))
    inflight_total = len(state.get("inflight_files", []))
    bad_total = len(state.get("bad_files", {}))
    remaining_available = sum(
        1
        for rel in rows_by_file
        if rel not in set(state.get("indexed_files", []))
        and rel not in set((state.get("bad_files") or {}).keys())
        and rel not in set(state.get("inflight_files", []))
        and file_available_for_new_batch(source_dir, rel)
    )

    print("\n" + "=" * 80)
    print("Batched indexing run finished.")
    print("indexed_total:", indexed_total)
    print("inflight_total:", inflight_total)
    print("bad_total:", bad_total)
    print("remaining_available_source_total:", remaining_available)
    print("staging_manifest:", staging_manifest)
    print("state_file:", state_file)
    print("bad_log:", bad_log)
    print("bad_files_dir:", bad_files_dir)

    if inflight_total:
        print("\nThere are inflight files. Re-run the same command to resume them before adding many new files.")

    if built_any:
        print("\nNext safe command:")
        print(f"  python {Path(sys.argv[0]).name} --batch-size {args.batch_size} --stage-mode {args.stage_mode}")
    else:
        print("\nNo successful new batch was built.")


def main() -> None:
    try:
        asyncio.run(main_async())
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
        raise
    except Exception:
        print(
            "\nBatch failed. The state file should preserve indexed/inflight progress. "
            "If this is a PDF parser issue, check the bad log and traceback.\n",
            file=sys.stderr,
        )
        raise


if __name__ == "__main__":
    main()
