from __future__ import annotations

import argparse
import json
import os
import sys
import time
import traceback
from pathlib import Path
from typing import Any

from orca_openclaw.literature.paperqa_ingest_service import ingest_literature_library

_WORKER_DEBUG_DIR: Path | None = None


def _write_jsonl(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False, default=str) + "\n")
        f.flush()


def _trace_event(event: str, **data: Any) -> None:
    payload = {"event": event, "ts": time.time(), "pid": os.getpid(), **data}
    if _WORKER_DEBUG_DIR is not None:
        try:
            _write_jsonl(_WORKER_DEBUG_DIR / "worker.trace.jsonl", payload)
        except Exception:
            pass


def _setup_worker_observability(debug_dir: Path | None) -> None:
    global _WORKER_DEBUG_DIR
    _WORKER_DEBUG_DIR = debug_dir
    if debug_dir is not None:
        debug_dir.mkdir(parents=True, exist_ok=True)


def _teardown_worker_observability() -> None:
    global _WORKER_DEBUG_DIR
    _WORKER_DEBUG_DIR = None


def _run(input_file: Path, output_file: Path, debug_dir: Path | None) -> int:
    t0 = time.perf_counter()
    _setup_worker_observability(debug_dir)
    _trace_event(
        "paperqa_ingest_worker_once.start",
        input_file=str(input_file),
        output_file=str(output_file),
        debug_dir=str(debug_dir) if debug_dir else None,
        python=sys.executable,
        cwd=os.getcwd(),
    )
    try:
        payload_in = json.loads(input_file.read_text(encoding="utf-8"))
        _trace_event(
            "paperqa_ingest_worker_once.input_loaded",
            library=payload_in.get("library"),
            query_count=len(payload_in.get("search_queries") or []),
            target_papers=payload_in.get("target_papers"),
            tool_timeout_seconds=payload_in.get("_tool_timeout_seconds"),
            tool_debug_options=payload_in.get("_tool_debug_options"),
        )
        payload = ingest_literature_library(
            search_queries=payload_in.get("search_queries") or [],
            library=payload_in.get("library"),
            config_path=payload_in.get("config_path"),
            target_papers=payload_in.get("target_papers"),
            year_from=payload_in.get("year_from"),
            year_to=payload_in.get("year_to"),
            venue=payload_in.get("venue"),
            debug_dir=debug_dir,
        )
        out: dict[str, Any] = {"status": "completed", "payload": payload}
        _trace_event(
            "paperqa_ingest_worker_once.completed",
            sec=round(time.perf_counter() - t0, 3),
            library=payload.get("library") if isinstance(payload, dict) else None,
            usable_count=payload.get("usable_count") if isinstance(payload, dict) else None,
        )
    except Exception as exc:
        out = {
            "status": "failed",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback": traceback.format_exc(),
        }
        _trace_event(
            "paperqa_ingest_worker_once.failed",
            sec=round(time.perf_counter() - t0, 3),
            error_type=type(exc).__name__,
            error=str(exc),
        )

    output_file.parent.mkdir(parents=True, exist_ok=True)
    tmp_file = output_file.with_suffix(output_file.suffix + ".tmp")
    tmp_file.write_text(json.dumps(out, ensure_ascii=False, default=str), encoding="utf-8")
    tmp_file.replace(output_file)
    _trace_event(
        "paperqa_ingest_worker_once.output_written",
        sec=round(time.perf_counter() - t0, 3),
        output_file=str(output_file),
        output_size=output_file.stat().st_size if output_file.exists() else None,
    )
    _teardown_worker_observability()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Run one PaperQA literature ingest and write JSON output.")
    parser.add_argument("--input-file", required=True)
    parser.add_argument("--output-file", required=True)
    parser.add_argument("--debug-dir", default=None)
    args = parser.parse_args()
    debug_dir = Path(args.debug_dir).expanduser().resolve() if args.debug_dir else None
    try:
        return _run(Path(args.input_file), Path(args.output_file), debug_dir)
    finally:
        _teardown_worker_observability()


if __name__ == "__main__":
    raise SystemExit(main())
