from __future__ import annotations

import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any

from .questionnaire import TaskRubric


DIMS = ("P", "G", "I", "A")


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = fields or (list(rows[0]) if rows else [])
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        if not fieldnames:
            return
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def flatten(responses: list[dict[str, Any]], rubrics: dict[str, TaskRubric]) -> list[dict[str, Any]]:
    output = []
    for response in responses:
        rubric = rubrics[response["task_id"]]
        by_id = {item.item_id: item for item in rubric.items}
        for row in response["result"]["scores"]:
            item = by_id[row["item_id"]]
            output.append(
                {
                    "system": response.get("system_label", "system"),
                    "run_id": str(response["run_id"]),
                    "task_id": response["task_id"],
                    "item_id": item.item_id,
                    "dimension": item.dimension,
                    "critical": item.critical,
                    "score": int(row["score"]),
                    "reason": row.get("reason", ""),
                    "evidence": " | ".join(str(value) for value in row.get("evidence", [])[:2]),
                    "evidence_digest": response.get("evidence_digest", ""),
                    "extra_digest": response.get("extra_digest", ""),
                    "requested_model": response.get("requested_model", ""),
                    "provider_model": response.get("provider_model", ""),
                    "temperature": response.get("temperature"),
                }
            )
    return output


def aggregate_task_runs(details: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in details:
        grouped[(row["run_id"], row["task_id"])].append(row)
    output = []
    for (run_id, task_id), rows in sorted(grouped.items()):
        passed = sum(row["score"] for row in rows)
        total = len(rows)
        critical = [row for row in rows if row["critical"]]
        critical_valid = all(row["score"] == 1 for row in critical)
        result: dict[str, Any] = {
            "system": rows[0]["system"],
            "run_id": run_id,
            "task_id": task_id,
            "passed": passed,
            "total": total,
            "binary_score": f"{passed}/{total}",
            "QBQS": 100.0 * passed / total if total else None,
            "FTC": int(passed == total),
            "critical_valid": int(critical_valid),
            "scientifically_invalid": int(not critical_valid),
        }
        for dimension in DIMS:
            values = [row["score"] for row in rows if row["dimension"] == dimension]
            dim_passed = sum(values)
            dim_total = len(values)
            result[f"{dimension}_passed"] = dim_passed
            result[f"{dimension}_total"] = dim_total
            result[f"{dimension}_binary_score"] = f"{dim_passed}/{dim_total}"
            result[f"{dimension}_pass_rate"] = dim_passed / dim_total if dim_total else None
        output.append(result)
    return output


def _mean_sd(values: list[float]) -> tuple[float | None, float | None]:
    if not values:
        return None, None
    return statistics.mean(values), statistics.stdev(values) if len(values) > 1 else None


def task_summary(task_runs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in task_runs:
        grouped[row["task_id"]].append(row)
    output = []
    for task_id, rows in sorted(grouped.items()):
        mean, sd = _mean_sd([float(row["QBQS"]) for row in rows])
        result: dict[str, Any] = {
            "system": rows[0]["system"],
            "task_id": task_id,
            "physical_runs": len(rows),
            "passed_items": sum(row["passed"] for row in rows),
            "total_items": sum(row["total"] for row in rows),
            "binary_score": f"{sum(row['passed'] for row in rows)}/{sum(row['total'] for row in rows)}",
            "QBQS_mean": mean,
            "QBQS_sd": sd,
            "FTC_passed": sum(row["FTC"] for row in rows),
            "FTC_total": len(rows),
            "critical_valid_passed": sum(row["critical_valid"] for row in rows),
            "critical_valid_total": len(rows),
        }
        for dimension in DIMS:
            passed = sum(int(row[f"{dimension}_passed"]) for row in rows)
            total = sum(int(row[f"{dimension}_total"]) for row in rows)
            result[f"{dimension}_binary_score"] = f"{passed}/{total}"
            result[f"{dimension}_pass_rate"] = passed / total if total else None
        output.append(result)
    return output


def run_summary(task_runs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in task_runs:
        grouped[row["run_id"]].append(row)
    output = []
    for run_id, rows in sorted(grouped.items(), key=lambda item: str(item[0])):
        passed = sum(int(row["passed"]) for row in rows)
        total = sum(int(row["total"]) for row in rows)
        result: dict[str, Any] = {
            "system": rows[0]["system"],
            "run_id": run_id,
            "tasks": len(rows),
            "passed_items": passed,
            "total_items": total,
            "binary_score": f"{passed}/{total}",
            "macro_QBQS": statistics.mean(float(row["QBQS"]) for row in rows),
            "FTC_passed": sum(row["FTC"] for row in rows),
            "FTC_total": len(rows),
            "critical_valid_passed": sum(row["critical_valid"] for row in rows),
            "critical_valid_total": len(rows),
        }
        for dimension in DIMS:
            dim_passed = sum(int(row[f"{dimension}_passed"]) for row in rows)
            dim_total = sum(int(row[f"{dimension}_total"]) for row in rows)
            result[f"{dimension}_binary_score"] = f"{dim_passed}/{dim_total}"
            result[f"{dimension}_pass_rate"] = dim_passed / dim_total if dim_total else None
        output.append(result)
    return output


def grouped_pass(details: list[dict[str, Any]], field: str) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in details:
        grouped[str(row[field])].append(row)
    output = []
    for label, rows in sorted(grouped.items()):
        passed = sum(row["score"] for row in rows)
        output.append(
            {
                field: label,
                "passed": passed,
                "total": len(rows),
                "binary_score": f"{passed}/{len(rows)}",
                "pass_rate": passed / len(rows) if rows else None,
                "percentage": 100.0 * passed / len(rows) if rows else None,
            }
        )
    return output


def summarize(
    task_runs: list[dict[str, Any]],
    details: list[dict[str, Any]],
    responses: list[dict[str, Any]],
) -> dict[str, Any]:
    runs = run_summary(task_runs)
    macro_mean, macro_sd = _mean_sd([float(row["macro_QBQS"]) for row in runs])
    passed = sum(row["score"] for row in details)
    usage = [row.get("usage", {}) for row in responses]
    completion = sum(int(row.get("completion_tokens", 0) or 0) for row in usage)
    reasoning = sum(int(row.get("completion_tokens_details", {}).get("reasoning_tokens", 0) or 0) for row in usage)
    dimensions = {}
    dimension_sd = {}
    dimension_counts = {}
    for dimension in DIMS:
        rows = [row for row in details if row["dimension"] == dimension]
        dim_passed = sum(row["score"] for row in rows)
        dimensions[dimension] = dim_passed / len(rows) if rows else None
        dimension_counts[dimension] = f"{dim_passed}/{len(rows)}"
        _, sd = _mean_sd([float(run[f"{dimension}_pass_rate"]) for run in runs])
        dimension_sd[dimension] = sd
    included_tasks = sorted({row["task_id"] for row in task_runs})
    items_per_task = max((int(row["total"]) for row in task_runs), default=0)
    return {
        "protocol": f"CQE 15-task protocol: {len(included_tasks)} tasks x {items_per_task} strict binary unweighted items",
        "scoring_mode": f"unweighted_{items_per_task}_item_binary",
        "items_per_task": items_per_task,
        "system": task_runs[0]["system"] if task_runs else "system",
        "evidence_mode": "with_extrac_cqe",
        "score_domain": [0, 1],
        "physical_runs": len(runs),
        "included_tasks": included_tasks,
        "task_count": len(included_tasks),
        "task_run_units": len(task_runs),
        "candidate_item_judgments": len(details),
        "passed_item_judgments": passed,
        "pooled_binary_score": f"{passed}/{len(details)}",
        "pooled_item_pass_rate": passed / len(details) if details else None,
        "macro_QBQS_mean": macro_mean,
        "macro_QBQS_sd": macro_sd,
        "unweighted_dimension_binary_score": dimension_counts,
        "unweighted_dimension_pass_rate": dimensions,
        "unweighted_dimension_run_sd": dimension_sd,
        "full_task_completion_numerator": sum(row["FTC"] for row in task_runs),
        "full_task_completion_denominator": len(task_runs),
        "full_task_completion_rate": sum(row["FTC"] for row in task_runs) / len(task_runs) if task_runs else None,
        "critical_valid_numerator": sum(row["critical_valid"] for row in task_runs),
        "critical_valid_denominator": len(task_runs),
        "critical_valid_rate": sum(row["critical_valid"] for row in task_runs) / len(task_runs) if task_runs else None,
        "historical_source_token_usage": {
            "prompt_tokens": sum(int(row.get("prompt_tokens", 0) or 0) for row in usage),
            "completion_tokens": completion,
            "reasoning_tokens": reasoning,
            "visible_completion_tokens": completion - reasoning,
            "total_tokens": sum(int(row.get("total_tokens", 0) or 0) for row in usage),
        },
    }


def historical_source_token_usage_rows(responses: list[dict[str, Any]]) -> list[dict[str, Any]]:
    output = []
    for response in sorted(responses, key=lambda row: (str(row["run_id"]), row["task_id"])):
        usage = response.get("usage", {})
        completion = int(usage.get("completion_tokens", 0) or 0)
        reasoning = int(usage.get("completion_tokens_details", {}).get("reasoning_tokens", 0) or 0)
        output.append(
            {
                "record_type": "historical_source_metadata",
                "run_id": response["run_id"],
                "task_id": response["task_id"],
                "requested_model": response.get("requested_model", ""),
                "provider_model": response.get("provider_model", ""),
                "temperature_requested": response.get("temperature"),
                "reasoning_effort": response.get("reasoning_effort", ""),
                "prompt_tokens": int(usage.get("prompt_tokens", 0) or 0),
                "completion_tokens": completion,
                "reasoning_tokens": reasoning,
                "visible_completion_tokens": completion - reasoning,
                "total_tokens": int(usage.get("total_tokens", 0) or 0),
                "response_id": response.get("response_id", ""),
            }
        )
    return output


def write_summary_md(
    path: Path,
    summary: dict[str, Any],
    tasks: list[dict[str, Any]],
    failed: list[dict[str, Any]],
) -> None:
    dim = summary["unweighted_dimension_binary_score"]
    lines = [
        "# CQE 不加权二元 LLM 评估结果",
        "",
        f"- 系统：{summary['system']}",
        f"- 协议：{summary['task_count']} 个纳入任务，每题 {summary['items_per_task']} 个严格 0/1 条目；所有条目等权，不使用 Quntur 原生维度权重。",
        "- 结果由离线汇总历史确定性响应生成；usage/response_id 仅为历史来源元数据，并非本次调用。",
        f"- 纳入任务：{', '.join(summary['included_tasks'])}",
        f"- 物理重复：{summary['physical_runs']}",
        f"- Macro QBQS：{summary['macro_QBQS_mean']:.2f}" + (f" ± {summary['macro_QBQS_sd']:.2f}" if summary["macro_QBQS_sd"] is not None else ""),
        f"- 全部条目：{summary['pooled_binary_score']}",
        f"- P/G/I/A 未加权条目通过数：{dim['P']} / {dim['G']} / {dim['I']} / {dim['A']}",
        f"- FTC（整题 {summary['items_per_task']}/{summary['items_per_task']}）：{summary['full_task_completion_numerator']}/{summary['full_task_completion_denominator']}",
        f"- Critical-valid：{summary['critical_valid_numerator']}/{summary['critical_valid_denominator']}",
        "",
        "## 分题结果",
        "",
        "| Task | Passed items | QBQS mean | SD | P | G | I | A | FTC | Critical-valid |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in tasks:
        sd = "" if row["QBQS_sd"] is None else f"{row['QBQS_sd']:.2f}"
        lines.append(
            f"| {row['task_id']} | {row['binary_score']} | {row['QBQS_mean']:.2f} | {sd} | "
            f"{row['P_binary_score']} | {row['G_binary_score']} | {row['I_binary_score']} | {row['A_binary_score']} | "
            f"{row['FTC_passed']}/{row['FTC_total']} | {row['critical_valid_passed']}/{row['critical_valid_total']} |"
        )
    lines.extend(
        [
            "",
            "## 未通过条目",
            "",
            "| Run | Task | Item | Dim | Critical | Reason |",
            "|---|---|---|---|:---:|---|",
        ]
    )
    for row in failed:
        reason = str(row["reason"]).replace("|", "/").replace("\n", " ")
        lines.append(f"| {row['run_id']} | {row['task_id']} | {row['item_id']} | {row['dimension']} | {'★' if row['critical'] else ''} | {reason} |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_all_reports(
    output: Path,
    responses: list[dict[str, Any]],
    rubrics: dict[str, TaskRubric],
    _metadata: dict[str, Any],
) -> dict[str, Any]:
    details = flatten(responses, rubrics)
    task_runs = aggregate_task_runs(details)
    tasks = task_summary(task_runs)
    runs = run_summary(task_runs)
    summary = summarize(task_runs, details, responses)
    failed = [row for row in details if row["score"] == 0]
    write_csv(output / "score_details.csv", details)
    write_csv(output / "task_run_scores.csv", task_runs)
    write_csv(output / "task_summary.csv", tasks)
    write_csv(output / "run_summary.csv", runs)
    write_csv(output / "dimension_summary.csv", grouped_pass(details, "dimension"))
    write_csv(output / "item_summary.csv", grouped_pass(details, "item_id"))
    write_csv(output / "failed_items.csv", failed, list(details[0]) if details else [])
    write_csv(output / "historical_source_token_usage.csv", historical_source_token_usage_rows(responses))
    dimension = summary["unweighted_dimension_binary_score"]
    paper = [
        {
            "system": summary["system"],
            "physical_runs": summary["physical_runs"],
            "evidence_mode": summary["evidence_mode"],
            "scoring": f"strict 0/1, {summary['items_per_task']} equal-weight items per task",
            "macro_QBQS_mean": summary["macro_QBQS_mean"],
            "macro_QBQS_sd": summary["macro_QBQS_sd"],
            "pooled_items": summary["pooled_binary_score"],
            "P_items": dimension["P"],
            "G_items": dimension["G"],
            "I_items": dimension["I"],
            "A_items": dimension["A"],
            "FTC": f"{summary['full_task_completion_numerator']}/{summary['full_task_completion_denominator']}",
            "critical_valid": f"{summary['critical_valid_numerator']}/{summary['critical_valid_denominator']}",
        }
    ]
    write_csv(output / "paper_results_table.csv", paper)
    (output / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_summary_md(output / "summary.md", summary, tasks, failed)
    return summary
