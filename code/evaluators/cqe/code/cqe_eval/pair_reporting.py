from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from .questionnaire import TaskRubric
from .reporting import write_all_reports, write_csv

SYSTEMS = ("CQEEI", "ORCACLAW")


def split_pair_responses(responses: list[dict[str, Any]], system: str) -> list[dict[str, Any]]:
    output: list[dict[str, Any]] = []
    for response in responses:
        if response["candidate_A_system"] == system:
            side = "A"
            digest = response["candidate_A_digest"]
            extra_digest = response["candidate_A_extra_digest"]
            evidence_mode = response["candidate_A_evidence_mode"]
            summary = response["result"].get("candidate_A_summary", "")
        elif response["candidate_B_system"] == system:
            side = "B"
            digest = response["candidate_B_digest"]
            extra_digest = response["candidate_B_extra_digest"]
            evidence_mode = response["candidate_B_evidence_mode"]
            summary = response["result"].get("candidate_B_summary", "")
        else:
            raise RuntimeError(f"Pair {response['pair_id']} does not contain system {system}")

        scores = []
        for row in response["result"]["scores"]:
            side_row = row[side]
            scores.append(
                {
                    "item_id": row["item_id"],
                    "score": int(side_row["score"]),
                    "reason": side_row.get("reason", ""),
                    "evidence": side_row.get("evidence", []),
                }
            )

        output.append(
            {
                "job_id": f"{response['task_id']}__run{response['run_id']}",
                "system_label": system,
                "task_id": response["task_id"],
                "run_id": str(response["run_id"]),
                "evidence_digest": digest,
                "extra_digest": extra_digest,
                "evidence_mode": evidence_mode,
                "questionnaire_digest": response["questionnaire_digest"],
                "prompt_digest": response["prompt_digest"],
                "metadata_digest": response["metadata_digest"],
                "historical_source_judge_config_digest": (response.get("historical_source") or {}).get("original_judge_config_digest", ""),
                "requested_model": response.get("requested_model", ""),
                "provider_model": response.get("provider_model", ""),
                "temperature": response.get("temperature"),
                "reasoning_effort": response.get("reasoning_effort", ""),
                "max_completion_tokens": response.get("max_completion_tokens"),
                "response_id": response.get("response_id"),
                # This is historical source metadata. The offline reporter makes no API call.
                "usage": response.get("usage", {}),
                "result": {
                    "task_id": response["task_id"],
                    "run_id": str(response["run_id"]),
                    "scores": scores,
                    "summary": summary,
                },
            }
        )
    return output


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def paired_details(responses: list[dict[str, Any]], rubrics: dict[str, TaskRubric]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for response in responses:
        rubric = rubrics[response["task_id"]]
        by_id = {item.item_id: item for item in rubric.items}
        for score_row in response["result"]["scores"]:
            item = by_id[score_row["item_id"]]
            for side in ("A", "B"):
                system = response[f"candidate_{side}_system"]
                side_row = score_row[side]
                rows.append(
                    {
                        "pair_id": response["pair_id"],
                        "run_id": str(response["run_id"]),
                        "task_id": response["task_id"],
                        "candidate_position": side,
                        "system": system,
                        "item_id": item.item_id,
                        "dimension": item.dimension,
                        "critical": item.critical,
                        "score": int(side_row["score"]),
                        "reason": side_row.get("reason", ""),
                        "evidence": " | ".join(str(x) for x in side_row.get("evidence", [])[:2]),
                        "evidence_digest": response[f"candidate_{side}_digest"],
                        "extra_digest": response[f"candidate_{side}_extra_digest"],
                        "requested_model": response.get("requested_model", ""),
                        "provider_model": response.get("provider_model", ""),
                    }
                )
    return rows


def historical_source_token_usage_rows(responses: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for response in sorted(responses, key=lambda r: (str(r["run_id"]), r["task_id"])):
        usage = response.get("usage", {}) or {}
        completion = int(usage.get("completion_tokens", 0) or 0)
        reasoning = int((usage.get("completion_tokens_details", {}) or {}).get("reasoning_tokens", 0) or 0)
        rows.append(
            {
                "pair_id": response["pair_id"],
                "run_id": response["run_id"],
                "task_id": response["task_id"],
                "candidate_A_system": response["candidate_A_system"],
                "candidate_B_system": response["candidate_B_system"],
                "requested_model": response.get("requested_model", ""),
                "provider_model": response.get("provider_model", ""),
                "prompt_tokens": int(usage.get("prompt_tokens", 0) or 0),
                "completion_tokens": completion,
                "reasoning_tokens": reasoning,
                "visible_completion_tokens": completion - reasoning,
                "total_tokens": int(usage.get("total_tokens", 0) or 0),
                "response_id": response.get("response_id", ""),
                "record_type": "historical_source_evaluation_unit",
            }
        )
    return rows


def write_pair_reports(
    output: Path,
    responses: list[dict[str, Any]],
    rubrics: dict[str, TaskRubric],
    metadata: dict[str, Any],
) -> dict[str, Any]:
    summaries: dict[str, dict[str, Any]] = {}
    for system in SYSTEMS:
        single = split_pair_responses(responses, system)
        system_root = output / "systems" / system
        system_root.mkdir(parents=True, exist_ok=True)
        summaries[system] = write_all_reports(system_root, single, rubrics, metadata)

    details = paired_details(responses, rubrics)
    write_csv(output / "paired_score_details.csv", details)
    write_csv(output / "historical_source_token_usage.csv", historical_source_token_usage_rows(responses))

    task_tables = {system: {r["task_id"]: r for r in read_csv(output / "systems" / system / "task_summary.csv")} for system in SYSTEMS}
    task_comparison = []
    for task_id in sorted(task_tables["CQEEI"]):
        ei = task_tables["CQEEI"][task_id]
        oc = task_tables["ORCACLAW"][task_id]
        ei_mean = float(ei["QBQS_mean"])
        oc_mean = float(oc["QBQS_mean"])
        task_comparison.append(
            {
                "task_id": task_id,
                "CQEEI_QBQS_mean": ei_mean,
                "CQEEI_QBQS_sd": ei["QBQS_sd"],
                "CQEEI_binary_score": ei["binary_score"],
                "ORCACLAW_QBQS_mean": oc_mean,
                "ORCACLAW_QBQS_sd": oc["QBQS_sd"],
                "ORCACLAW_binary_score": oc["binary_score"],
                "ORCACLAW_minus_CQEEI_pp": oc_mean - ei_mean,
            }
        )
    write_csv(output / "pair_task_comparison.csv", task_comparison)

    run_tables = {system: {r["run_id"]: r for r in read_csv(output / "systems" / system / "run_summary.csv")} for system in SYSTEMS}
    run_comparison = []
    for run_id in sorted(run_tables["CQEEI"], key=lambda x: int(x) if str(x).isdigit() else str(x)):
        ei = run_tables["CQEEI"][run_id]
        oc = run_tables["ORCACLAW"][run_id]
        ei_macro = float(ei["macro_QBQS"])
        oc_macro = float(oc["macro_QBQS"])
        run_comparison.append(
            {
                "run_id": run_id,
                "CQEEI_macro_QBQS": ei_macro,
                "ORCACLAW_macro_QBQS": oc_macro,
                "ORCACLAW_minus_CQEEI_pp": oc_macro - ei_macro,
            }
        )
    write_csv(output / "pair_run_comparison.csv", run_comparison)

    overall = []
    for system in SYSTEMS:
        s = summaries[system]
        overall.append(
            {
                "system": system,
                "physical_runs": s["physical_runs"],
                "macro_QBQS_mean": s["macro_QBQS_mean"],
                "macro_QBQS_sd": s["macro_QBQS_sd"],
                "pooled_binary_score": s["pooled_binary_score"],
                "pooled_item_pass_rate": s["pooled_item_pass_rate"],
                "FTC": f"{s['full_task_completion_numerator']}/{s['full_task_completion_denominator']}",
                "critical_valid": f"{s['critical_valid_numerator']}/{s['critical_valid_denominator']}",
            }
        )
    overall.append(
        {
            "system": "ORCACLAW - CQEEI",
            "physical_runs": "",
            "macro_QBQS_mean": float(summaries["ORCACLAW"]["macro_QBQS_mean"]) - float(summaries["CQEEI"]["macro_QBQS_mean"]),
            "macro_QBQS_sd": "",
            "pooled_binary_score": "",
            "pooled_item_pass_rate": float(summaries["ORCACLAW"]["pooled_item_pass_rate"]) - float(summaries["CQEEI"]["pooled_item_pass_rate"]),
            "FTC": "",
            "critical_valid": "",
        }
    )
    write_csv(output / "pair_overall_summary.csv", overall)

    items_per_task = len(next(iter(rubrics.values())).items)
    lines = [
        "# CQE paired A/B evaluation: CQEEI vs ORCACLAW",
        "",
        f"Both candidates are shown in the same LLM request and scored independently with the frozen CQE {items_per_task}-item strict binary rubric.",
        "00, 01, 10, and 11 outcomes are all permitted; candidates are not ranked and no winner is forced.",
        "",
        "| System | Macro QBQS mean | SD across 5 runs | Pooled binary | FTC | Critical-valid |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in overall[:2]:
        sd_value = row["macro_QBQS_sd"]
        sd_text = "" if sd_value in (None, "") else f"{float(sd_value):.2f}"
        lines.append(
            f"| {row['system']} | {float(row['macro_QBQS_mean']):.2f} | {sd_text} | "
            f"{row['pooled_binary_score']} | {row['FTC']} | {row['critical_valid']} |"
        )
    lines.extend([
        "",
        f"Overall macro difference (ORCACLAW - CQEEI): {float(overall[2]['macro_QBQS_mean']):+.2f} percentage points.",
        "",
        "## Per-task comparison",
        "",
        "| Task | CQEEI mean ± SD | ORCACLAW mean ± SD | OC-EI (pp) |",
        "|---|---:|---:|---:|",
    ])
    for row in task_comparison:
        ei_sd = row["CQEEI_QBQS_sd"]
        oc_sd = row["ORCACLAW_QBQS_sd"]
        ei_text = "" if ei_sd in (None, "") else f" ± {float(ei_sd):.2f}"
        oc_text = "" if oc_sd in (None, "") else f" ± {float(oc_sd):.2f}"
        lines.append(
            f"| {row['task_id']} | {float(row['CQEEI_QBQS_mean']):.2f}{ei_text} | "
            f"{float(row['ORCACLAW_QBQS_mean']):.2f}{oc_text} | {float(row['ORCACLAW_minus_CQEEI_pp']):+.2f} |"
        )
    lines.extend([
        "",
        "## Protocol notes",
        "",
        "- Both CQEEI and ORCACLAW were processed by the same common extrac_CQE wrapper before judging.",
        "- The 15 × 10 questionnaire, benchmark task prompts, and strict 0/1 semantics are used for offline reporting.",
        "- The 75 paired records are pre-existing historical evaluation units; this report did not issue API requests.",
        "- The two systems are evaluated independently inside each shared request; this is not preference ranking.",
    ])
    (output / "pair_results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    combined_summary = {
        "protocol": "CQE 15x10 paired strict binary offline reporting",
        "physical_runs": summaries["CQEEI"]["physical_runs"],
        "historical_source_evaluation_units": len(responses),
        "items_per_task": items_per_task,
        "candidate_item_judgments": len(details),
        "systems": summaries,
        "macro_difference_ORCACLAW_minus_CQEEI": overall[2]["macro_QBQS_mean"],
    }
    (output / "pair_summary.json").write_text(json.dumps(combined_summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return combined_summary
