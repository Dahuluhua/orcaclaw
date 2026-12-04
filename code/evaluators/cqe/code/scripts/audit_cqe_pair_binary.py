from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

VALID = (0, 1)
SYSTEMS = ("CQEEI", "ORCACLAW")
TASK_IDS = ("CQE01", "CQE02", "CQE03", "CQE04", "CQE05", "CQE06", "CQE07", "CQE08", "CQE09", "CQE10", "CQE11", "CQE12", "CQE13", "CQE14", "CQE15")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def read_evidence_metadata(path: Path) -> dict:
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) < 4 or lines[0] != "---" or lines[2] != "---":
        raise ValueError(f"Malformed evidence bundle: {path}")
    return json.loads(lines[1])


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit paired CQEEI vs ORCACLAW CQE evaluation.")
    ap.add_argument("--output", required=True, type=Path)
    ap.add_argument("--report", type=Path)
    ap.add_argument("--require-runs", type=int, default=5)
    args = ap.parse_args()

    root = args.output.resolve()
    errors: list[str] = []
    cfg = json.loads((root / "run_config.json").read_text(encoding="utf-8"))
    jobs = int(cfg["jobs"])
    items_per = int(cfg.get("items_per_task", 10))
    expected_candidate_items = jobs * items_per * 2
    if items_per != 10:
        errors.append(f"CQE 15x10 protocol requires 10 items_per_task, found {items_per}")

    if cfg.get("evaluation_mode") != "paired_independent_binary_v1":
        errors.append("wrong evaluation_mode")
    if cfg.get("score_domain") != [0, 1]:
        errors.append(f"unexpected score domain {cfg.get('score_domain')}")
    if cfg.get("scoring_mode") != f"unweighted_{items_per}_item_binary_per_candidate":
        errors.append("wrong scoring_mode")
    if cfg.get("native_weights_applied") is not False:
        errors.append("native weights must not be applied")
    if cfg.get("evidence_mode") != "paired_common_extrac_cqe":
        errors.append("wrong evidence_mode")
    if float(cfg.get("temperature", -1)) != 0.0:
        errors.append("temperature must be 0")
    if cfg.get("reasoning_effort") != "provider_default":
        errors.append("reasoning_effort must be provider_default")
    if len(cfg.get("runs", [])) != args.require_runs:
        errors.append(f"expected {args.require_runs} runs, found {len(cfg.get('runs', []))}")

    private_path = root / "audit" / "pair_manifest_PRIVATE.csv"
    public_path = root / "audit" / "pair_manifest_PUBLIC.csv"
    if not private_path.is_file() or not public_path.is_file():
        errors.append("missing pair audit manifest(s)")
        private_rows = []
    else:
        private_rows = read_csv(private_path)
    if len(private_rows) != jobs:
        errors.append(f"expected {jobs} pair manifest rows, found {len(private_rows)}")

    # Position balance follows the deterministic blocked pairing manifest; allow floor/ceil splits.
    if private_rows:
        cqeei_a = sum(row.get("candidate_A_system") == "CQEEI" for row in private_rows)
        if cqeei_a not in {jobs // 2, jobs // 2 + 1}:
            errors.append(f"unexpected global A/B balance: CQEEI-in-A={cqeei_a}/{jobs}")
        for run_id in cfg.get("runs", []):
            subset = [row for row in private_rows if str(row.get("run_id")) == str(run_id)]
            count = sum(row.get("candidate_A_system") == "CQEEI" for row in subset)
            if len(subset) != len(TASK_IDS) or count not in {7, 8}:
                errors.append(f"run{run_id}: expected 15 pairs with 7/8 CQEEI-in-A, found pairs={len(subset)} A={count}")
        for task_id in TASK_IDS:
            subset = [row for row in private_rows if row.get("task_id") == task_id]
            count = sum(row.get("candidate_A_system") == "CQEEI" for row in subset)
            allowed = {args.require_runs // 2, (args.require_runs + 1) // 2}
            if len(subset) != args.require_runs or count not in allowed:
                errors.append(
                    f"{task_id}: expected {args.require_runs} pairs with floor/ceil A/B balance, "
                    f"found pairs={len(subset)} A={count}"
                )

    manifest = {row.get("pair_id", ""): row for row in private_rows}
    respdir = root / "raw_judge_responses"
    responses = list(respdir.glob("*.json")) if respdir.is_dir() else []
    if len(responses) != jobs:
        errors.append(f"expected {jobs} responses, found {len(responses)}")

    count = 0
    providers: set[str] = set()
    for path in responses:
        response = json.loads(path.read_text(encoding="utf-8"))
        pair_id = str(response.get("pair_id", ""))
        row = manifest.get(pair_id)
        if row is None:
            errors.append(f"{path.name}: pair absent from private manifest")
            continue
        task_id = str(response.get("task_id", ""))
        run_id = str(response.get("run_id", ""))
        scores = response.get("result", {}).get("scores", [])
        expected_ids = {f"{task_id}_{i:02d}" for i in range(1, items_per + 1)}
        found = {str(item.get("item_id")) for item in scores if isinstance(item, dict)}
        if len(scores) != items_per:
            errors.append(f"{path.name}: expected {items_per} score rows")
        if found != expected_ids:
            errors.append(f"{path.name}: item IDs mismatch")
        for item in scores:
            for side in ("A", "B"):
                side_row = item.get(side, {}) if isinstance(item, dict) else {}
                score = side_row.get("score")
                count += 1
                if isinstance(score, bool) or score not in VALID:
                    errors.append(f"{path.name}/{item.get('item_id')}/{side}: invalid score {score!r}")

        for field, expected in [
            ("questionnaire_digest", cfg.get("questionnaire_digest")),
            ("prompt_digest", cfg.get("prompt_digest")),
            ("metadata_digest", cfg.get("metadata_digest")),
            ("judge_config_digest", cfg.get("judge_config_digest")),
            ("pairing_manifest_digest", cfg.get("pairing_manifest_digest")),
            ("requested_model", cfg.get("model")),
            ("temperature", 0.0),
            ("reasoning_effort", "provider_default"),
        ]:
            if response.get(field) != expected:
                errors.append(f"{path.name}: {field} mismatch")
        if response.get("candidate_A_system") != row.get("candidate_A_system"):
            errors.append(f"{path.name}: candidate_A_system mismatch")
        if response.get("candidate_B_system") != row.get("candidate_B_system"):
            errors.append(f"{path.name}: candidate_B_system mismatch")
        providers.add(str(response.get("provider_model", "")))

        for side in ("A", "B"):
            system = response.get(f"candidate_{side}_system")
            evidence_path = root / "evidence" / str(system) / f"run{run_id}" / f"{task_id}.md"
            if not evidence_path.is_file():
                errors.append(f"{path.name}: missing evidence {evidence_path}")
                continue
            try:
                meta = read_evidence_metadata(evidence_path)
            except Exception as exc:
                errors.append(str(exc))
                continue
            body = str(meta.get("text", ""))
            digest = hashlib.sha256(body.encode()).hexdigest()
            if digest != response.get(f"candidate_{side}_digest") or digest != meta.get("digest"):
                errors.append(f"{path.name}: candidate {side} evidence digest mismatch")
            if meta.get("extra_digest") != response.get(f"candidate_{side}_extra_digest"):
                errors.append(f"{path.name}: candidate {side} extrac_CQE digest mismatch")

    if count != expected_candidate_items:
        errors.append(f"expected {expected_candidate_items} candidate-item judgments, found {count}")

    legacy_reports = [
        "score_details.csv", "task_run_scores.csv", "task_summary.csv", "run_summary.csv",
        "dimension_summary.csv", "item_summary.csv", "failed_items.csv", "historical_source_token_usage.csv",
        "paper_results_table.csv", "summary.json", "summary.md",
    ]
    for system in SYSTEMS:
        system_root = root / "systems" / system
        for name in legacy_reports:
            if not (system_root / name).is_file():
                errors.append(f"missing {system} report: {name}")
        for name in ["task_run_scores.csv", "task_summary.csv", "run_summary.csv", "paper_results_table.csv"]:
            report_path = system_root / name
            if report_path.is_file():
                with report_path.open(encoding="utf-8-sig", newline="") as handle:
                    fields = next(csv.reader(handle), [])
                forbidden = [field for field in fields if "weight" in field.lower() or "native_" in field.lower()]
                if forbidden:
                    errors.append(f"{system}/{name}: weighted fields are forbidden: {forbidden}")

    for name in [
        "paired_score_details.csv", "historical_source_token_usage.csv", "pair_task_comparison.csv",
        "pair_run_comparison.csv", "pair_overall_summary.csv", "pair_summary.json", "pair_results.md",
    ]:
        if not (root / name).is_file():
            errors.append(f"missing paired report: {name}")

    result = {
        "status": "PASS" if not errors else "FAIL",
        "systems": list(SYSTEMS),
        "physical_runs": len(cfg.get("runs", [])),
        "historical_source_evaluation_units": jobs,
        "candidate_item_judgments": count,
        "allowed_scores": [0, 1],
        "scoring_mode": f"unweighted_{items_per}_item_binary_per_candidate",
        "native_weights_applied": False,
        "evidence_mode": "paired_common_extrac_cqe",
        "model_requested": cfg.get("model"),
        "provider_models_returned": sorted(providers),
        "temperature": cfg.get("temperature"),
        "reasoning_effort": cfg.get("reasoning_effort"),
        "evidence_char_limit": cfg.get("evidence_char_limit"),
        "position_balance_global": (
            f"CQEEI-in-A={sum(row.get('candidate_A_system') == 'CQEEI' for row in private_rows)} / "
            f"ORCACLAW-in-A={sum(row.get('candidate_A_system') == 'ORCACLAW' for row in private_rows)}"
            if private_rows else "unavailable"
        ),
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
