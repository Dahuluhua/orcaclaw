"""Recompute session metrics, planning totals, submitted jobs and run extrema."""
from __future__ import annotations
import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "results/action_statistics"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def check_equal(left, right, description, tolerance=1e-8):
    if abs(float(left) - float(right)) > tolerance:
        raise ValueError(f"{description}: {left} != {right}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--tables-only", action="store_true", help="Rebuild ledger totals and extrema without opening raw archives")
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists() or ROOT / "results" in output.parents:
        parser.error("Use a new output directory outside results/.")
    output.mkdir(parents=True)
    report = {}
    observations = rows(DATA / "extrema/run_observations.csv")
    extrema = rows(DATA / "extrema/run_extrema.csv")
    for row in extrema:
        if row["level"] != "run":
            raise ValueError("Only run-level extrema are expected")
        group, metric = row["group"], row["metric_id"]
        values = [float(r[metric]) for r in observations if r["coverage_status"] == "observed"
                  and (group == "ALL" or r["dataset"] == group) and r.get(metric, "") != ""]
        check_equal(len(values), row["valid_n"], f"{metric} denominator")
        check_equal(min(values), row["min_value"], f"{metric} minimum")
        check_equal(max(values), row["max_value"], f"{metric} maximum")
    report["matched_extrema_rows"] = len(extrema)
    jobs = rows(DATA / "combined/entities/details/execution_jobs.csv")
    by_session = defaultdict(set)
    for row in jobs:
        if row["submit_source_lines"].strip():
            by_session[row["session_id"]].add((row["scientific_run_id"], row["job_id"]))
    totals = defaultdict(int)
    for row in rows(DATA / "combined/entities/details/task_run_all_entity_metrics.csv"):
        if row["knowledge_status"] == "NA_no_observed_session":
            continue
        count = len(by_session[row["session_id"]])
        check_equal(count, row["submitted_execution_job_count"], "submitted job count")
        totals[row["dataset"]] += count
    report["submitted_jobs"] = dict(totals)
    result = subprocess.run([sys.executable, "-B", str(ROOT / "code/analysis/actions/recompute_planning.py")],
                            check=True, capture_output=True, encoding="utf-8")
    report["planning"] = json.loads(result.stdout)["checks"]
    if not args.tables_only:
        raw = output / "raw_sessions"
        for archive in sorted((ROOT / "results/raw_runs").glob("*.zip")):
            with zipfile.ZipFile(archive) as z:
                for item in z.infolist():
                    name = Path(item.filename)
                    if "session" not in name.parts or name.suffix not in {".json", ".jsonl"}:
                        continue
                    destination = (raw / name).resolve()
                    if raw not in destination.parents:
                        raise ValueError(f"Unsafe archive member: {name}")
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(z.read(item))
        metrics = output / "session_metrics"
        subprocess.run([sys.executable, "-B", str(ROOT / "code/analysis/actions/extract_offline_session_metrics.py"),
                        "--raw-root", str(raw), "--output", str(metrics), "--skip-full-file-inventory"], check=True)
        expected = {r["session_id"]: r for r in rows(DATA / "combined/details/session_summary.csv")}
        actual = {r["session_id"]: r for r in rows(metrics / "session_summary.csv")}
        if expected.keys() != actual.keys():
            raise ValueError("Raw-session coverage differs from the 142-session reference")
        fields = ["assistant_messages", "assistant_text_messages", "primary_tool_calls", "tool_result_messages",
                  "trajectory_model_completed_unique", "raw_usage_input", "raw_usage_output", "raw_usage_total_tokens",
                  "trajectory_usage_input", "trajectory_usage_output", "trajectory_usage_cache_read", "trajectory_usage_total"]
        for sid in expected:
            for field in fields:
                check_equal(expected[sid][field], actual[sid][field], f"{sid}/{field}")
        report["raw_sessions_matched"] = len(actual)
        report["matched_session_metric_cells"] = len(fields) * len(actual)
        # Check each reviewed message against its immutable session message identifier.
        messages = {}
        for p in raw.rglob("*.jsonl"):
            if p.name.endswith(".trajectory.jsonl"):
                continue
            messages[p.stem] = p.read_text(encoding="utf-8-sig").splitlines()
        ledger = rows(DATA / "planning/evidence/planning_message_ledger.csv")
        for row in ledger:
            record = json.loads(messages[row["session_id"]][int(row["source_line"]) - 1])
            if record.get("id", "") != row["message_id"]:
                raise ValueError(f"Planning message source differs: {row['session_id']}/{row['source_line']}")
        report["planning_source_messages_matched"] = len(ledger)
    report["status"] = "PASS"
    report["api_calls"] = 0
    (output / "reproduction.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
