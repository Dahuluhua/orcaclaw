"""Offline-only strict replay for a complete mixed-source CQE full-15 package.

This is a post-run reproducibility tool.  It never invokes a provider or rewrites
historical raw judgments.  Its output is an independent, fresh replay directory.
"""
from __future__ import annotations

import argparse
import csv
import dataclasses
import hashlib
import importlib.util
import json
import math
import shutil
import socket
import sys
from pathlib import Path
from typing import Any

PROJECT = Path(__file__).resolve().parents[2]
CODE = PROJECT / "code"
CSV_ABS_TOLERANCE = 1e-12
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reports_equivalent(actual: Path, expected: Path) -> bool:
    if actual.read_bytes() == expected.read_bytes():
        return True
    if actual.suffix.lower() != ".csv" or expected.suffix.lower() != ".csv":
        return False
    with actual.open(encoding="utf-8-sig", newline="") as handle:
        actual_rows = list(csv.reader(handle))
    with expected.open(encoding="utf-8-sig", newline="") as handle:
        expected_rows = list(csv.reader(handle))
    if len(actual_rows) != len(expected_rows):
        return False
    for actual_row, expected_row in zip(actual_rows, expected_rows):
        if len(actual_row) != len(expected_row):
            return False
        for actual_value, expected_value in zip(actual_row, expected_row):
            if actual_value == expected_value:
                continue
            try:
                actual_number = float(actual_value)
                expected_number = float(expected_value)
            except ValueError:
                return False
            if not (math.isfinite(actual_number) and math.isfinite(expected_number)):
                return False
            if abs(actual_number - expected_number) > CSV_ABS_TOLERANCE:
                return False
    return True


def _blocked_network(*_args: Any, **_kwargs: Any) -> None:
    raise RuntimeError("Frozen full15 offline replay forbids all network calls")


def _safe_output(source: Path, output: Path) -> None:
    if output.exists():
        raise RuntimeError(f"Replay output must be a fresh path: {output}")
    if source == output or source in output.parents or output in source.parents:
        raise RuntimeError("Replay output must be an independent non-source path")


