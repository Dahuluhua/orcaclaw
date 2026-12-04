from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import agent_eval

ROOT = Path(__file__).resolve().parent
OUTPUT_ROOT = Path("outputs_v3/CQE15_runs_final")
RUBRIC = ROOT / "rubric/agent_process_20_v3.md"
EXPECTED_SESSIONS = 75
REPEATS = 5


def count_csv(path: Path) -> int:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return sum(1 for _ in csv.DictReader(handle))


def main() -> None:
    global OUTPUT_ROOT
    parser = argparse.ArgumentParser(description="Rebuild a writable copy of archived process scores.")
    parser.add_argument("--output-root", required=True, type=Path)
    args = parser.parse_args()
    OUTPUT_ROOT = args.output_root.resolve()
    agent_eval.RUBRIC = RUBRIC
    if not OUTPUT_ROOT.is_dir() or not RUBRIC.is_file():
        raise SystemExit("Archive is incomplete: expected output root and rubric are required")

    rubric_hash = hashlib.sha256(RUBRIC.read_bytes()).hexdigest()
    if hashlib.sha256((OUTPUT_ROOT / "rubric_used.md").read_bytes()).hexdigest() != rubric_hash:
        raise SystemExit("rubric_used.md differs from the frozen v3 rubric")

    before = {
        name: hashlib.sha256((OUTPUT_ROOT / name).read_bytes()).hexdigest()
        for name in (
            "judge_manifest.csv",
            "item_positive_rate_and_repeat_agreement.csv",
            "scores_by_session_repeat_dimension.csv",
            "scores_by_session_mean.csv",
            "scores_by_task.csv",
            "scores_dataset.csv",
            "rubric_used.md",
        )
    }

    result = agent_eval.rebuild_result_summaries(OUTPUT_ROOT, expected_sessions=EXPECTED_SESSIONS, repeats=REPEATS)

    after = {name: hashlib.sha256((OUTPUT_ROOT / name).read_bytes()).hexdigest() for name in before}
    changed = [name for name in before if before[name] != after[name]]
    if changed:
        raise SystemExit(f"Rebuilt tables differ from the archived tables: {changed}")

    expected_rows = {
        "extraction_manifest.csv": 75,
        "judge_manifest.csv": 75,
        "item_positive_rate_and_repeat_agreement.csv": 20,
        "scores_by_session_repeat_dimension.csv": 3375,
        "scores_by_session_mean.csv": 675,
        "scores_by_task.csv": 135,
        "scores_dataset.csv": 9,
    }
    for name, expected in expected_rows.items():
        actual = count_csv(OUTPUT_ROOT / name)
        if actual != expected:
            raise SystemExit(f"{name}: expected {expected} rows, found {actual}")

    with (OUTPUT_ROOT / "scores_dataset.csv").open("r", encoding="utf-8-sig", newline="") as handle:
        overall = next(row for row in csv.DictReader(handle) if row["dimension"] == "OVERALL")
    print(json.dumps({
        "status": "OK",
        **result,
        "overall_mean": float(overall["mean_session_score"]),
        "complete_sessions": int(overall["complete_sessions"]),
        "rubric_sha256": rubric_hash,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
