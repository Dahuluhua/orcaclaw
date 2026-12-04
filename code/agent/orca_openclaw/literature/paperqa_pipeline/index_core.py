#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thin wrapper around the existing safe batched PaperQA index builder."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from .common import LibraryPaths, count_paperqa_manifest_rows, load_index_state


@dataclass(frozen=True)
class IndexSummary:
    index_library: str
    indexed_total: int
    inflight_total: int
    bad_total: int
    staging_manifest_rows: int
    state_file: Path
    staging_manifest: Path
    index_dir: Path
    index_mode: str = "sync"
    effective_index_mode: str = "sync"
    timing: dict[str, float] | None = None


def _tail(text: str, lines: int = 80) -> str:
    parts = (text or "").splitlines()
    return "\n".join(parts[-lines:])


def _parse_index_timing(stdout: str) -> dict[str, float]:
    """Extract [index_timing] lines emitted by the legacy builder."""
    timing: dict[str, float] = {}
    for line in (stdout or "").splitlines():
        m = re.search(r"\[index_timing\]\s*([A-Za-z0-9_\-]+):\s*([0-9.]+)s", line)
        if not m:
            continue
        key = m.group(1).strip().replace("-", "_")
        try:
            timing[key] = timing.get(key, 0.0) + float(m.group(2))
        except ValueError:
            pass
    return timing


