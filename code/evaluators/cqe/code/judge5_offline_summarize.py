"""Offline-only aggregation for complete new Judge5 raw responses."""
from __future__ import annotations
import argparse
import hashlib
import json
import socket
import sys
from pathlib import Path

def _blocked_socket(*_args, **_kwargs):
    raise RuntimeError("Network is blocked: Judge5 offline aggregation never contacts a service")

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from cqe_eval.judge5_reporting import validate_judge5_responses, write_judge5_reports
from cqe_eval.questionnaire import parse_questionnaire
socket.socket = _blocked_socket


def main() -> int:
    parser = argparse.ArgumentParser(description="Aggregate complete CQE Judge5 responses without network access.")
    parser.add_argument("--paired-eval", required=True, type=Path, help="Judge5 paired_eval directory containing raw_judge_responses and audit manifest")
    parser.add_argument("--output", type=Path, default=None, help="Output directory; defaults to --paired-eval")
    parser.add_argument("--allow-synthetic-fixture", action="store_true", help="Test-only: accept explicitly marked synthetic records only when --output is separate.")
    parser.add_argument("--selected-cqe06-cqe11", action="store_true", help="Use the explicit CQE06/CQE11 50-job Judge5 scope recorded in run_config.")
    args = parser.parse_args()
    paired = args.paired_eval.resolve()
    output = args.output.resolve() if args.output else paired
    raw_root = paired / "raw_judge_responses"
    manifest_name = "judge5_job_manifest_50rows.csv" if args.selected_cqe06_cqe11 else "judge5_job_manifest_375rows.csv"
    manifest_path = paired / "audit" / manifest_name
    run_config = json.loads((paired / "run_config.json").read_text(encoding="utf-8"))
    task_ids = ("CQE06", "CQE11") if args.selected_cqe06_cqe11 else None
    if task_ids is not None:
        if tuple(run_config.get("included_tasks", ())) != task_ids or run_config.get("jobs") != 50:
            raise RuntimeError("Selected CQE06/CQE11 scope does not match run_config")
    if run_config.get("job_manifest_sha256") != hashlib.sha256(manifest_path.read_bytes()).hexdigest():
        raise RuntimeError("Judge5 job manifest does not match the prepared run configuration")
    if output != paired and output.exists():
        raise RuntimeError(f"Offline output must be a new directory: {output}")
    if args.allow_synthetic_fixture and (args.output is None or output == paired):
        raise RuntimeError("Synthetic fixture aggregation requires a separate explicit --output")
    import csv
    with manifest_path.open(encoding="utf-8-sig", newline="") as handle:
        manifest = list(csv.DictReader(handle))
    responses = [json.loads(path.read_text(encoding="utf-8-sig")) for path in sorted(raw_root.glob("*.json"))]
    rubrics = parse_questionnaire(ROOT / "CQE_Expert_Questionnaire_15x10_OC_EN.md")
    # Validate every raw record before this entrypoint creates an output directory.
    validate_judge5_responses(responses, rubrics, manifest, allow_synthetic=args.allow_synthetic_fixture, **({"task_ids": task_ids} if task_ids else {}))
    output.mkdir(parents=True, exist_ok=True)
    summary = write_judge5_reports(output, responses, rubrics, manifest, allow_synthetic=args.allow_synthetic_fixture, **({"task_ids": task_ids} if task_ids else {}))
    (output / "judge5_offline_run_manifest.json").write_text(json.dumps({
        "entrypoint": "judge5_offline_summarize.py", "network_blocked": True,
        "api_calls_made": 0, "raw_response_count": len(responses), "selected_tasks": list(task_ids) if task_ids else None, "summary": summary,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "api_calls_made": 0, **summary}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
