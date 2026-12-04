"""Offline aggregation for new CQE Judge5 raw responses.

This module never contacts a service. It validates five independently stored
0/1 judgments for each task/run/system/item before emitting means.
"""
from __future__ import annotations

import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any

from .config import TASK_IDS
from .pair_reporting import SYSTEMS
from .pair_judge import validate_pair_result
from .questionnaire import TaskRubric


JUDGE_IDS = (1, 2, 3, 4, 5)
ITEMS_PER_TASK = 10


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        raise ValueError(f"Refusing to create an empty report: {path.name}")
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _required_pair_id(task_id: str, run_id: str, judge_id: int) -> str:
    return f"{task_id}__run{run_id}__judge{judge_id}"


def _score_rows(response: dict[str, Any], rubric: TaskRubric) -> list[dict[str, Any]]:
    raw = response.get("raw_content")
    if not isinstance(raw, str):
        raise ValueError(f"{response.get('pair_id')}: raw_content must be retained text")
    try:
        # Use the same tolerant JSON parser as the live judge, so a fenced
        # provider response is checked rather than silently rewritten.
        from .llm_judge import parse_json_content
        nested = parse_json_content(raw)
    except (ValueError, json.JSONDecodeError) as exc:
        raise ValueError(f"{response.get('pair_id')}: raw_content is not JSON") from exc
    result = response.get("result")
    if not isinstance(result, dict) or result != nested:
        raise ValueError(f"{response.get('pair_id')}: result and raw_content must be identical")
    validate_pair_result(result, rubric, str(response.get("task_id")), str(response.get("run_id")))
    scores = result.get("scores")
    if not isinstance(scores, list):
        raise ValueError(f"{response.get('pair_id')}: scores must be a list")
    return scores


def _validate_job_manifest(job_manifest: list[dict[str, str]], task_ids: tuple[str, ...] = TASK_IDS) -> dict[str, dict[str, str]]:
    """Make the prepared 375-row manifest an independent five-replica input baseline."""
    expected = {
        _required_pair_id(task_id, str(run_id), judge_id)
        for task_id in task_ids for run_id in range(1, 6) for judge_id in JUDGE_IDS
    }
    by_id = {row.get("pair_id", ""): row for row in job_manifest}
    if len(job_manifest) != len(expected) or len(by_id) != len(expected) or set(by_id) != expected:
        raise ValueError(f"Judge5 job manifest must contain exactly {len(expected)} scoped task/run/judge units")
    static_fields = (
        "candidate_A_system", "candidate_B_system", "candidate_A_digest", "candidate_B_digest",
        "candidate_A_source_bundle_digest", "candidate_B_source_bundle_digest",
        "candidate_A_extra_digest", "candidate_B_extra_digest", "questionnaire_digest", "prompt_digest",
        "metadata_digest", "judge_config_digest", "pairing_manifest_digest", "user_prompt_digest",
    )
    for task_id in task_ids:
        for run_id in map(str, range(1, 6)):
            group = [by_id[_required_pair_id(task_id, run_id, judge_id)] for judge_id in JUDGE_IDS]
            base_pair_id = _required_pair_id(task_id, run_id, 1)
            for judge_id, row in zip(JUDGE_IDS, group):
                pair_id = _required_pair_id(task_id, run_id, judge_id)
                if row.get("job_id") != pair_id or row.get("task_id") != task_id or str(row.get("run_id")) != run_id or str(row.get("judge_id")) != str(judge_id) or row.get("base_pair_id") != base_pair_id:
                    raise ValueError(f"Manifest identity mismatch: {pair_id}")
            for field in static_fields:
                values = {str(row.get(field, "")) for row in group}
                if len(values) != 1 or not next(iter(values)):
                    raise ValueError(f"Manifest inputs differ across Judge5 replicas: {task_id}/run{run_id}/{field}")
    return by_id


