from __future__ import annotations

import argparse
import json
import os
import sys
import time
import traceback
from pathlib import Path
from typing import Any

from orca_openclaw.kg.service import query_orca_manual_kg


def _write_jsonl(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(payload, ensure_ascii=False, default=str) + "\n")
        fh.flush()


def _trace(debug_dir: Path | None, event: str, **data: Any) -> None:
    if debug_dir is None:
        return
    try:
        _write_jsonl(debug_dir / "worker.trace.jsonl", {"event": event, "ts": time.time(), "pid": os.getpid(), **data})
    except Exception:
        pass


def _run(input_file: Path, output_file: Path, debug_dir: Path | None) -> int:
    started = time.perf_counter()
    try:
        payload_in = json.loads(input_file.read_text(encoding="utf-8"))
        question = str(payload_in.get("question") or "")
        _trace(debug_dir, "kg_query_worker_once.start", question_len=len(question), run_id=payload_in.get("run_id"))
        payload = query_orca_manual_kg(
            question=question,
            run_id=payload_in.get("run_id"),
        )
        out = {"status": "completed", "payload": payload}
        _trace(debug_dir, "kg_query_worker_once.completed", sec=round(time.perf_counter() - started, 3), answer_len=len(str(payload.get("answer") or "")))
    except Exception as exc:
        out = {"status": "failed", "error_type": type(exc).__name__, "error": str(exc), "traceback": traceback.format_exc()}
        _trace(debug_dir, "kg_query_worker_once.failed", sec=round(time.perf_counter() - started, 3), error_type=type(exc).__name__, error=str(exc))
    output_file.parent.mkdir(parents=True, exist_ok=True)
    tmp = output_file.with_suffix(output_file.suffix + ".tmp")
    tmp.write_text(json.dumps(out, ensure_ascii=False, default=str), encoding="utf-8")
    tmp.replace(output_file)
    _trace(debug_dir, "kg_query_worker_once.output_written", output_file=str(output_file), output_size=output_file.stat().st_size if output_file.exists() else None)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Run one ORCA manual KG query and write JSON output.")
    parser.add_argument("--input-file", required=True)
    parser.add_argument("--output-file", required=True)
    parser.add_argument("--debug-dir", default=None)
    args = parser.parse_args()
    debug_dir = Path(args.debug_dir).expanduser().resolve() if args.debug_dir else None
    return _run(Path(args.input_file), Path(args.output_file), debug_dir)


if __name__ == "__main__":
    raise SystemExit(main())
