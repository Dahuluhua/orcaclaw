from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

TASKS = {f"UQE{2 * (q - 1) + level:02d}" for q in range(1, 7) for level in (1, 2)}
VALID_SCORES = (0, 1, "N/A")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def audit(runs_root: Path, pairing_manifest: Path, num_runs: int = 5, judge_repeats: int = 5) -> dict[str, object]:
    errors: list[str] = []
    central_rows = read_csv(pairing_manifest)
    if len(central_rows) != 12 * num_runs:
        errors.append(f"central pairing manifest: expected {12 * num_runs} rows, found {len(central_rows)}")
    central = {(int(r["oc_physical_run"]), r["task_id"]): r for r in central_rows}

    task_uqe_in_a: Counter[tuple[int, str]] = Counter()
    global_uqe_in_a_by_repeat: Counter[int] = Counter()
    actual_models: set[str] = set()
    requested_models: set[str] = set()
    questionnaire_hashes: set[str] = set()
    prompt_hashes: set[str] = set()
    system_prompt_hashes: set[str] = set()
    total_judge_requests = 0
    total_candidate_item_judgments = 0

    for run_id in range(1, num_runs + 1):
        run_root = runs_root / f"run{run_id}"
        private_manifest = run_root / "audit" / "blind_pair_manifest_PRIVATE.csv"
        config_path = run_root / "audit" / "run_config.json"
        response_root = run_root / "raw_judge_responses"
        if not private_manifest.is_file() or not config_path.is_file():
            errors.append(f"run{run_id}: missing manifest or run_config.json")
            continue

        manifest_rows = read_csv(private_manifest)
        manifest = {row["pair_id"]: row for row in manifest_rows}
        expected_jobs = 12 * judge_repeats
        total_judge_requests += len(manifest_rows)
        if len(manifest_rows) != expected_jobs:
            errors.append(f"run{run_id}: expected {expected_jobs} judge jobs, found {len(manifest_rows)}")
        if len(manifest) != len(manifest_rows):
            errors.append(f"run{run_id}: duplicate pair_id in private manifest")

        for repeat in range(1, judge_repeats + 1):
            repeat_rows = [r for r in manifest_rows if int(r["judge_round"]) == repeat]
            if len(repeat_rows) != 12:
                errors.append(f"run{run_id}/judge{repeat}: expected 12 tasks, found {len(repeat_rows)}")
                continue
            if {r["task_id"] for r in repeat_rows} != TASKS:
                errors.append(f"run{run_id}/judge{repeat}: task set incomplete or duplicated")
            uqe_a = sum(r["candidate_A_system"] == "UQE" for r in repeat_rows)
            if uqe_a != 6:
                errors.append(f"run{run_id}/judge{repeat}: expected 6 UQE-in-A, found {uqe_a}")
            global_uqe_in_a_by_repeat[repeat] += uqe_a

        for row in manifest_rows:
            task_id = row["task_id"]
            repeat = int(row["judge_round"])
            expected = central.get((run_id, task_id))
            if expected is None:
                errors.append(f"run{run_id}/{task_id}: absent from central pairing manifest")
                continue
            if str(int(row["uqe_run"])) != str(int(expected["uqe_source_run"])):
                errors.append(
                    f"run{run_id}/{task_id}/judge{repeat}: UQE source run {row['uqe_run']} != central {expected['uqe_source_run']}"
                )
            base_a = expected["candidate_A_system"]
            expected_a = base_a if repeat % 2 == 1 else ("OC" if base_a == "UQE" else "UQE")
            if row["candidate_A_system"] != expected_a:
                errors.append(
                    f"run{run_id}/{task_id}/judge{repeat}: A/B assignment {row['candidate_A_system']} != expected {expected_a}"
                )
            expected_pair_id = re.sub(r"__judge\d+$", f"__judge{repeat}", expected["pair_id"])
            if row["pair_id"] != expected_pair_id:
                errors.append(
                    f"run{run_id}/{task_id}/judge{repeat}: pair_id {row['pair_id']} != expected {expected_pair_id}"
                )
            if row["candidate_A_system"] == "UQE":
                task_uqe_in_a[(repeat, task_id)] += 1

        config = json.loads(config_path.read_text(encoding="utf-8"))
        requested_models.add(str(config.get("model_requested", "")))
        questionnaire_hashes.add(str(config.get("questionnaire_sha256", "")))
        prompt_hashes.add(str(config.get("prompts_sha256", "")))
        system_prompt_hashes.add(str(config.get("judge_system_prompt_sha256", "")))
        expected_config = {
            "temperature": 0.0,
            "random_seed": 20260812,
            "evidence_char_limit": 10000,
            "pair_count": expected_jobs,
            "base_pair_count": 12,
            "judge_repeats": judge_repeats,
            "uqe_run_filter": None,
            "mirror_positions": False,
            "scoring_set": "set2_binary_0_1",
            "extract_mode": "common_v3",
            "expected_uqe_runs": 5,
            "oc_physical_run": run_id,
            "timeout_seconds": 900.0,
        }
        for key, expected_value in expected_config.items():
            if config.get(key) != expected_value:
                errors.append(f"run{run_id}: {key}={config.get(key)!r}, expected {expected_value!r}")
        for name in ("questionnaire_sha256", "prompts_sha256", "judge_system_prompt_sha256"):
            value = str(config.get(name, ""))
            if not re.fullmatch(r"[0-9a-f]{64}", value):
                errors.append(f"run{run_id}: invalid or missing {name}")

        response_paths = sorted(response_root.glob("*.json")) if response_root.is_dir() else []
        if len(response_paths) != expected_jobs:
            errors.append(f"run{run_id}: expected {expected_jobs} response JSON files, found {len(response_paths)}")
        for path in response_paths:
            try:
                response = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"run{run_id}/{path.name}: invalid JSON: {exc}")
                continue
            pair_id = str(response.get("pair_id", ""))
            row = manifest.get(pair_id)
            if row is None:
                errors.append(f"run{run_id}/{path.name}: pair_id absent from private manifest")
                continue
            expected_digest = {"A": row["candidate_A_digest"], "B": row["candidate_B_digest"]}
            if response.get("evidence_digest") != expected_digest:
                errors.append(f"run{run_id}/{path.name}: evidence digest mismatch")
            fingerprint = str(response.get("request_fingerprint", ""))
            if not re.fullmatch(r"[0-9a-f]{64}", fingerprint):
                errors.append(f"run{run_id}/{path.name}: missing/invalid request_fingerprint")
            if int(response.get("judge_round", 0)) != int(row["judge_round"]):
                errors.append(f"run{run_id}/{path.name}: judge_round mismatch")
            actual_models.add(str(response.get("model", "")))
            scores = response.get("result", {}).get("scores")
            if not isinstance(scores, list) or len(scores) != 10:
                errors.append(f"run{run_id}/{path.name}: expected 10 score rows")
                continue
            item_ids = [str(item.get("item_id", "")) for item in scores]
            if len(set(item_ids)) != 10:
                errors.append(f"run{run_id}/{path.name}: duplicate questionnaire item ids")
            for item in scores:
                for label in ("A", "B"):
                    score = item.get(label, {}).get("score")
                    if score not in VALID_SCORES:
                        errors.append(f"run{run_id}/{path.name}/{item.get('item_id')}/{label}: invalid score {score!r}")
                    total_candidate_item_judgments += 1

    for repeat in range(1, judge_repeats + 1):
        for task_id in sorted(TASKS):
            if task_uqe_in_a[(repeat, task_id)] not in {2, 3}:
                errors.append(
                    f"judge{repeat}/{task_id}: expected UQE-in-A 2 or 3 times across five physical runs, "
                    f"found {task_uqe_in_a[(repeat, task_id)]}"
                )
        if global_uqe_in_a_by_repeat[repeat] != 30:
            errors.append(
                f"judge{repeat}: expected global UQE-in-A count 30, found {global_uqe_in_a_by_repeat[repeat]}"
            )

    if total_judge_requests != 60 * judge_repeats:
        errors.append(f"expected {60 * judge_repeats} judge requests, found {total_judge_requests}")
    if total_candidate_item_judgments != 1200 * judge_repeats:
        errors.append(
            f"expected {1200 * judge_repeats} candidate-item judgments, found {total_candidate_item_judgments}"
        )
    for label, values in (
        ("questionnaire_sha256", questionnaire_hashes),
        ("prompts_sha256", prompt_hashes),
        ("judge_system_prompt_sha256", system_prompt_hashes),
    ):
        cleaned = {v for v in values if v}
        if len(cleaned) != 1:
            errors.append(f"{label}: expected one protocol hash across all runs, found {sorted(cleaned)}")

    return {
        "status": "PASS" if not errors else "FAIL",
        "physical_runs": num_runs,
        "base_pairs": 60,
        "judge_repeats_per_base_pair": judge_repeats,
        "judge_requests": total_judge_requests,
        "candidate_item_judgments": total_candidate_item_judgments,
        "allowed_scores": [0, 1, "N/A"],
        "requested_models": sorted(model for model in requested_models if model),
        "actual_models": sorted(model for model in actual_models if model),
        "questionnaire_sha256": sorted(v for v in questionnaire_hashes if v),
        "prompts_sha256": sorted(v for v in prompt_hashes if v),
        "judge_system_prompt_sha256": sorted(v for v in system_prompt_hashes if v),
        "temperature": 0,
        "evidence_char_limit": 10000,
        "extract_mode": "common_v3",
        "design": "60 fixed base evidence pairs; each judged independently five times; odd repeats keep blocked A/B and even repeats swap A/B",
        "position_balance_per_oc_run_per_repeat": "6 UQE-in-A / 6 OC-in-A",
        "position_balance_global_per_repeat": "30 UQE-in-A / 30 OC-in-A",
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit repeated-judge UQE-best5 vs OC-5runs evaluation.")
    parser.add_argument("--runs-root", required=True, type=Path)
    parser.add_argument("--pairing-manifest", required=True, type=Path)
    parser.add_argument("--num-runs", type=int, default=5)
    parser.add_argument("--judge-repeats", type=int, default=5)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    result = audit(args.runs_root.resolve(), args.pairing_manifest.resolve(), args.num_runs, args.judge_repeats)
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