def validate_judge5_responses(
    responses: list[dict[str, Any]],
    rubrics: dict[str, TaskRubric],
    job_manifest: list[dict[str, str]],
    *,
    allow_synthetic: bool = False,
    task_ids: tuple[str, ...] = TASK_IDS,
) -> None:
    """Reject incomplete, duplicate, mixed-source, or non-binary Judge5 data."""
    manifest_by_id = _validate_job_manifest(job_manifest, task_ids)
    expected_jobs = set(manifest_by_id)
    pair_ids = [str(response.get("pair_id", "")) for response in responses]
    if len(responses) != len(expected_jobs) or len(set(pair_ids)) != len(expected_jobs) or set(pair_ids) != expected_jobs:
        raise ValueError("Raw Judge5 data must contain exactly one response for every task/run/judge unit")

    source_by_task_run_system: dict[tuple[str, str, str], tuple[str, str]] = {}
    for response in responses:
        task_id = str(response.get("task_id", ""))
        run_id = str(response.get("run_id", ""))
        judge_id = response.get("judge_id")
        if task_id not in task_ids or run_id not in {"1", "2", "3", "4", "5"} or type(judge_id) is not int or judge_id not in JUDGE_IDS:
            raise ValueError(f"Invalid task/run/judge identity: {response.get('pair_id')}")
        pair_id = _required_pair_id(task_id, run_id, judge_id)
        if response.get("synthetic") is True or response.get("record_kind") != "live_pair_judge5_response":
            if not allow_synthetic:
                raise ValueError(f"{pair_id}: synthetic or non-live record is not valid Judge5 raw data")
        if response.get("pair_id") != pair_id or response.get("job_id") != pair_id:
            raise ValueError(f"Pair identity mismatch: {response.get('pair_id')}")
        manifest = manifest_by_id[pair_id]
        for key in (
            "candidate_A_system", "candidate_B_system",
            "candidate_A_digest", "candidate_B_digest",
            "candidate_A_source_bundle_digest", "candidate_B_source_bundle_digest",
            "candidate_A_extra_digest", "candidate_B_extra_digest",
            "questionnaire_digest", "prompt_digest", "metadata_digest",
            "judge_config_digest", "pairing_manifest_digest", "user_prompt_digest",
        ):
            if response.get(key) != manifest.get(key):
                raise ValueError(f"{pair_id}: {key} does not match the prepared job manifest")
        if str(manifest.get("judge_id")) != str(judge_id) or manifest.get("base_pair_id") != _required_pair_id(task_id, run_id, 1):
            raise ValueError(f"{pair_id}: response does not match manifest judge/base identity")
        if {response.get("candidate_A_system"), response.get("candidate_B_system")} != set(SYSTEMS):
            raise ValueError(f"{pair_id}: invalid candidate systems")
        if not isinstance(response.get("response_id"), (str, type(None))) or not isinstance(response.get("usage"), dict):
            raise ValueError(f"{pair_id}: response_id and usage must be retained")
        if not response.get("request_prompt_digest") or not response.get("user_prompt_digest"):
            raise ValueError(f"{pair_id}: request digests are missing")

        expected_ids = [item.item_id for item in rubrics[task_id].items]
        if len(expected_ids) != ITEMS_PER_TASK:
            raise ValueError(f"{task_id}: expected exactly ten active rubric items")
        scores = _score_rows(response, rubrics[task_id])
        if [str(row.get("item_id")) for row in scores] != expected_ids:
            raise ValueError(f"{pair_id}: rubric item IDs/order mismatch")
        for row in scores:
            for side in ("A", "B"):
                side_row = row.get(side) or {}
                value = side_row.get("score")
                if type(value) is not int or value not in (0, 1):
                    raise ValueError(f"{pair_id}/{row.get('item_id')}/{side}: score must be integer 0 or 1")
                if not isinstance(side_row.get("reason"), str) or not side_row["reason"].strip() or not isinstance(side_row.get("evidence"), list):
                    raise ValueError(f"{pair_id}/{row.get('item_id')}/{side}: reason and evidence must be retained")
        for side in ("A", "B"):
            system = str(response[f"candidate_{side}_system"])
            source = (
                str(response[f"candidate_{side}_digest"]),
                str(response[f"candidate_{side}_source_bundle_digest"]),
                str(response[f"candidate_{side}_extra_digest"]),
            )
            key = (task_id, run_id, system)
            previous = source_by_task_run_system.setdefault(key, source)
            if previous != source:
                raise ValueError(f"{task_id}/run{run_id}/{system}: mixed evidence sources across judges")


