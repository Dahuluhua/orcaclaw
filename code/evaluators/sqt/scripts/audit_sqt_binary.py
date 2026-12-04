from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

VALID_SCORES = (0, 1, "N/A")


def csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def read_evidence_metadata(path: Path) -> dict[str, Any]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) < 4 or lines[0] != "---" or lines[2] != "---":
        raise ValueError(f"Malformed evidence bundle: {path}")
    return json.loads(lines[1])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    root = args.output.resolve()
    errors: list[str] = []
    config_path = root / "run_config.json"
    if not config_path.is_file():
        raise FileNotFoundError(config_path)
    config = json.loads(config_path.read_text(encoding="utf-8"))

    expected_requests = int(config["jobs"])
    base_units = int(config.get("base_task_run_units", 0))
    judge_repeats = int(config.get("judge_repeats", 1))
    items_per_task = int(config.get("items_per_task", 10))
    expected_items = expected_requests * items_per_task
    expected_repeat_ids = set(range(1, judge_repeats + 1))

    if expected_requests != base_units * judge_repeats:
        errors.append("jobs != base_task_run_units * judge_repeats")
    if judge_repeats != 5:
        errors.append(f"judge_repeats must be 5, found {judge_repeats}")
    if config.get("evidence_mode") != "with_extrac_sqt":
        errors.append("run_config evidence_mode is not with_extrac_sqt")
    if float(config.get("temperature", -1)) != 0.0:
        errors.append(f"temperature must be 0, found {config.get('temperature')!r}")
    if config.get("reasoning_effort") != "provider_default":
        errors.append(f"reasoning_effort must be provider_default, found {config.get('reasoning_effort')!r}")
    if config.get("score_domain") != [0, 1, "N/A"]:
        errors.append(f"unexpected score domain: {config.get('score_domain')!r}")

    response_dir = root / "raw_judge_responses"
    responses = list(response_dir.glob("*.json")) if response_dir.is_dir() else []
    if len(responses) != expected_requests:
        errors.append(f"expected {expected_requests} responses, found {len(responses)}")

    count = 0
    provider_models: set[str] = set()
    repeats_by_pair: dict[tuple[str, str], Counter[int]] = defaultdict(Counter)

    for path in responses:
        response = json.loads(path.read_text(encoding="utf-8"))
        task_id = str(response.get("task_id", ""))
        run_id = str(response.get("run_id", ""))
        repeat = int(response.get("judge_repeat", 0) or 0)
        repeats_by_pair[(run_id, task_id)][repeat] += 1
        if repeat not in expected_repeat_ids:
            errors.append(f"{path.name}: invalid judge_repeat {repeat}")

        expected_ids = {f"{task_id}_{i:02d}" for i in range(1, items_per_task + 1)}
        scores = response.get("result", {}).get("scores", [])
        found_ids = {str(row.get("item_id")) for row in scores if isinstance(row, dict)}
        if len(scores) != items_per_task:
            errors.append(f"{path.name}: expected {items_per_task} scores")
        if found_ids != expected_ids:
            errors.append(f"{path.name}: item IDs differ from expected")
        for row in scores:
            score = row.get("score")
            if isinstance(score, bool) or score not in VALID_SCORES:
                errors.append(f"{path.name}/{row.get('item_id')}: invalid score {score!r}")
            count += 1

        required = (
            ("questionnaire_digest", config.get("questionnaire_digest")),
            ("prompt_digest", config.get("prompt_digest")),
            ("judge_config_digest", config.get("judge_config_digest")),
            ("evidence_mode", "with_extrac_sqt"),
            ("requested_model", config.get("model")),
            ("temperature", 0.0),
            ("reasoning_effort", "provider_default"),
            ("max_completion_tokens", config.get("max_completion_tokens")),
        )
        for field, expected in required:
            if response.get(field) != expected:
                errors.append(f"{path.name}: {field} mismatch")
        provider_models.add(str(response.get("provider_model", "")))

        evidence_path = root / "evidence" / f"run{run_id}" / f"{task_id}.md"
        if not evidence_path.is_file():
            errors.append(f"{path.name}: missing evidence bundle {evidence_path}")
            continue
        try:
            metadata = read_evidence_metadata(evidence_path)
        except (ValueError, json.JSONDecodeError) as exc:
            errors.append(str(exc))
            continue
        evidence_text = str(metadata.get("text", ""))
        digest = hashlib.sha256(evidence_text.encode("utf-8")).hexdigest()
        if digest != response.get("evidence_digest") or digest != metadata.get("digest"):
            errors.append(f"{path.name}: evidence digest mismatch")
        if metadata.get("extra_digest") != response.get("extra_digest"):
            errors.append(f"{path.name}: extrac_SQT digest mismatch")

    for pair, counts in sorted(repeats_by_pair.items()):
        observed = set(counts)
        if observed != expected_repeat_ids:
            errors.append(f"{pair}: repeat IDs {sorted(observed)} != {sorted(expected_repeat_ids)}")
        duplicates = {r: n for r, n in counts.items() if n != 1}
        if duplicates:
            errors.append(f"{pair}: duplicate/missing repeat counts {duplicates}")
    if len(repeats_by_pair) != base_units:
        errors.append(f"expected {base_units} task-run pairs, found {len(repeats_by_pair)}")

    if count != expected_items:
        errors.append(f"expected {expected_items} judgments, found {count}")

    required_reports = (
        "score_details.csv", "judge_repeat_scores.csv", "task_run_scores.csv",
        "task_summary.csv", "judge_repeat_macro_scores.csv",
        "global_judge_repeat_summary.csv", "physical_run_summary.csv",
        "dimension_summary.csv", "item_summary.csv", "failed_items.csv",
        "api_usage_by_task.csv", "paper_results_table.csv", "summary.json", "summary.md",
    )
    for name in required_reports:
        if not (root / name).is_file():
            errors.append(f"missing report: {name}")
    detail_path = root / "score_details.csv"
    if detail_path.is_file() and len(csv_rows(detail_path)) != expected_items:
        errors.append("score_details.csv row count mismatch")

    result = {
        "status": "PASS" if not errors else "FAIL",
        "physical_runs": len(config.get("runs", [])),
        "base_task_run_units": base_units,
        "judge_repeats": judge_repeats,
        "llm_requests": expected_requests,
        "candidate_item_judgments": count,
        "model_requested": config.get("model"),
        "base_url": config.get("base_url"),
        "provider_models_returned": sorted(provider_models),
        "temperature": config.get("temperature"),
        "reasoning_effort": config.get("reasoning_effort"),
        "errors": errors,
    }
    text = json.dumps(result, ensure_ascii=False, indent=2)
    print(text)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(text + "\n", encoding="utf-8")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
