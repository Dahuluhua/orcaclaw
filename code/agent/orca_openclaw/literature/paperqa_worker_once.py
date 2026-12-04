# orca_openclaw/literature/paperqa_worker_once.py
from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
import time
import traceback
from pathlib import Path
from typing import Any

from orca_openclaw.literature.paperqa_service import ask_literature_guidance_async

_WORKER_DEBUG_DIR: Path | None = None


def _write_jsonl(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False, default=str) + "\n")
        f.flush()


def _trace_event(event: str, **data: Any) -> None:
    payload = {
        "event": event,
        "ts": time.time(),
        "pid": os.getpid(),
        **data,
    }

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


async def _run(
    question_file: Path,
    output_file: Path,
    config_path: str | None,
    library: str | None,
    debug_dir: Path | None,
) -> int:
    t0 = time.perf_counter()
    _setup_worker_observability(debug_dir)

    _trace_event(
        "paperqa_worker_once.start",
        question_file=str(question_file),
        output_file=str(output_file),
        config_path=config_path,
        library=library,
        debug_dir=str(debug_dir) if debug_dir else None,
        python=sys.executable,
        cwd=os.getcwd(),
        pqa_home=os.getenv("PQA_HOME"),
        cuda_visible_devices=os.getenv("CUDA_VISIBLE_DEVICES"),
    )

    try:
        question = question_file.read_text(encoding="utf-8")
        _trace_event("paperqa_worker_once.question_loaded", question_len=len(question))

        payload = await ask_literature_guidance_async(
            question,
            config_path=config_path,
            library=library,
            debug_dir=debug_dir,
        )
        out: dict[str, Any] = {
            "status": "completed",
            "payload": payload,
        }
        _trace_event(
            "paperqa_worker_once.completed",
            sec=round(time.perf_counter() - t0, 3),
            answer_len=len(str(payload.get("answer") or "")) if isinstance(payload, dict) else None,
            sources_len=len(payload.get("sources") or []) if isinstance(payload, dict) else None,
        )
    except Exception as exc:
        out = {
            "status": "failed",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback": traceback.format_exc(),
        }
        _trace_event(
            "paperqa_worker_once.failed",
            sec=round(time.perf_counter() - t0, 3),
            error_type=type(exc).__name__,
            error=str(exc),
        )

    output_file.parent.mkdir(parents=True, exist_ok=True)
    tmp_file = output_file.with_suffix(output_file.suffix + ".tmp")
    tmp_file.write_text(json.dumps(out, ensure_ascii=False, default=str), encoding="utf-8")
    tmp_file.replace(output_file)

    _trace_event(
        "paperqa_worker_once.output_written",
        sec=round(time.perf_counter() - t0, 3),
        output_file=str(output_file),
        output_size=output_file.stat().st_size if output_file.exists() else None,
    )
    _teardown_worker_observability()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Run one PaperQA literature query and write JSON output.")
    parser.add_argument("--input-file", default=None, help="JSON payload with question/config/library. Preferred for background core tasks.")
    parser.add_argument("--question-file", default=None)
    parser.add_argument("--output-file", required=True)
    parser.add_argument("--config-path", default=None)
    parser.add_argument("--library", default=None)
    parser.add_argument("--debug-dir", default=None)
    args = parser.parse_args()

    debug_dir = Path(args.debug_dir).expanduser().resolve() if args.debug_dir else None
    config_path = args.config_path
    library = args.library

    if args.input_file:
        payload = json.loads(Path(args.input_file).read_text(encoding="utf-8"))
        question_text = str(payload.get("question") or "")
        config_path = payload.get("config_path") or config_path
        library = payload.get("library") or library
        question_file = Path(args.input_file).with_name("question.txt")
        question_file.write_text(question_text, encoding="utf-8")
    elif args.question_file:
        question_file = Path(args.question_file)
    else:
        raise SystemExit("--input-file or --question-file is required")

    try:
        return asyncio.run(
            _run(
                question_file=question_file,
                output_file=Path(args.output_file),
                config_path=config_path,
                library=library,
                debug_dir=debug_dir,
            )
        )
    finally:
        _teardown_worker_observability()


if __name__ == "__main__":
    raise SystemExit(main())