def _raw_detail_rows(responses: list[dict[str, Any]], rubrics: dict[str, TaskRubric]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for response in sorted(responses, key=lambda value: (value["task_id"], int(value["run_id"]), value["judge_id"])):
        task_rubric = rubrics[response["task_id"]]
        rubric = {item.item_id: item for item in task_rubric.items}
        for score_row in _score_rows(response, task_rubric):
            item = rubric[score_row["item_id"]]
            for side in ("A", "B"):
                side_row = score_row[side]
                rows.append({
                    "pair_id": response["pair_id"],
                    "task_id": response["task_id"],
                    "run_id": response["run_id"],
                    "judge_id": response["judge_id"],
                    "system": response[f"candidate_{side}_system"],
                    "candidate_position": side,
                    "item_id": item.item_id,
                    "dimension": item.dimension,
                    "critical": item.critical,
                    "score": side_row["score"],
                    "reason": side_row.get("reason", ""),
                    "evidence_json": json.dumps(side_row.get("evidence", []), ensure_ascii=False),
                    "response_id": response.get("response_id") or "",
                    "request_prompt_digest": response["request_prompt_digest"],
                    "evidence_digest": response[f"candidate_{side}_digest"],
                    "source_bundle_digest": response[f"candidate_{side}_source_bundle_digest"],
                    "extra_digest": response[f"candidate_{side}_extra_digest"],
                })
    return rows


def write_judge5_reports(
    output: Path,
    responses: list[dict[str, Any]],
    rubrics: dict[str, TaskRubric],
    job_manifest: list[dict[str, str]],
    *,
    allow_synthetic: bool = False,
    task_ids: tuple[str, ...] = TASK_IDS,
) -> dict[str, Any]:
    """Write raw 0/1 details and separate five-judge means; never merge reasons."""
    validate_judge5_responses(responses, rubrics, job_manifest, allow_synthetic=allow_synthetic, task_ids=task_ids)
    raw_rows = _raw_detail_rows(responses, rubrics)
    expected_jobs = len(task_ids) * 5 * 5
    expected_raw = expected_jobs * ITEMS_PER_TASK * len(SYSTEMS)
    if len(raw_rows) != expected_raw:
        raise ValueError(f"Expected {expected_raw} binary candidate judgments, found {len(raw_rows)}")
    _write_csv(output / "judge5_binary_details.csv", raw_rows)

    replica_groups: dict[tuple[str, str, str, int], list[dict[str, Any]]] = defaultdict(list)
    for row in raw_rows:
        replica_groups[(row["task_id"], row["run_id"], row["system"], row["judge_id"])].append(row)
    replica_flags: list[dict[str, Any]] = []
    for key, rows in sorted(replica_groups.items(), key=lambda value: (value[0][0], int(value[0][1]), value[0][2], value[0][3])):
        if len(rows) != 10:
            raise ValueError(f"{key}: expected ten raw item scores for one Judge5 replica")
        critical = [row for row in rows if row["critical"]]
        if not critical:
            raise ValueError(f"{key}: active rubric has no critical items")
        passed = sum(int(row["score"]) for row in critical)
        replica_flags.append({
            "task_id": key[0], "run_id": key[1], "system": key[2], "judge_id": key[3],
            "critical_total": len(critical), "critical_passed": passed,
            "critical_valid": passed == len(critical),
        })
    expected_replica_flags = len(task_ids) * 5 * len(SYSTEMS) * 5
    if len(replica_flags) != expected_replica_flags:
        raise ValueError(f"Expected {expected_replica_flags} per-replica critical-validity rows, found {len(replica_flags)}")
    _write_csv(output / "judge5_replica_critical_flags.csv", replica_flags)

    base_flag_groups: dict[tuple[str, str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in replica_flags:
        base_flag_groups[(row["task_id"], row["run_id"], row["system"])].append(row)
    base_flags: list[dict[str, Any]] = []
    for key, rows in sorted(base_flag_groups.items(), key=lambda value: (value[0][0], int(value[0][1]), value[0][2])):
        rows = sorted(rows, key=lambda row: row["judge_id"])
        if [row["judge_id"] for row in rows] != list(JUDGE_IDS):
            raise ValueError(f"{key}: critical-validity rows must retain judges 1..5")
        values = [bool(row["critical_valid"]) for row in rows]
        base_flags.append({
            "task_id": key[0], "run_id": key[1], "system": key[2],
            "judge_critical_valid_json": json.dumps(values),
            "critical_valid_proportion": sum(values) / 5,
        })
    expected_base_flags = len(task_ids) * 5 * len(SYSTEMS)
    if len(base_flags) != expected_base_flags:
        raise ValueError(f"Expected {expected_base_flags} task/run/system critical-validity rows, found {len(base_flags)}")
    _write_csv(output / "judge5_task_run_critical_validity.csv", base_flags)

    grouped: dict[tuple[str, str, str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in raw_rows:
        grouped[(row["task_id"], row["run_id"], row["system"], row["item_id"])].append(row)
    mean_rows: list[dict[str, Any]] = []
    for key in sorted(grouped, key=lambda x: (x[0], int(x[1]), x[2], x[3])):
        group = sorted(grouped[key], key=lambda value: value["judge_id"])
        judges = [row["judge_id"] for row in group]
        scores = [row["score"] for row in group]
        if judges != list(JUDGE_IDS) or len(group) != 5:
            raise ValueError(f"{key}: exactly one binary score from judges 1..5 is required")
        if (len({row["evidence_digest"] for row in group}) != 1
                or len({row["source_bundle_digest"] for row in group}) != 1
                or len({row["extra_digest"] for row in group}) != 1):
            raise ValueError(f"{key}: mixed evidence sources")
        first = group[0]
        mean_rows.append({
            "task_id": key[0],
            "run_id": key[1],
            "system": key[2],
            "item_id": key[3],
            "dimension": first["dimension"],
            "critical": first["critical"],
            "judge_scores_json": json.dumps(scores),
            "mean_score": sum(scores) / 5,
            "critical_pass_proportion": sum(scores) / 5 if first["critical"] else "",
            "evidence_digest": first["evidence_digest"],
            "extra_digest": first["extra_digest"],
        })
    expected_means = len(task_ids) * 5 * len(SYSTEMS) * ITEMS_PER_TASK
    if len(mean_rows) != expected_means or any(row["mean_score"] not in {0.0, 0.2, 0.4, 0.6, 0.8, 1.0} for row in mean_rows):
        raise ValueError(f"Judge5 means must contain {expected_means} values in 0.2 increments")
    _write_csv(output / "judge5_item_means.csv", mean_rows)

    per_task_run: list[dict[str, Any]] = []
    per_key: dict[tuple[str, str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in mean_rows:
        per_key[(row["task_id"], row["run_id"], row["system"])].append(row)
    for (task_id, run_id, system), rows in sorted(per_key.items(), key=lambda x: (x[0][0], int(x[0][1]), x[0][2])):
        if len(rows) != 10:
            raise ValueError(f"{task_id}/run{run_id}/{system}: expected ten item means")
        per_task_run.append({
            "task_id": task_id, "run_id": run_id, "system": system,
            "mean_10_item_score": sum(float(row["mean_score"]) for row in rows) / 10,
        })
    _write_csv(output / "judge5_task_run_means.csv", per_task_run)

    per_system_run: list[dict[str, Any]] = []
    task_score_field = "mean_15_task_score" if task_ids == TASK_IDS else f"mean_{len(task_ids)}_task_score"
    for system in SYSTEMS:
        for run_id in map(str, range(1, 6)):
            rows = [row for row in per_task_run if row["system"] == system and row["run_id"] == run_id]
            if len(rows) != len(task_ids):
                raise ValueError(f"{system}/run{run_id}: expected {len(task_ids)} task means")
            per_system_run.append({
                "system": system, "run_id": run_id,
                task_score_field: sum(float(row["mean_10_item_score"]) for row in rows) / len(task_ids),
            })
    _write_csv(output / "judge5_system_run_scores.csv", per_system_run)

    summary_rows = []
    for system in SYSTEMS:
        scores = [float(row[task_score_field]) for row in per_system_run if row["system"] == system]
        summary_rows.append({
            "system": system,
            "physical_runs": 5,
            "judge_replicas_per_task_run": 5,
            "mean_score_across_physical_runs": sum(scores) / 5,
            "sd_across_physical_runs": statistics.stdev(scores),
            "raw_binary_judgments": expected_raw // len(SYSTEMS),
            "item_means": expected_means // len(SYSTEMS),
        })
    _write_csv(output / "judge5_system_summary.csv", summary_rows)
    summary = {
        "protocol": f"CQE {len(task_ids)}x10 paired Judge5 strict binary aggregation",
        "network_calls_made": 0,
        "raw_binary_judgments": expected_raw,
        "item_means": expected_means,
        "replica_critical_validity_rows": expected_replica_flags,
        "task_run_critical_validity_rows": expected_base_flags,
        "mean_increment": 0.2,
        "standard_deviation_unit": "five physical runs after per-task/run Judge5 averaging",
        "reasons": "retained only in judge5_binary_details.csv; not merged into means",
    }
    (output / "judge5_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return summary

