"""Offline final statistics for Set2 UQE-best5 vs ORCACLAW.

Stage 3 only. Never imports extraction modules, dotenv or any API client.

Aggregation hierarchy:
  raw binary item judgments -> one percent score per (task, slot, system, judge)
  -> average the 5 judge scores WITHIN each (task, slot, system)
  -> summarize the 5 slot scores per task (sample SD, n=5)
  -> average the 12 task scores within each slot
  -> summarize 5 slot macro scores (sample SD, n=5).

OC slots are five independent physical runs. UQE slots are intentionally the
best five SOURCE runs selected separately for each task; across-task UQE slot
macro is a *composite*, NOT a single common physical run. Paired differences
are by manifest slot and are descriptive (not matched physical UQE/OC runs).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any

TASKS = [f"UQE{2 * (q - 1) + level:02d}" for q in range(1, 7) for level in (1, 2)]
SYSTEMS = ("UQE", "OC")
DIMENSIONS = ("S", "I", "E", "C", "R", "X", "A")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict[str, Any]], columns: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="raise")
        writer.writeheader()
        writer.writerows(rows)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def fmean(values: list[float]) -> float:
    if not values:
        raise ValueError("Cannot average an empty score collection")
    return statistics.fmean(values)


def describe(values: list[float]) -> dict[str, float]:
    """Five run/slot observations only; sample SD uses n-1 (ddof=1)."""
    if len(values) != 5:
        raise ValueError(f"Expected 5 run/slot observations, got {len(values)}")
    avg = fmean(values)
    lo, hi = min(values), max(values)
    return {
        "mean": avg,
        "sd": statistics.stdev(values),
        "min": lo,
        "max": hi,
        "minus_to_min": avg - lo,
        "plus_to_max": hi - avg,
    }


def nfmt(value: float) -> str:
    return f"{value:.6f}"


def short(value: float) -> str:
    return f"{value:.2f}"


def score_list(values: list[float]) -> str:
    return ";".join(nfmt(value) for value in values)


def pack_stats(label: str, scores: list[float]) -> dict[str, Any]:
    d = describe(scores)
    return {
        f"{label}_run_scores_percent": score_list(scores),
        f"{label}_mean_percent": nfmt(d["mean"]),
        f"{label}_sd_run_percent": nfmt(d["sd"]),
        f"{label}_min_percent": nfmt(d["min"]),
        f"{label}_max_percent": nfmt(d["max"]),
        f"{label}_minus_to_min_pp": nfmt(d["minus_to_min"]),
        f"{label}_plus_to_max_pp": nfmt(d["plus_to_max"]),
    }


def load_manifest(path: Path, num_runs: int) -> dict[tuple[str, int], dict[str, str]]:
    manifest: dict[tuple[str, int], dict[str, str]] = {}
    for row in read_csv(path):
        task, slot = row["task_id"], int(row["pair_slot"])
        if task not in TASKS or slot not in range(1, num_runs + 1):
            raise ValueError(f"Unexpected manifest task/slot: {task}/{slot}")
        if int(row["oc_physical_run"]) != slot:
            raise ValueError(f"Manifest slot/OC physical run mismatch: {task}/{slot}")
        key = task, slot
        if key in manifest:
            raise ValueError(f"Duplicate pairing manifest row: {key}")
        manifest[key] = row
    expected = {(task, slot) for task in TASKS for slot in range(1, num_runs + 1)}
    if set(manifest) != expected:
        raise ValueError(f"Incomplete manifest: missing={expected-set(manifest)}, extra={set(manifest)-expected}")
    return manifest


def read_and_validate_judgments(
    runs_root: Path,
    manifest: dict[tuple[str, int], dict[str, str]],
    num_runs: int,
    judge_repeats: int,
) -> tuple[dict[tuple[str, int, str, int], list[dict[str, str]]], dict[str, str]]:
    groups: dict[tuple[str, int, str, int], list[dict[str, str]]] = defaultdict(list)
    checksums: dict[str, str] = {}
    seen: set[tuple[str, int, str, int, str]] = set()
    items_by_task: dict[str, set[str]] = {}
    item_metadata: dict[str, tuple[str, str]] = {}
    for slot in range(1, num_runs + 1):
        table_path = runs_root / f"run{slot}" / "tables" / "score_details_120_items.csv"
        if not table_path.is_file():
            raise FileNotFoundError(f"Missing RAW score details: {table_path}")
        rows = read_csv(table_path)
        expected_rows = len(TASKS) * len(SYSTEMS) * 10 * judge_repeats
        if len(rows) != expected_rows:
            raise ValueError(f"run{slot}: expected {expected_rows} raw item judgments, got {len(rows)}")
        checksums[str(table_path.relative_to(runs_root.parent))] = sha256(table_path)
        for r in rows:
            task = r["task_id"]
            system = r["system"]
            if task not in TASKS or system not in SYSTEMS:
                raise ValueError(f"Invalid task/system: {task}/{system}")
            judge = int(r["judge_round"])
            if judge not in range(1, judge_repeats + 1):
                raise ValueError(f"Invalid judge {judge}")
            item_id, score = r["item_id"], r["score"].strip()
            if score not in {"0", "1", "N/A"}:
                raise ValueError(f"Invalid binary score {score!r} for {task}/{system}/{slot}/{judge}")
            expected_source = int(manifest[task, slot]["uqe_source_run"])
            if int(r["uqe_run"]) != expected_source:
                raise ValueError(f"UQE source run mismatch at {task}/{slot}/{judge}")
            expected_pair_id = re.sub(
                r"__judge\d+$", f"__judge{judge}", manifest[task, slot]["pair_id"]
            )
            if r["pair_id"] != expected_pair_id:
                raise ValueError(f"Pair ID mismatch at {task}/{slot}/{judge}")
            base_a = manifest[task, slot]["candidate_A_system"]
            effective_a = base_a if judge % 2 == 1 else ("OC" if base_a == "UQE" else "UQE")
            expected_blind = "A" if system == effective_a else "B"
            if r["blind_label"] != expected_blind:
                raise ValueError(f"A/B mapping mismatch at {task}/{slot}/{system}/{judge}")
            identity = task, slot, system, judge, item_id
            if identity in seen:
                raise ValueError(f"Duplicate raw judgment: {identity}")
            seen.add(identity)
            groups[task, slot, system, judge].append(r)
            current_metadata = r["dimension"], r["critical"]
            if item_id in item_metadata and item_metadata[item_id] != current_metadata:
                raise ValueError(f"Inconsistent item metadata {item_id}")
            item_metadata[item_id] = current_metadata
            if item_id.rsplit("_", 1)[0] != task:
                raise ValueError(f"Item-task mismatch {item_id} vs {task}")
    required_groups = {(task, slot, system, j) for task in TASKS
                       for slot in range(1, num_runs + 1) for system in SYSTEMS
                       for j in range(1, judge_repeats + 1)}
    if set(groups) != required_groups:
        raise ValueError(f"Missing/repeated judgment groups: {required_groups - set(groups)}")
    for (task, slot, system, judge), rows in groups.items():
        if len(rows) != 10 or len({r["item_id"] for r in rows}) != 10:
            raise ValueError(f"Expected 10 distinct item judgments per group: {task}/{slot}/{system}/{judge}")
        ids = {r["item_id"] for r in rows}
        if task in items_by_task and ids != items_by_task[task]:
            raise ValueError(f"Rubric items differ across runs/judges at {task}")
        items_by_task[task] = ids
    return groups, checksums


def aggregate(runs_root: Path, output_root: Path, num_runs: int = 5,
              judge_repeats: int = 5, pairing_manifest: Path | None = None) -> dict[str, Any]:
    if num_runs != 5 or judge_repeats != 5:
        raise ValueError("This protocol requires EXACTLY 5 slots and 5 independent judge scores per slot")
    runs_root = runs_root.resolve()
    output_root = output_root.resolve()
    pairing_manifest = (pairing_manifest or runs_root.parent / "pairing_manifest_best5_60rows.csv").resolve()
    # Prevent accidental writes into source input directories.
    if output_root == runs_root or output_root.is_relative_to(runs_root):
        raise ValueError("Output cannot be inside the raw llm_runs directory")
    manifest = load_manifest(pairing_manifest, num_runs)
    groups, input_hashes = read_and_validate_judgments(runs_root, manifest, num_runs, judge_repeats)
    input_hashes[str(pairing_manifest.relative_to(runs_root.parent))] = sha256(pairing_manifest)
    judge_rows: list[dict[str, Any]] = []
    run_rows: list[dict[str, Any]] = []
    by_run: dict[tuple[str, int, str], float] = {}
    judge_score_by_group: dict[tuple[str, int, str, int], float] = {}

    for task in TASKS:
        for slot in range(1, num_runs + 1):
            for system in SYSTEMS:
                judge_scores: list[float] = []
                source_run = int(manifest[task, slot]["uqe_source_run"]) if system == "UQE" else slot
                for judge in range(1, judge_repeats + 1):
                    detail = groups[task, slot, system, judge]
                    applicable = [r for r in detail if r["score"].strip() != "N/A"]
                    if not applicable:
                        raise ValueError(f"All 10 scoring items are N/A: {task}/{slot}/{system}/{judge}")
                    passed = sum(int(r["score"]) for r in applicable)
                    score = 100 * passed / len(applicable)
                    judge_scores.append(score)
                    judge_score_by_group[task, slot, system, judge] = score
                    judge_rows.append({
                        "task_id": task, "pair_slot": slot, "system": system,
                        "source_run_id": source_run, "judge_round": judge,
                        "passed_items": passed, "applicable_items": len(applicable),
                        "judge_score_percent_intermediate": nfmt(score),
                    })
                run_score = fmean(judge_scores)
                by_run[task, slot, system] = run_score
                run_rows.append({
                    "task_id": task, "pair_slot": slot, "system": system,
                    "source_run_id": source_run, "judge_count_averaged": judge_repeats,
                    "run_score_percent": nfmt(run_score),
                    "note": "UQE source run is task-selected Best5" if system == "UQE" else "OC physical run",
                })

    task_by_run: list[dict[str, Any]] = []
    task_summary: list[dict[str, Any]] = []
    for task in TASKS:
        e = [by_run[task, slot, "UQE"] for slot in range(1, num_runs + 1)]
        o = [by_run[task, slot, "OC"] for slot in range(1, num_runs + 1)]
        d = [y - x for x, y in zip(e, o)]
        for slot in range(1, num_runs + 1):
            task_by_run.append({
                "task_id": task, "pair_slot": slot, "UQE_best5_source_run": manifest[task, slot]["uqe_source_run"],
                "OC_physical_run": slot,
                "UQE_run_score_percent": nfmt(e[slot - 1]),
                "OC_run_score_percent": nfmt(o[slot - 1]),
                "OC_minus_UQE_pp": nfmt(d[slot - 1]),
            })
        task_summary.append({
            "task_id": task,
            "UQE_best5_source_runs_by_slot": ",".join(manifest[task, slot]["uqe_source_run"] for slot in range(1, num_runs + 1)),
            **pack_stats("UQE", e), **pack_stats("OC", o), **pack_stats("OC_minus_UQE", d),
        })

    overall_by_run: list[dict[str, Any]] = []
    overall_values: dict[str, list[float]] = defaultdict(list)
    for slot in range(1, num_runs + 1):
        uqe = fmean([by_run[task, slot, "UQE"] for task in TASKS])
        oc = fmean([by_run[task, slot, "OC"] for task in TASKS])
        delta = oc - uqe
        overall_values["UQE-best5"].append(uqe)
        overall_values["ORCACLAW"].append(oc)
        overall_values["ORCACLAW_minus_UQE"].append(delta)
        overall_by_run.append({
            "pair_slot": slot, "OC_physical_run": slot,
            "UQE_task_selected_slot_macro_percent": nfmt(uqe),
            "OC_physical_run_macro_percent": nfmt(oc),
            "OC_minus_UQE_slot_difference_pp": nfmt(delta),
            "UQE_slot_kind": "composite of task-specific Best5 selections",
        })
    overall_summary: list[dict[str, Any]] = []
    for label, interpretation in (
        ("UQE-best5", "Best5 per task; slot macro is a composite, NOT one common UQE physical run"),
        ("ORCACLAW", "Five independent OC physical runs"),
        ("ORCACLAW_minus_UQE", "Five manifest-slot contrasts, NOT physically matched UQE/OC runs"),
    ):
        values = overall_values[label]
        d = describe(values)
        overall_summary.append({
            "system": label, "n_run_slots": num_runs,
            "observation_unit": "physical_run" if label == "ORCACLAW" else "manifest_slot_composite",
            "run_scores_percent": score_list(values),
            "mean_percent": nfmt(d["mean"]), "sd_run_percent": nfmt(d["sd"]),
            "min_percent": nfmt(d["min"]), "max_percent": nfmt(d["max"]),
            "minus_to_min_pp": nfmt(d["minus_to_min"]), "plus_to_max_pp": nfmt(d["plus_to_max"]),
            "interpretation": interpretation,
        })

    # Item/dimension distributions also use ONLY five slot-level observations.
    item_values: dict[tuple[str, str, int, str], list[float]] = defaultdict(list)
    item_dimensions: dict[tuple[str, str], str] = {}
    item_by_run: list[dict[str, Any]] = []
    for task in TASKS:
        item_ids = sorted({r["item_id"] for (t, _, _, _), rows in groups.items() if t == task for r in rows})
        for slot in range(1, num_runs + 1):
            for system in SYSTEMS:
                for item_id in item_ids:
                    raw = [r for judge in range(1, judge_repeats + 1)
                           for r in groups[task, slot, system, judge] if r["item_id"] == item_id]
                    valid = [int(r["score"]) for r in raw if r["score"] != "N/A"]
                    item_score = 100 * fmean(valid) if valid else math.nan
                    if not math.isfinite(item_score):
                        raise ValueError(f"Item was N/A in every judge evaluation: {task}/{slot}/{system}/{item_id}")
                    item_values[task, item_id, slot, system].append(item_score)
                    item_dimensions[task, item_id] = raw[0]["dimension"]
                    item_by_run.append({
                        "task_id": task, "item_id": item_id, "dimension": raw[0]["dimension"],
                        "pair_slot": slot, "system": system,
                        "source_run_id": int(manifest[task, slot]["uqe_source_run"]) if system == "UQE" else slot,
                        "judge_count_averaged": len(valid), "run_item_score_percent": nfmt(item_score),
                    })
    item_summary: list[dict[str, Any]] = []
    for task in TASKS:
        item_ids = sorted({item for t, item in item_dimensions if t == task})
        for item in item_ids:
            ev = [fmean(item_values[task, item, slot, "UQE"]) for slot in range(1, num_runs + 1)]
            ov = [fmean(item_values[task, item, slot, "OC"]) for slot in range(1, num_runs + 1)]
            diff = [y - x for x, y in zip(ev, ov)]
            item_summary.append({"task_id": task, "item_id": item, "dimension": item_dimensions[task, item],
                                 **pack_stats("UQE", ev), **pack_stats("OC", ov), **pack_stats("OC_minus_UQE", diff)})

    dimension_by_run: list[dict[str, Any]] = []
    dimension_values: dict[tuple[str, str], list[float]] = defaultdict(list)
    for dim in DIMENSIONS:
        task_items = [(t, item) for (t, item), d in item_dimensions.items() if d == dim]
        if not task_items:
            continue
        for slot in range(1, num_runs + 1):
            row: dict[str, Any] = {"dimension": dim, "pair_slot": slot, "item_count": len(task_items)}
            for system in SYSTEMS:
                value = fmean([fmean(item_values[t, item, slot, system]) for t, item in task_items])
                row[f"{system}_slot_dimension_percent"] = nfmt(value)
                dimension_values[dim, system].append(value)
            row["OC_minus_UQE_pp"] = nfmt(float(row["OC_slot_dimension_percent"]) - float(row["UQE_slot_dimension_percent"]))
            dimension_by_run.append(row)
    dimension_summary: list[dict[str, Any]] = []
    for dim in DIMENSIONS:
        if (dim, "UQE") not in dimension_values:
            continue
        ev, ov = dimension_values[dim, "UQE"], dimension_values[dim, "OC"]
        dimension_summary.append({
            "dimension": dim,
            "item_count": sum(d == dim for d in item_dimensions.values()),
            "weighting": "each rubric item equally weighted within dimension",
            **pack_stats("UQE", ev), **pack_stats("OC", ov),
            **pack_stats("OC_minus_UQE", [y - x for x, y in zip(ev, ov)]),
        })

    files: dict[str, tuple[list[dict[str, Any]], list[str]]] = {
        "binary_best5_judge_scores_INTERMEDIATE.csv": (judge_rows, list(judge_rows[0])),
        "binary_best5_run_scores_judge_averaged.csv": (run_rows, list(run_rows[0])),
        "binary_best5_task_by_run.csv": (task_by_run, list(task_by_run[0])),
        "binary_best5_task_comparison.csv": (task_summary, list(task_summary[0])),
        "binary_best5_overall_by_run.csv": (overall_by_run, list(overall_by_run[0])),
        "binary_best5_overall_summary.csv": (overall_summary, list(overall_summary[0])),
        "binary_best5_item_by_run.csv": (item_by_run, list(item_by_run[0])),
        "binary_best5_item_comparison.csv": (item_summary, list(item_summary[0])),
        "binary_best5_dimension_by_run.csv": (dimension_by_run, list(dimension_by_run[0])),
        "binary_best5_dimension_comparison.csv": (dimension_summary, list(dimension_summary[0])),
    }
    for filename, (rows, columns) in files.items():
        write_csv(output_root / filename, rows, columns)

    lines = [
        "# UQE-best5 vs ORCACLAW — corrected offline run-level statistics", "",
        "## Primary result (100-point scale)", "",
        "**Mean ± SD is calculated from FIVE run/manifest-slot scores, NOT from five judge repeats.**",
        "Sample SD uses n−1; the min–max range is an observed range, not a CI.", "",
        "| System | Mean ± run/slot SD | Min–Max | Lower / upper deviation | Five run/slot scores |",
        "|---|---:|---:|---:|---|",
    ]
    for row in overall_summary:
        vals = [float(x) for x in row["run_scores_percent"].split(";")]
        name = row["system"]
        lines.append(
            f"| {name} | {float(row['mean_percent']):.2f} ± {float(row['sd_run_percent']):.2f} | "
            f"[{float(row['min_percent']):.2f}, {float(row['max_percent']):.2f}] | "
            f"−{float(row['minus_to_min_pp']):.2f} / +{float(row['plus_to_max_pp']):.2f} | "
            f"{', '.join(short(v) for v in vals)} |"
        )
    lines.extend([
        "", "## Per-task results", "",
        "| Task | UQE-best5 Mean ± SD [Min,Max] | ORCACLAW Mean ± SD [Min,Max] | OC−UQE paired-slot Mean ± SD |",
        "|---|---:|---:|---:|",
    ])
    for r in task_summary:
        def display(key: str) -> str:
            return (f"{float(r[key+'_mean_percent']):.2f} ± {float(r[key+'_sd_run_percent']):.2f} "
                    f"[{float(r[key+'_min_percent']):.2f}, {float(r[key+'_max_percent']):.2f}]")
        lines.append(f"| {r['task_id']} | {display('UQE')} | {display('OC')} | "
                     f"{float(r['OC_minus_UQE_mean_percent']):+.2f} ± {float(r['OC_minus_UQE_sd_run_percent']):.2f} |")
    lines.extend([
        "", "## Definition of run / pairing", "",
        "- Each (task, system, slot) has 5 LLM judge results; their five 100-point scores are averaged to ONE slot score. The judge variance is never reported.",
        "- Each task has 5 selected observations. Per-task Mean/SD/Min/Max are computed over those FIVE values.",
        "- Each of the 5 slots has an overall score: equal average of all 12 task scores. Overall Mean/SD/Min/Max are computed over the FIVE slot scores.",
        "- ORCACLAW slot k is physical run k. UQE slot k is a task-specific Top5 selected source run; UQE's cross-task slot score is a composite, **not** a complete independent UQE run.",
        "- The OC−UQE comparison is paired by predetermined manifest slot k, **not** by identical physical source-run identity. Its SD describes five slot contrasts; do not treat it as a physically matched-run inferential SD.",
        "- UQE's intentional 10-select-best-5 selection is retained without modification; this is a favorable UQE baseline and must be disclosed when comparing systems.",
        "- Item and dimension tables also average judges first, then describe five run/slot values; dimension averages weight every applicable rubric item equally.",
        "- All analysis is offline from score_details_120_items.csv and pairing_manifest_best5_60rows.csv. No .env, extraction, network or judge API is used.",
        "", "## Regeneration (offline)", "",
        "```bash",
        "python scripts/finalize_existing_judge5.py --work-root /path/to/clean_experiment_root",
        "```", "",
    ])
    (output_root / "binary_best5_results.md").write_text("\n".join(lines), encoding="utf-8")

    metadata = {
        "version": "run_level_judge_averaged_v1",
        "status": "PASS",
        "stage": "statistics_only_offline",
        "source": "five per-run tables/score_details_120_items.csv + pairing_manifest_best5_60rows.csv",
        "num_tasks": len(TASKS), "num_physical_OC_runs": num_runs,
        "num_uqe_selected_runs_per_task": num_runs, "num_judges_per_pair": judge_repeats,
        "num_raw_item_judgments": sum(len(x) for x in groups.values()),
        "num_judge_scores_intermediate": len(judge_rows),
        "num_task_system_run_scores": len(run_rows),
        "num_task_paired_slots": len(task_by_run),
        "sample_sd_ddof": 1,
        "judgment_repeat_variability_used_for_sd": False,
        "primary_macro_task_weighting": "12 tasks equally weighted within slot",
        "uqe_slot_warning": "Each UQE slot is a task-specific selection, not the same physical UQE run across tasks",
        "pairing_warning": "Pairing is a manifest-defined bookkeeping slot, not physical-source matching",
        "input_sha256": input_hashes,
        "output_files": list(files) + ["binary_best5_results.md", "binary_best5_statistics_meta.json"],
    }
    (output_root / "binary_best5_statistics_meta.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("OFFLINE STATISTICS PASS: ", metadata["num_raw_item_judgments"], "raw item judgments ->", len(run_rows), "run scores")
    for r in overall_summary:
        print(f"  {r['system']}: {float(r['mean_percent']):.2f} ± {float(r['sd_run_percent']):.2f} "
              f"[{float(r['min_percent']):.2f}, {float(r['max_percent']):.2f}]")
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description="Strict offline aggregation: 5 judges average, then 5-run SD")
    parser.add_argument("--runs-root", required=True, type=Path)
    parser.add_argument("--output-root", required=True, type=Path)
    parser.add_argument("--pairing-manifest", type=Path)
    parser.add_argument("--num-runs", type=int, default=5)
    parser.add_argument("--judge-repeats", type=int, default=5)
    args = parser.parse_args()
    aggregate(args.runs_root, args.output_root, args.num_runs, args.judge_repeats, args.pairing_manifest)


if __name__ == "__main__":
    main()
