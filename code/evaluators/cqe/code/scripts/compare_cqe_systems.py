from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write(path: Path, data: list[dict[str, object]]) -> None:
    if not data:
        return
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)


def optional_config(root: Path) -> dict[str, object] | None:
    path = root / "run_config.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare two systems using the same CQE 15-task, 10-item binary protocol.")
    parser.add_argument("--a", required=True, type=Path)
    parser.add_argument("--b", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    config_a, config_b = optional_config(args.a), optional_config(args.b)
    compared_digests: dict[str, str] = {}
    if config_a is not None and config_b is not None:
        for key in ("questionnaire_digest", "prompt_digest", "metadata_digest", "judge_config_digest"):
            if config_a.get(key) != config_b.get(key):
                raise RuntimeError(f"Cannot compare: {key} differs")
            compared_digests[key] = str(config_a.get(key, ""))

    summary_a = json.loads((args.a / "summary.json").read_text(encoding="utf-8"))
    summary_b = json.loads((args.b / "summary.json").read_text(encoding="utf-8"))
    if summary_a["included_tasks"] != summary_b["included_tasks"] or summary_a["items_per_task"] != summary_b["items_per_task"]:
        raise RuntimeError("Cannot compare summaries with different included tasks or item counts")
    if summary_a["items_per_task"] != 10 or summary_a["task_count"] != 15:
        raise RuntimeError("Comparison requires the CQE 15-task, 10-item protocol")

    overall = []
    for summary in (summary_a, summary_b):
        dims = summary["unweighted_dimension_pass_rate"]
        overall.append({
            "system": summary["system"], "runs": summary["physical_runs"],
            "macro_QBQS_mean": summary["macro_QBQS_mean"], "macro_QBQS_sd": summary["macro_QBQS_sd"],
            "P_pass_rate": dims["P"], "G_pass_rate": dims["G"], "I_pass_rate": dims["I"], "A_pass_rate": dims["A"],
            "pooled_binary_score": summary["pooled_binary_score"],
            "FTC_rate": summary["full_task_completion_rate"], "critical_valid_rate": summary["critical_valid_rate"],
        })
    write(args.output / "same_judge_overall.csv", overall)

    tasks_a = {row["task_id"]: row for row in rows(args.a / "task_summary.csv")}
    tasks_b = {row["task_id"]: row for row in rows(args.b / "task_summary.csv")}
    if set(tasks_a) != set(summary_a["included_tasks"]) or set(tasks_b) != set(summary_b["included_tasks"]):
        raise RuntimeError("Task summary does not match the 15-task summary manifest")
    comparison = []
    for task_id in sorted(tasks_a):
        a, b = tasks_a[task_id], tasks_b[task_id]
        a_score, b_score = float(a["QBQS_mean"]), float(b["QBQS_mean"])
        comparison.append({
            "task_id": task_id, "system_A": summary_a["system"], "A_QBQS": a_score,
            "system_B": summary_b["system"], "B_QBQS": b_score,
            "B_minus_A_QBQS": b_score - a_score,
            "A_binary_score": a["binary_score"], "B_binary_score": b["binary_score"],
        })
    write(args.output / "same_judge_by_task.csv", comparison)
    manifest = {
        "status": "PASS", "protocol": "CQE 15-task 10-item unweighted binary comparison",
        "run_config_digests_compared": bool(compared_digests), "digests": compared_digests,
        "system_A": summary_a["system"], "system_B": summary_b["system"],
    }
    (args.output / "comparison_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "output": str(args.output)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