def _load_formal_runner() -> Any:
    path = Path(__file__).resolve().with_name("run_full_judge5_background.py")
    spec = importlib.util.spec_from_file_location("frozen_full15_formal_runner", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load formal full15 runner: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, path


def _strict_result_schema(raw: dict[str, Any]) -> None:
    result = raw.get("result")
    if not isinstance(result, dict):
        raise RuntimeError("Cached result is not an object")
    scores = result.get("scores")
    if not isinstance(scores, list):
        raise RuntimeError("Cached result has no score list")
    for row in scores:
        if not isinstance(row, dict):
            raise RuntimeError("Cached score row is not an object")
        for side_name in ("A", "B"):
            side = row.get(side_name)
            if not isinstance(side, dict):
                raise RuntimeError(f"Cached score row lacks {side_name}")
            value = side.get("score")
            if type(value) is not int or value not in (0, 1):
                raise RuntimeError(f"Cached score is not strict binary: {value!r}")
            if not isinstance(side.get("reason"), str) or not side["reason"].strip():
                raise RuntimeError("Cached score has an empty reason")
    response_id = raw.get("response_id")
    if not isinstance(response_id, str) or not response_id.strip():
        raise RuntimeError("Cached response has no non-empty response ID")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--merged-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    source = args.merged_root.resolve()
    output = args.output.resolve()
    _safe_output(source, output)

    config_path = source / "paired_eval" / "run_config.json"
    config = json.loads(config_path.read_text(encoding="utf-8-sig"))
    if not config.get("mixed_source") or config.get("jobs") != 375:
        raise RuntimeError("Expected a complete 375-job mixed-source full15 package")
    required = (
        source / "common_extract",
        source / "pairing_manifest_75rows.csv",
        source / "paired_eval" / "audit" / "judge5_job_manifest_375rows.csv",
        source / "paired_eval" / "raw_judge_responses",
    )
    if any(not path.exists() for path in required):
        raise RuntimeError("Merged source is missing a required replay input")

    # All imports are completed before networking is blocked.  The replay has no
    # provider client and only consumes the retained raw/cache records.
    formal, formal_runner_path = _load_formal_runner()
    from cqe_eval.llm_judge import parse_json_content
    from cqe_eval.pair_judge import (
        _cache_expected,
        build_pair_request_payload,
        build_pair_user_prompt,
        validate_pair_result,
    )
    from cqe_eval.judge5_reporting import write_judge5_reports

    socket.create_connection = _blocked_network
    socket.socket.connect = _blocked_network
    socket.socket.connect_ex = _blocked_network

    output.mkdir(parents=True)
    shutil.copytree(source / "common_extract", output / "common_extract")
    shutil.copy2(source / "pairing_manifest_75rows.csv", output / "pairing_manifest_75rows.csv")

    jobs, rubrics, prompts, _, _ = formal.load_jobs(output)
    manifest_path = source / "paired_eval" / "audit" / "judge5_job_manifest_375rows.csv"
    with manifest_path.open(encoding="utf-8-sig", newline="") as handle:
        manifest = list(csv.DictReader(handle))
    by_id = {row["pair_id"]: row for row in manifest}
    if len(jobs) != 375 or len(by_id) != 375:
        raise RuntimeError("Full15 replay must reconstruct exactly 375 unique jobs")

    responses: list[dict[str, Any]] = []
    response_ids: set[str] = set()
    raw_names: set[str] = set()
    views: dict[tuple[str, str, str], str] = {}
    request_digests: dict[str, str] = {}
    dry_dir = output / "dry_inputs"
    for original_job in jobs:
        manifest_row = by_id.get(original_job.pair_id)
        if manifest_row is None:
            raise RuntimeError(f"Missing manifest row: {original_job.pair_id}")
        # Preserve each source batch's original pairing digest rather than
        # deriving a new mixed-history digest.
        job = dataclasses.replace(
            original_job,
            pairing_manifest_digest=manifest_row["pairing_manifest_digest"],
        )
        raw_path = source / "paired_eval" / "raw_judge_responses" / f"{job.pair_id}.json"
        raw = json.loads(raw_path.read_text(encoding="utf-8-sig"))
        expected = dict(_cache_expected(job, rubrics[job.task_id], prompts[job.task_id]))
        mismatch = [key for key, value in expected.items() if raw.get(key) != value]
        if mismatch:
            raise RuntimeError(f"{job.pair_id}: historical cache input mismatch {mismatch}")
        if raw.get("requested_model") != formal.MODEL or raw.get("temperature") != formal.TEMPERATURE:
            raise RuntimeError(f"{job.pair_id}: model or temperature differs from formal constants")
        if raw.get("reasoning_effort") != formal.REASONING or raw.get("max_completion_tokens") != formal.MAX_TOKENS:
            raise RuntimeError(f"{job.pair_id}: reasoning or token limit differs from formal constants")
        if parse_json_content(raw.get("raw_content", "")) != raw.get("result"):
            raise RuntimeError(f"{job.pair_id}: raw content/result mismatch")
        _strict_result_schema(raw)
        validate_pair_result(raw["result"], rubrics[job.task_id], job.task_id, job.run_id)
        if raw["response_id"] in response_ids:
            raise RuntimeError(f"Duplicate response ID: {raw['response_id']}")
        response_ids.add(raw["response_id"])
        raw_names.add(raw_path.name)
        responses.append(raw)

        user_prompt = build_pair_user_prompt(job, rubrics[job.task_id], prompts[job.task_id])
        if sha256_bytes(user_prompt.encode("utf-8")) != manifest_row["user_prompt_digest"]:
            raise RuntimeError(f"{job.pair_id}: user prompt differs from historical manifest")
        payload = build_pair_request_payload(
            formal.MODEL, formal.TEMPERATURE, formal.MAX_TOKENS, formal.REASONING, user_prompt
        )
        payload_path = dry_dir / f"{job.pair_id}.json"
        payload_path.parent.mkdir(parents=True, exist_ok=True)
        payload_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        request_digests[job.pair_id] = sha256(payload_path)

        for system, bundle in (
            (job.candidate_a_system, job.candidate_a),
            (job.candidate_b_system, job.candidate_b),
        ):
            key = (system, job.run_id, job.task_id)
            if key in views:
                continue
            relative = Path("paired_eval") / "evidence" / system / f"run{job.run_id}" / f"{job.task_id}.md"
            rendered = formal.md_text(bundle)
            if rendered != (source / relative).read_text(encoding="utf-8"):
                raise RuntimeError(f"Formal renderer differs from saved evidence: {relative}")
            destination = output / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(rendered, encoding="utf-8")
            views[key] = sha256(destination)

    source_raw_names = {path.name for path in (source / "paired_eval" / "raw_judge_responses").glob("*.json")}
    if len(views) != 150 or raw_names != source_raw_names or len(responses) != 375:
        raise RuntimeError("Unexpected evidence or raw-response scope")

    reports_dir = output / "offline_reports"
    reports_dir.mkdir(parents=True)
    write_judge5_reports(reports_dir, responses, rubrics, manifest)
    report_names = (
        "judge5_binary_details.csv",
        "judge5_item_means.csv",
        "judge5_replica_critical_flags.csv",
        "judge5_system_run_scores.csv",
        "judge5_system_summary.csv",
        "judge5_task_run_critical_validity.csv",
        "judge5_task_run_means.csv",
        "judge5_summary.json",
    )
    differences = [
        name
        for name in report_names
        if not reports_equivalent(reports_dir / name, source / "paired_eval" / name)
    ]
    if differences:
        raise RuntimeError(f"Offline report replay differs: {differences}")

    report = {
        "status": "PASS",
        "api_calls_made": 0,
        "extra_smoke_requests": 0,
        "network_blocked": True,
        "views": 150,
        "jobs": 375,
        "strict_cached_responses": 375,
        "binary_rows": 7500,
        "item_means": 1500,
        "report_differences": differences,
        "csv_absolute_tolerance": CSV_ABS_TOLERANCE,
        "formal_full15_loader": str(formal_runner_path),
        "tool_sha256": sha256(Path(__file__).resolve()),
        "input_request_payload_digests": request_digests,
        "history_policy": "Per-row historical pairing digest is replayed; original raw records are never rewritten.",
        "limits": "This post-run tool renders saved common inputs, creates 375 dry requests, strictly replays cache records, and recomputes reports. It neither re-extracts raw scientific source trees nor calls the online full375 runner.",
    }
    (output / "full15_frozen_replay_acceptance.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({key: value for key, value in report.items() if key != "input_request_payload_digests"}, ensure_ascii=False))


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


if __name__ == "__main__":
    main()
