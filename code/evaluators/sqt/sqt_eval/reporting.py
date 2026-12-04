from __future__ import annotations

import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any

from .questionnaire import TaskRubric


def _sample_sd(values: list[float]) -> float | None:
    return statistics.stdev(values) if len(values) > 1 else None


def flatten(responses: list[dict[str, Any]], rubrics: dict[str, TaskRubric]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for response in responses:
        lookup = {item.item_id: item for item in rubrics[response["task_id"]].items}
        judge_repeat = int(response.get("judge_repeat", 1))
        for score in response["result"]["scores"]:
            item = lookup[score["item_id"]]
            rows.append({
                "run_id": response["run_id"],
                "task_id": response["task_id"],
                "judge_repeat": judge_repeat,
                "item_id": score["item_id"],
                "dimension": item.dimension,
                "critical": item.critical,
                "criterion": item.question,
                "expected_evidence": item.evidence_hint,
                "score": score["score"],
                "reason": score.get("reason", ""),
                "evidence": " | ".join(str(value) for value in score.get("evidence", [])),
                "evidence_digest": response["evidence_digest"],
                "extra_digest": response["extra_digest"],
                "evidence_mode": response["evidence_mode"],
                "requested_model": response.get("requested_model", ""),
                "provider_model": response.get("provider_model", ""),
                "temperature": response.get("temperature"),
            })
    return rows


def judge_repeat_scores(details: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str, int], list[dict[str, Any]]] = defaultdict(list)
    for row in details:
        grouped[(str(row["run_id"]), str(row["task_id"]), int(row["judge_repeat"]))].append(row)
    output: list[dict[str, Any]] = []
    for (run_id, task_id, judge_repeat), rows in sorted(grouped.items()):
        applicable = [row for row in rows if row["score"] != "N/A"]
        passed = sum(row["score"] == 1 for row in applicable)
        denominator = len(applicable)
        output.append({
            "run_id": run_id,
            "task_id": task_id,
            "judge_repeat": judge_repeat,
            "passed": passed,
            "applicable": denominator,
            "binary_score": f"{passed}/{denominator}",
            "HCQS": 100 * passed / denominator if denominator else None,
            "FTC": 1 if denominator and passed == denominator else 0,
        })
    return output


