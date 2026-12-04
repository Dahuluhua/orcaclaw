"""Audit a prepared or completed CQE Judge5 paired result without network access."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from cqe_eval.judge5_reporting import validate_judge5_responses
from cqe_eval.questionnaire import parse_questionnaire


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit CQE Judge5 preparation or completed raw data.")
    parser.add_argument("--paired-eval", required=True, type=Path)
    args = parser.parse_args()
    paired = args.paired_eval.resolve()
    config = json.loads((paired / "run_config.json").read_text(encoding="utf-8"))
    with (paired / "audit" / "judge5_job_manifest_375rows.csv").open(encoding="utf-8-sig", newline="") as handle:
        jobs = list(csv.DictReader(handle))
    job_manifest_path = paired / "audit" / "judge5_job_manifest_375rows.csv"
    if config.get("job_manifest_sha256") != hashlib.sha256(job_manifest_path.read_bytes()).hexdigest():
        raise RuntimeError("Judge5 job manifest hash does not match run_config")
    if len(jobs) != 375 or len({row["pair_id"] for row in jobs}) != 375:
        raise RuntimeError("Expected a unique 375-row Judge5 job manifest")
    raw_root = paired / "raw_judge_responses"
    responses = [json.loads(path.read_text(encoding="utf-8-sig")) for path in raw_root.glob("*.json")] if raw_root.is_dir() else []
    if not responses:
        if not config.get("prepared_only") or config.get("llm_scoring_performed") or config.get("raw_response_count") != 0:
            raise RuntimeError("Prepared-only run_config is inconsistent")
        print(json.dumps({"status": "PREPARED_ONLY_PASS", "jobs": 375, "raw_responses": 0, "api_calls_made": 0}))
        return 0
    if len(responses) != 375:
        raise RuntimeError("Completed Judge5 result must have exactly 375 raw responses")
    validate_judge5_responses(responses, parse_questionnaire(ROOT / "CQE_Expert_Questionnaire_15x10_OC_EN.md"), jobs)
    print(json.dumps({"status": "COMPLETE_RAW_PASS", "jobs": 375, "raw_responses": 375, "candidate_item_judgments": 7500}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

