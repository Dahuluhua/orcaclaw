"""Stage 2: flatten/record RAW LLM judgments without publishing a judge-based SD.

Official run-level statistics belong exclusively to scripts/aggregate_best5_5runs.py
(Stage 3). This intentionally does NOT create per-batch paper statistics: one batch
contains only one OC physical run and cannot estimate five-run experimental SD.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

from .questionnaire import TaskRubric


def flatten_scores(results: list[dict[str, Any]], rubrics: dict[str, TaskRubric]) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for record in results:
        blind_map = record["blind_map"]
        item_map = {item.item_id: item for item in rubrics[record["task_id"]].items}
        for score_row in record["result"]["scores"]:
            item = item_map[score_row["item_id"]]
            for blind_label in ("A", "B"):
                judged = score_row[blind_label]
                rows.append({
                    "pair_id": record["pair_id"], "task_id": record["task_id"],
                    "uqe_run": int(record["uqe_run"]),
                    "judge_round": int(record.get("judge_round", 1)),
                    "system": blind_map[blind_label], "blind_label": blind_label,
                    "item_id": item.item_id, "dimension": item.dimension,
                    "critical": item.critical, "score": judged["score"],
                    "reason": judged.get("reason", ""),
                    "evidence": json.dumps(judged.get("evidence", []), ensure_ascii=False),
                    "model": record.get("model", ""),
                })
    return pd.DataFrame(rows)


def make_run_scores(details: pd.DataFrame) -> pd.DataFrame:
    """Optional in-memory single-judge INTERMEDIATE for QC, NOT paper output.

    A run observation requires the mean of five such records. The aggregator
    constructs those observations directly from the saved original details.
    """
    rows: list[dict[str, Any]] = []
    for (task, system, source_id, judge), group in details.groupby(
        ["task_id", "system", "uqe_run", "judge_round"], sort=True
    ):
        applicable = group[group["score"].astype(str) != "N/A"]
        numeric = pd.to_numeric(applicable["score"], errors="raise")
        critical = applicable[applicable["critical"]]
        critical_numeric = pd.to_numeric(critical["score"], errors="raise")
        if len(applicable) == 0:
            raise ValueError(f"All N/A for {task}/{system}/{judge}")
        passed = int((numeric == 1).sum())
        rows.append({
            "task_id": task, "system": system,
            "physical_run_id": int(source_id) if system == "UQE" else 1,
            "judge_round": int(judge),
            "score_sum": float(numeric.sum()), "max_score": len(applicable),
            "passed_items": passed, "binary_score": f"{passed}/{len(applicable)}",
            "EQS_percent": round(100.0 * float(numeric.sum()) / len(applicable), 4),
            "applicable_items": len(applicable),
            "critical_valid": bool((critical_numeric >= 1).all()) if len(critical_numeric) else True,
            "zero_items": int((numeric == 0).sum()), "failed_items": int((numeric == 0).sum()),
        })
    return pd.DataFrame(rows)


def write_outputs(output_root: Path, details: pd.DataFrame, run_scores: pd.DataFrame) -> dict[str, Path]:
    """Stage 2 outputs ONLY: preserve original score rows, no misleading judge SD.

    The run_scores parameter is kept for interface compatibility, but a
    judge-level intermediate is NOT published as a 5-run result.  Stage 3
    rebuilds the precise denominators and averages directly from `details`.
    """
    tables = output_root / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    paths = {
        "score_details": tables / "score_details_120_items.csv",
        "score_details_repeats": tables / "score_details_all_judge_repeats.csv",
    }
    details.to_csv(paths["score_details"], index=False, encoding="utf-8-sig")
    details.to_csv(paths["score_details_repeats"], index=False, encoding="utf-8-sig")
    return paths