def task_run_summary(repeat_scores: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in repeat_scores:
        grouped[(str(row["run_id"]), str(row["task_id"]))].append(row)
    output: list[dict[str, Any]] = []
    for (run_id, task_id), rows in sorted(grouped.items()):
        values = [float(row["HCQS"]) for row in rows if row["HCQS"] is not None]
        ftc = [float(row["FTC"]) for row in rows]
        passed = sum(int(row["passed"]) for row in rows)
        applicable = sum(int(row["applicable"]) for row in rows)
        output.append({
            "run_id": run_id,
            "task_id": task_id,
            "judge_repeats": len(rows),
            "HCQS_mean": statistics.mean(values) if values else None,
            "HCQS_sd": _sample_sd(values),
            "FTC_mean": statistics.mean(ftc) if ftc else None,
            "FTC_sd": _sample_sd(ftc),
            "FTC_passed_repeats": sum(int(v) for v in ftc),
            "FTC_total_repeats": len(ftc),
            "pooled_passed": passed,
            "pooled_applicable": applicable,
            "pooled_binary_score": f"{passed}/{applicable}",
        })
    return output


def task_summary(task_runs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in task_runs:
        grouped[str(row["task_id"])].append(row)
    output: list[dict[str, Any]] = []
    for task_id, rows in sorted(grouped.items()):
        means = [float(row["HCQS_mean"]) for row in rows if row["HCQS_mean"] is not None]
        judge_sds = [float(row["HCQS_sd"]) for row in rows if row["HCQS_sd"] is not None]
        ftc_means = [float(row["FTC_mean"]) for row in rows if row["FTC_mean"] is not None]
        output.append({
            "task_id": task_id,
            "physical_runs": len(rows),
            "HCQS_mean": statistics.mean(means) if means else None,
            "HCQS_between_run_sd": _sample_sd(means),
            "HCQS_mean_within_run_judge_sd": statistics.mean(judge_sds) if judge_sds else None,
            "FTC_mean": statistics.mean(ftc_means) if ftc_means else None,
        })
    return output


def judge_repeat_macro_scores(repeat_scores: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, int], list[dict[str, Any]]] = defaultdict(list)
    for row in repeat_scores:
        grouped[(str(row["run_id"]), int(row["judge_repeat"]))].append(row)
    output: list[dict[str, Any]] = []
    for (run_id, judge_repeat), rows in sorted(grouped.items()):
        hcqs = [float(row["HCQS"]) for row in rows if row["HCQS"] is not None]
        total_passed = sum(int(row["passed"]) for row in rows)
        total_applicable = sum(int(row["applicable"]) for row in rows)
        ftc = [int(row["FTC"]) for row in rows]
        output.append({
            "run_id": run_id,
            "judge_repeat": judge_repeat,
            "tasks": len(rows),
            "macro_HCQS": statistics.mean(hcqs) if hcqs else None,
            "pooled_item_pass_rate": total_passed / total_applicable if total_applicable else None,
            "FTC_rate": statistics.mean(ftc) if ftc else None,
            "FTC_passed": sum(ftc),
            "FTC_total": len(ftc),
        })
    return output



def global_judge_repeat_summary(macro_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Average physical runs within each judge repeat, then compare the 5 judge repeats.

    This keeps evaluator-repeat variability separate from physical-run variability.
    """
    grouped: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in macro_rows:
        grouped[int(row["judge_repeat"])].append(row)
    output: list[dict[str, Any]] = []
    for judge_repeat, rows in sorted(grouped.items()):
        macro = [float(row["macro_HCQS"]) for row in rows if row["macro_HCQS"] is not None]
        pooled = [float(row["pooled_item_pass_rate"]) for row in rows if row["pooled_item_pass_rate"] is not None]
        ftc = [float(row["FTC_rate"]) for row in rows if row["FTC_rate"] is not None]
        output.append({
            "judge_repeat": judge_repeat,
            "physical_runs": len(rows),
            "macro_HCQS": statistics.mean(macro) if macro else None,
            "pooled_item_pass_rate": statistics.mean(pooled) if pooled else None,
            "FTC_rate": statistics.mean(ftc) if ftc else None,
        })
    return output

def physical_run_summary(macro_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in macro_rows:
        grouped[str(row["run_id"])].append(row)
    output: list[dict[str, Any]] = []
    for run_id, rows in sorted(grouped.items()):
        macro = [float(row["macro_HCQS"]) for row in rows if row["macro_HCQS"] is not None]
        pooled = [float(row["pooled_item_pass_rate"]) for row in rows if row["pooled_item_pass_rate"] is not None]
        ftc = [float(row["FTC_rate"]) for row in rows if row["FTC_rate"] is not None]
        output.append({
            "run_id": run_id,
            "judge_repeats": len(rows),
            "macro_HCQS_mean": statistics.mean(macro) if macro else None,
            "macro_HCQS_sd": _sample_sd(macro),
            "pooled_item_pass_rate_mean": statistics.mean(pooled) if pooled else None,
            "pooled_item_pass_rate_sd": _sample_sd(pooled),
            "FTC_rate_mean": statistics.mean(ftc) if ftc else None,
            "FTC_rate_sd": _sample_sd(ftc),
        })
    return output


def grouped_pass_summary(details: list[dict[str, Any]], field: str) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in details:
        grouped[str(row[field])].append(row)
    output = []
    for label, rows in sorted(grouped.items()):
        applicable = [row for row in rows if row["score"] != "N/A"]
        passed = sum(row["score"] == 1 for row in applicable)
        output.append({field: label, "passed": passed, "applicable": len(applicable),
                       "binary_score": f"{passed}/{len(applicable)}",
                       "pass_rate": passed / len(applicable) if applicable else None})
    return output


def summarize(task_runs: list[dict[str, Any]], macro_rows: list[dict[str, Any]], details: list[dict[str, Any]], responses: list[dict[str, Any]]) -> dict[str, Any]:
    physical = physical_run_summary(macro_rows)
    global_repeats = global_judge_repeat_summary(macro_rows)
    all_macro = [float(row["macro_HCQS"]) for row in global_repeats if row["macro_HCQS"] is not None]
    all_pooled = [float(row["pooled_item_pass_rate"]) for row in global_repeats if row["pooled_item_pass_rate"] is not None]
    all_ftc = [float(row["FTC_rate"]) for row in global_repeats if row["FTC_rate"] is not None]
    run_means = [float(row["macro_HCQS_mean"]) for row in physical if row["macro_HCQS_mean"] is not None]
    within_sds = [float(row["macro_HCQS_sd"]) for row in physical if row["macro_HCQS_sd"] is not None]
    usage = [response.get("usage", {}) for response in responses]
    reasoning_tokens = sum(int(row.get("completion_tokens_details", {}).get("reasoning_tokens", 0) or 0) for row in usage)
    completion_tokens = sum(int(row.get("completion_tokens", 0) or 0) for row in usage)
    models = sorted({str(response.get("requested_model", "")) for response in responses})
    repeats = sorted({int(response.get("judge_repeat", 1)) for response in responses})
    tasks = sorted({str(row["task_id"]) for row in task_runs})
    return {
        "protocol": "SQT selected-task binary completion questionnaire with repeated LLM judging",
        "evidence_mode": "with_extrac_sqt",
        "score_domain": [0, 1, "N/A"],
        "evaluated_tasks": tasks,
        "physical_runs": len({str(row["run_id"]) for row in task_runs}),
        "judge_repeats": len(repeats),
        "llm_requests": len(responses),
        "task_run_units": len(task_runs),
        "candidate_item_judgments": len(details),
        "requested_models": models,
        "macro_HCQS_mean": statistics.mean(all_macro) if all_macro else None,
        "macro_HCQS_sd": _sample_sd(all_macro),
        "mean_within_physical_run_judge_sd": statistics.mean(within_sds) if within_sds else None,
        "between_physical_run_sd_of_macro_means": _sample_sd(run_means),
        "pooled_item_pass_rate_mean": statistics.mean(all_pooled) if all_pooled else None,
        "pooled_item_pass_rate_sd": _sample_sd(all_pooled),
        "FTC_rate_mean": statistics.mean(all_ftc) if all_ftc else None,
        "FTC_rate_sd": _sample_sd(all_ftc),
        "api_usage": {
            "prompt_tokens": sum(int(row.get("prompt_tokens", 0) or 0) for row in usage),
            "completion_tokens": completion_tokens,
            "reasoning_tokens": reasoning_tokens,
            "visible_completion_tokens": completion_tokens - reasoning_tokens,
            "total_tokens": sum(int(row.get("total_tokens", 0) or 0) for row in usage),
        },
    }


def api_usage_rows(responses: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows=[]
    for response in sorted(responses, key=lambda row: (str(row["run_id"]), row["task_id"], int(row.get("judge_repeat",1)))):
        usage=response.get("usage",{})
        completion=int(usage.get("completion_tokens",0) or 0)
        reasoning=int(usage.get("completion_tokens_details",{}).get("reasoning_tokens",0) or 0)
        rows.append({"run_id":response["run_id"],"task_id":response["task_id"],"judge_repeat":int(response.get("judge_repeat",1)),
                     "requested_model":response.get("requested_model",""),"provider_model":response.get("provider_model",""),
                     "temperature_requested":response.get("temperature"),"reasoning_effort":response.get("reasoning_effort",""),
                     "prompt_tokens":int(usage.get("prompt_tokens",0) or 0),"completion_tokens":completion,
                     "reasoning_tokens":reasoning,"visible_completion_tokens":completion-reasoning,
                     "total_tokens":int(usage.get("total_tokens",0) or 0),"response_id":response.get("response_id","")})
    return rows


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows: return
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer=csv.DictWriter(handle, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)


def write_summary_markdown(path: Path, summary: dict[str, Any], task_runs: list[dict[str, Any]]) -> None:
    macro_mean=summary["macro_HCQS_mean"]
    macro_sd=summary["macro_HCQS_sd"]
    lines=["# SQT LLM 完成度评分结果", "",
           f"- 评估任务：{', '.join(summary['evaluated_tasks'])}",
           f"- LLM 裁判重复：{summary['judge_repeats']} 次；同一 evidence/prompt 独立请求。",
           f"- 请求模型：{', '.join(summary['requested_models'])}",
           f"- 宏平均 HCQS（judge-repeat mean ± sample SD）：{macro_mean:.2f} ± {macro_sd:.2f}",
           f"- Pooled item pass rate（5 次均值 ± SD）：{100*summary['pooled_item_pass_rate_mean']:.2f}% ± {100*summary['pooled_item_pass_rate_sd']:.2f}%",
           f"- FTC rate（5 次均值 ± SD）：{100*summary['FTC_rate_mean']:.2f}% ± {100*summary['FTC_rate_sd']:.2f}%", "",
           "## 分题结果（每个 physical run 内对 5 次 judge 重复取均值/样本 SD）", "",
           "| run | task | HCQS mean | HCQS SD | FTC mean |", "|---|---|---:|---:|---:|"]
    for row in task_runs:
        sd="" if row["HCQS_sd"] is None else f"{float(row['HCQS_sd']):.2f}"
        lines.append(f"| {row['run_id']} | {row['task_id']} | {float(row['HCQS_mean']):.2f} | {sd} | {float(row['FTC_mean']):.3f} |")
    path.write_text("\n".join(lines)+"\n",encoding="utf-8")


def write_all_reports(output: Path, responses: list[dict[str, Any]], rubrics: dict[str, TaskRubric]) -> dict[str, Any]:
    details=flatten(responses,rubrics)
    repeat_scores=judge_repeat_scores(details)
    task_runs=task_run_summary(repeat_scores)
    tasks=task_summary(task_runs)
    macro_rows=judge_repeat_macro_scores(repeat_scores)
    global_repeats=global_judge_repeat_summary(macro_rows)
    physical=physical_run_summary(macro_rows)
    dimensions=grouped_pass_summary(details,"dimension")
    items=grouped_pass_summary(details,"item_id")
    failed=[row for row in details if row["score"]==0]
    summary=summarize(task_runs,macro_rows,details,responses)
    write_csv(output/"score_details.csv",details)
    write_csv(output/"judge_repeat_scores.csv",repeat_scores)
    write_csv(output/"task_run_scores.csv",task_runs)
    write_csv(output/"task_summary.csv",tasks)
    write_csv(output/"judge_repeat_macro_scores.csv",macro_rows)
    write_csv(output/"global_judge_repeat_summary.csv",global_repeats)
    write_csv(output/"physical_run_summary.csv",physical)
    write_csv(output/"dimension_summary.csv",dimensions)
    write_csv(output/"item_summary.csv",items)
    write_csv(output/"failed_items.csv",failed)
    write_csv(output/"api_usage_by_task.csv",api_usage_rows(responses))
    write_csv(output/"paper_results_table.csv", [{
        "system":"ORCACLAW","physical_runs":summary["physical_runs"],"evaluated_tasks":len(summary["evaluated_tasks"]),
        "judge_repeats":summary["judge_repeats"],"requested_model":";".join(summary["requested_models"]),
        "macro_HCQS_mean":summary["macro_HCQS_mean"],"macro_HCQS_sd":summary["macro_HCQS_sd"],
        "pooled_item_pass_rate_mean":summary["pooled_item_pass_rate_mean"],"pooled_item_pass_rate_sd":summary["pooled_item_pass_rate_sd"],
        "FTC_rate_mean":summary["FTC_rate_mean"],"FTC_rate_sd":summary["FTC_rate_sd"],
    }])
    (output/"summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    write_summary_markdown(output/"summary.md",summary,task_runs)
    return summary