def build_or_update_index(
    *,
    source_paths: LibraryPaths,
    index_paths: LibraryPaths,
    batch_size: int = 20,
    batches: int = 0,
    index_mode: str = "sync",
    index_batch_size: int = 10,
    index_concurrency: int = 1,
    embedding: str = "st-multi-qa-MiniLM-L6-cos-v1",
    embedding_config: dict | None = None,
    verbose: bool = False,
    python_executable: str | None = None,
    timeout_seconds: int | None = None,
    debug_dir: Path | None = None,
) -> IndexSummary:
    script = Path(__file__).resolve().parent / "index_builder_batched_move.py"
    py = python_executable or sys.executable

    normalized_mode = (index_mode or "sync").strip().lower()
    if normalized_mode not in {"sync", "rebuild"}:
        raise ValueError(f"Unsupported index_mode for build_or_update_index: {index_mode!r}")

    index_dir = index_paths.pqa_home / ".pqa" / "indexes" / index_paths.index_name
    has_existing_index = index_dir.exists() and any(index_dir.iterdir()) if index_dir.exists() else False
    # Sync mode needs an existing index to sync against. On a brand-new library,
    # fall back to rebuild once, then future runs can use sync.
    effective_index_mode = "rebuild" if normalized_mode == "sync" and not has_existing_index else normalized_mode

    cmd = [
        py,
        str(script),
        "--source-paper-dir", str(source_paths.inbox_dir),
        "--source-manifest", "paperqa_manifest.csv",
        "--staging-dir", str(index_paths.staging_dir),
        "--staging-manifest-name", "paperqa_manifest.csv",
        "--pqa-home", str(index_paths.pqa_home),
        "--index-name", index_paths.index_name,
        "--state-file", str(index_paths.state_file),
        "--bad-log", str(index_paths.bad_log),
        "--bad-files-dir", str(index_paths.bad_files_dir),
        "--batch-size", str(batch_size),
        "--batches", str(batches),
        "--stage-mode", "move",
        "--index-batch-size", str(index_batch_size),
        "--index-concurrency", str(index_concurrency),
        "--embedding", str(embedding or "st-multi-qa-MiniLM-L6-cos-v1"),
        # Downloader ingestion has already validated each PDF. PaperQA's full
        # parser remains authoritative and records any later-page failure.
        "--no-preflight-pdf",
    ]

    if (embedding_config or {}).get("local_files_only", True):
        cmd.append("--embedding-local-files-only")

    if effective_index_mode == "sync":
        cmd.append("--no-rebuild-index")
    else:
        cmd.append("--rebuild-index")

    if debug_dir is not None:
        try:
            debug_dir.mkdir(parents=True, exist_ok=True)
            (debug_dir / "index_command.json").write_text(
                json.dumps({"cmd": cmd, "timeout_seconds": timeout_seconds, "started_at": time.time()}, ensure_ascii=False, indent=2, default=str),
                encoding="utf-8",
            )
        except Exception:
            pass

    stdout_text = ""
    try:
        if verbose:
            proc = subprocess.run(cmd, check=True, text=True, timeout=timeout_seconds)
        else:
            proc = subprocess.run(cmd, text=True, capture_output=True, timeout=timeout_seconds)
            stdout_text = proc.stdout or ""
            if debug_dir is not None:
                try:
                    (debug_dir / "index_builder.stdout.log").write_text(proc.stdout or "", encoding="utf-8", errors="replace")
                    (debug_dir / "index_builder.stderr.log").write_text(proc.stderr or "", encoding="utf-8", errors="replace")
                except Exception:
                    pass
            if proc.returncode != 0:
                print("PaperQA index build failed. Last stdout lines:", file=sys.stderr)
                print(_tail(proc.stdout), file=sys.stderr)
                print("\nLast stderr lines:", file=sys.stderr)
                print(_tail(proc.stderr), file=sys.stderr)
                raise subprocess.CalledProcessError(proc.returncode, cmd, output=proc.stdout, stderr=proc.stderr)
    except subprocess.TimeoutExpired as exc:
        if debug_dir is not None:
            try:
                (debug_dir / "index_timeout.json").write_text(
                    json.dumps({
                        "error_type": "TimeoutExpired",
                        "timeout_seconds": timeout_seconds,
                        "cmd": cmd,
                        "stdout_tail": _tail(exc.stdout.decode("utf-8", errors="replace") if isinstance(exc.stdout, bytes) else str(exc.stdout or "")),
                        "stderr_tail": _tail(exc.stderr.decode("utf-8", errors="replace") if isinstance(exc.stderr, bytes) else str(exc.stderr or "")),
                    }, ensure_ascii=False, indent=2),
                    encoding="utf-8",
                )
            except Exception:
                pass
        raise

    index_timing = _parse_index_timing(stdout_text)
    state = load_index_state(index_paths)
    indexed_total = len(state.get("indexed_files") or [])
    inflight_total = len(state.get("inflight_files") or [])
    bad_files = state.get("bad_files") or {}
    bad_total = len(bad_files if isinstance(bad_files, dict) else {})

    return IndexSummary(
        index_library=index_paths.name,
        indexed_total=indexed_total,
        inflight_total=inflight_total,
        bad_total=bad_total,
        staging_manifest_rows=count_paperqa_manifest_rows(index_paths.staging_manifest),
        state_file=index_paths.state_file,
        staging_manifest=index_paths.staging_manifest,
        index_dir=index_dir,
        index_mode=normalized_mode,
        effective_index_mode=effective_index_mode,
        timing=index_timing,
    )


def read_existing_index_summary(*, index_paths: LibraryPaths) -> IndexSummary:
    """Read current index/staging state without invoking the PaperQA builder."""
    state = load_index_state(index_paths)
    indexed_total = len(state.get("indexed_files") or [])
    inflight_total = len(state.get("inflight_files") or [])
    bad_files = state.get("bad_files") or {}
    bad_total = len(bad_files if isinstance(bad_files, dict) else {})
    index_dir = index_paths.pqa_home / ".pqa" / "indexes" / index_paths.index_name
    return IndexSummary(
        index_library=index_paths.name,
        indexed_total=indexed_total,
        inflight_total=inflight_total,
        bad_total=bad_total,
        staging_manifest_rows=count_paperqa_manifest_rows(index_paths.staging_manifest),
        state_file=index_paths.state_file,
        staging_manifest=index_paths.staging_manifest,
        index_dir=index_dir,
        index_mode="skip",
        effective_index_mode="skip",
        timing={},
    )
