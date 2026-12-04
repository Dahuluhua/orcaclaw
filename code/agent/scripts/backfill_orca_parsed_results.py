from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from orca_openclaw.core.json_io import read_json
from orca_openclaw.core.run_store import artifact_root, require_existing_run
from orca_openclaw.parse.orca_records import parse_run_orca_outputs
from orca_openclaw.remote.job_store import iter_job_states

_TERMINAL_JOB_STATES = {
    "completed",
    "application_failed",
    "failed",
    "missing_output",
    "transfer_failed",
    "cancelled",
}


def _existing_job_ids(run_id: str) -> set[str]:
    root = artifact_root(run_id, create=False) / "parsed" / "orca_outputs"
    out: set[str] = set()
    if not root.exists():
        return out
    for path in root.glob("*/output_record.json"):
        row = read_json(path)
        if isinstance(row, dict) and row.get("source_job_id"):
            out.add(str(row["source_job_id"]))
    return out


def backfill_run(run_id: str, *, force: bool = False) -> dict[str, Any]:
    require_existing_run(run_id)
    existing = _existing_job_ids(run_id)
    prepared: list[dict[str, Any]] = []
    skipped: list[dict[str, str]] = []
    failed: list[dict[str, str]] = []

    for job in iter_job_states(run_id):
        job_id = str(job.get("job_id") or "").strip()
        if not job_id:
            continue
        job_state = str(job.get("job_state") or "")
        transfer_state = str(job.get("transfer_state") or "")
        if transfer_state != "downloaded":
            skipped.append({"job_id": job_id, "reason": f"transfer_state={transfer_state or 'missing'}"})
            continue
        if job_state and job_state not in _TERMINAL_JOB_STATES:
            skipped.append({"job_id": job_id, "reason": f"job_state={job_state}"})
            continue
        if job_id in existing and not force:
            skipped.append({"job_id": job_id, "reason": "already_parsed"})
            continue
        try:
            result = parse_run_orca_outputs(run_id, job_id=job_id)
            records = [
                str(item.get("record_id") or "")
                for item in (result.get("records") or [])
                if isinstance(item, dict) and str(item.get("record_id") or "")
            ]
            if str(result.get("status") or "") != "completed" or not records:
                raise RuntimeError(str(result.get("summary") or "parser produced no records"))
            prepared.append({"job_id": job_id, "record_ids": records})
        except Exception as exc:
            failed.append({"job_id": job_id, "reason": f"{type(exc).__name__}: {exc}"})

    return {
        "run_id": run_id,
        "prepared": prepared,
        "skipped": skipped,
        "failed": failed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Backfill generic parsed ORCA records for already-downloaded jobs. This is an operator script, not an MCP tool."
    )
    parser.add_argument("--run-id", action="append", required=True, help="Existing ORCA workflow run ID. Repeat for multiple runs.")
    parser.add_argument("--force", action="store_true", help="Rebuild records even when the job already has a parsed record.")
    args = parser.parse_args()

    results = [backfill_run(run_id, force=bool(args.force)) for run_id in args.run_id]
    print(json.dumps({"runs": results}, ensure_ascii=False, indent=2))
    return 1 if any(item["failed"] for item in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
