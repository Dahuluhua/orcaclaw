from __future__ import annotations

import asyncio
import hashlib
import csv
import json
import os
import random
import shutil
import re
import subprocess
import sys
from dataclasses import asdict, replace
from pathlib import Path

from dotenv import load_dotenv

from .config import EvalConfig, PROJECT_ROOT
from .discovery import RunSource, discover_uqe_runs, discover_oc_runs, validate_discovery
from .evidence import EVIDENCE_SCHEMA_VERSION, EvidenceBundle, build_evidence, directory_digest, load_bundle, write_bundle
from .llm_judge import SYSTEM_PROMPT, ChatAnywhereJudge, PairJob, make_pair_job, score_all
from .questionnaire import parse_prompts, parse_questionnaire
from .reporting import flatten_scores, make_run_scores, write_outputs


def prepare_oc_extra(config: EvalConfig, force: bool = False) -> None:
    manifest = config.oc_extra_root / "extraction_manifest.csv"
    if manifest.exists() and not force:
        return
    config.oc_extra_root.parent.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable,
        str(config.oc_extra_script),
        "--oc-root",
        str(config.oc_root),
        "--out-root",
        str(config.oc_extra_root),
    ]
    subprocess.run(command, check=True)


def prepare_oc_extra2(config: EvalConfig, force: bool = False) -> None:
    manifest = config.oc_extra2_root / "extraction_manifest.csv"
    if manifest.exists() and not force:
        return
    config.oc_extra2_root.parent.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable,
        str(config.oc_extra2_script),
        "--oc-root",
        str(config.oc_root),
        "--out-root",
        str(config.oc_extra2_root),
    ]
    subprocess.run(command, check=True)


def read_pairing_manifest(path: Path | None) -> list[dict[str, str]]:
    if path is None:
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def find_common_uqe_dir(root: Path | None, task_id: str, run_id: str) -> Path | None:
    if root is None:
        return None
    candidate = root / task_id / f"run_{run_id}"
    return candidate if candidate.exists() else None


def find_common_oc_dir(root: Path | None, task_id: str, physical_run: int | None) -> Path | None:
    if root is None or physical_run is None:
        return None
    candidate = root / f"run{physical_run}" / task_id
    return candidate if candidate.exists() else None


def build_all_evidence(config: EvalConfig) -> tuple[dict[str, list[EvidenceBundle]], dict[str, EvidenceBundle], list[str]]:
    uqe_sources = discover_uqe_runs(config.uqe_root)
    oc_sources = discover_oc_runs(config.oc_root)
    warnings = validate_discovery(uqe_sources, oc_sources, expected_uqe_runs=config.expected_uqe_runs)
    if warnings:
        raise RuntimeError("Dataset discovery failed:\n" + "\n".join(warnings))
    evidence_root = config.output_root / "evidence"
    uqe_bundles: dict[str, list[EvidenceBundle]] = {}
    oc_bundles: dict[str, EvidenceBundle] = {}

    for task_id, sources in sorted(uqe_sources.items()):
        bundles = []
        for source in sources:
            extra_task_dir = (
                find_common_uqe_dir(config.uqe_common_extract_root, task_id, source.run_id)
                if config.extract_mode in {"common_v1", "common_v2", "common_v3"}
                else None
            )
            if config.extract_mode in {"common_v1", "common_v2", "common_v3"} and extra_task_dir is None:
                raise RuntimeError(f"Missing common UQE extraction for {task_id}/run_{source.run_id}")
            target = evidence_root / "UQE" / task_id / f"run_{source.run_id}.md"
            bundle = load_bundle(target)
            if (
                bundle is None
                or bundle.source_root != str(source.root)
                or bundle.schema_version != EVIDENCE_SCHEMA_VERSION
                or bundle.extra_digest != directory_digest(extra_task_dir)
            ):
                bundle = build_evidence(source, config.evidence_char_limit, extra_dir=extra_task_dir)
                write_bundle(target, bundle)
            bundles.append(bundle)
        uqe_bundles[task_id] = bundles

    for task_id, sources in sorted(oc_sources.items()):
        if not sources:
            continue
        if config.extract_mode in {"common_v1", "common_v2", "common_v3"}:
            extra_task_dir = find_common_oc_dir(config.oc_common_extract_root, task_id, config.oc_physical_run)
            if extra_task_dir is None:
                raise RuntimeError(f"Missing common OC extraction for run{config.oc_physical_run}/{task_id}")
        else:
            extra_task_dir = None if config.extract_mode == "none" else find_extra_task_dir(config.oc_extra2_root, task_id)
        target = evidence_root / "OC" / task_id / "run_1.md"
        bundle = load_bundle(target)
        if (
            bundle is None
            or bundle.source_root != str(sources[0].root)
            or bundle.schema_version != EVIDENCE_SCHEMA_VERSION
            or bundle.extra_digest != directory_digest(extra_task_dir)
        ):
            bundle = build_evidence(sources[0], config.evidence_char_limit, extra_dir=extra_task_dir)
            write_bundle(target, bundle)
        oc_bundles[task_id] = bundle

    (config.output_root / "discovery_warnings.txt").write_text(
        "\n".join(warnings) if warnings else "No discovery warnings.\n",
        encoding="utf-8-sig",
    )
    return uqe_bundles, oc_bundles, warnings


def find_extra_task_dir(extra_root: Path, task_id: str) -> Path | None:
    candidates = [extra_root / task_id.replace("_", ""), extra_root / task_id, extra_root / task_id.lower().replace("_", "")]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return None


def build_pair_jobs(
    config: EvalConfig,
    uqe_bundles: dict[str, list[EvidenceBundle]],
    oc_bundles: dict[str, EvidenceBundle],
) -> list[PairJob]:
    if config.judge_repeats < 1:
        raise RuntimeError("judge_repeats must be >= 1")

    def repeated_jobs(
        task_id: str,
        uqe: EvidenceBundle,
        oc: EvidenceBundle,
        base_uqe_is_a: bool,
    ) -> list[PairJob]:
        # Odd repeats preserve the blocked manifest position; even repeats swap A/B.
        # Because the base 60-row manifest is globally 30/30 and each OC run is 6/6,
        # every repeat separately remains position-balanced while repeated judging also
        # averages out residual A/B position effects.
        jobs: list[PairJob] = []
        for repeat in range(1, config.judge_repeats + 1):
            uqe_is_a = base_uqe_is_a if repeat % 2 == 1 else (not base_uqe_is_a)
            jobs.append(
                make_pair_job(
                    task_id,
                    uqe,
                    oc,
                    config.random_seed,
                    uqe_is_a=uqe_is_a,
                    judge_round=repeat,
                )
            )
        return jobs

    if config.pairing_manifest is not None:
        if config.oc_physical_run is None:
            raise RuntimeError("--oc-physical-run is required when --pairing-manifest is used")
        rows = [
            row for row in read_pairing_manifest(config.pairing_manifest)
            if int(row["oc_physical_run"]) == config.oc_physical_run
        ]
        if len(rows) != 12:
            raise RuntimeError(
                f"pairing manifest: expected 12 rows for OC run {config.oc_physical_run}, found {len(rows)}"
            )
        if len({row["task_id"] for row in rows}) != 12:
            raise RuntimeError(f"pairing manifest: duplicated/missing tasks for OC run {config.oc_physical_run}")
        jobs: list[PairJob] = []
        for row in sorted(rows, key=lambda value: value["task_id"]):
            task_id = row["task_id"]
            if task_id not in uqe_bundles or task_id not in oc_bundles:
                raise RuntimeError(f"pairing manifest task not discovered: {task_id}")
            wanted_run = str(int(row["uqe_source_run"]))
            matches = [bundle for bundle in uqe_bundles[task_id] if str(bundle.run_id) == wanted_run]
            if len(matches) != 1:
                raise RuntimeError(f"{task_id}: requested UQE source run {wanted_run}, found {len(matches)} bundles")
            candidate_a = row.get("candidate_A_system", "").strip().upper()
            if candidate_a not in {"UQE", "OC"}:
                raise RuntimeError(f"{task_id}: invalid candidate_A_system={candidate_a!r} in pairing manifest")
            task_jobs = repeated_jobs(
                task_id,
                matches[0],
                oc_bundles[task_id],
                base_uqe_is_a=(candidate_a == "UQE"),
            )
            expected_pair_id = row.get("pair_id", "").strip()
            if expected_pair_id and expected_pair_id != task_jobs[0].pair_id:
                raise RuntimeError(
                    f"{task_id}: generated first-repeat pair_id {task_jobs[0].pair_id} "
                    f"does not match manifest {expected_pair_id}"
                )
            jobs.extend(task_jobs)
        return jobs

    jobs: list[PairJob] = []
    for task_id in sorted(uqe_bundles):
        if task_id not in oc_bundles:
            continue
        bundles = list(uqe_bundles[task_id])
        if config.uqe_run is not None:
            bundles = [bundle for bundle in bundles if int(bundle.run_id) == config.uqe_run]
            if len(bundles) != 1:
                raise RuntimeError(f"{task_id}: requested UQE run {config.uqe_run}, found {len(bundles)} bundles")
        if config.mirror_positions:
            # Legacy mirror mode is retained as-is; repeated judging should normally be
            # used with the explicit best5 manifest instead.
            for uqe in bundles:
                jobs.append(make_pair_job(task_id, uqe, oc_bundles[task_id], config.random_seed, uqe_is_a=True, judge_round=1))
                jobs.append(make_pair_job(task_id, uqe, oc_bundles[task_id], config.random_seed, uqe_is_a=False, judge_round=2))
            continue
        if config.uqe_run is not None:
            question, level = (int(task_id[3:]) + 1) // 2, (int(task_id[3:]) - 1) % 2 + 1
            base_uqe_is_a = (question * 2 + level + config.uqe_run) % 2 == 0
            jobs.extend(repeated_jobs(task_id, bundles[0], oc_bundles[task_id], base_uqe_is_a))
            continue
        randomized = list(range(len(bundles)))
        random.Random(f"{config.random_seed}:{task_id}:balanced").shuffle(randomized)
        uqe_a_indices = set(randomized[: len(randomized) // 2])
        for index, uqe in enumerate(bundles):
            jobs.extend(repeated_jobs(task_id, uqe, oc_bundles[task_id], index in uqe_a_indices))
    return jobs

def write_pair_manifest(path: Path, jobs: list[PairJob]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["pair_id", "task_id", "uqe_run", "judge_round", "candidate_A_system", "candidate_B_system", "candidate_A_digest", "candidate_B_digest"]
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for job in jobs:
            writer.writerow(
                {
                    "pair_id": job.pair_id,
                    "task_id": job.task_id,
                    "uqe_run": job.uqe_run,
                    "judge_round": job.judge_round,
                    "candidate_A_system": job.candidate_a_system,
                    "candidate_B_system": job.candidate_b_system,
                    "candidate_A_digest": job.candidate_a.digest,
                    "candidate_B_digest": job.candidate_b.digest,
                }
            )


def run_pipeline(
    config: EvalConfig,
    force_extra: bool = False,
    max_pairs: int | None = None,
    pair_ids: set[str] | None = None,
    dry_run: bool = False,
) -> dict[str, Path]:
    load_dotenv(PROJECT_ROOT / ".env")
    if config.extract_mode not in {"none", "common_v1", "common_v2", "common_v3"}:
        prepare_oc_extra2(config, force=force_extra)
    rubrics = parse_questionnaire(config.questionnaire)
    prompts = parse_prompts(config.prompts)
    missing_prompts = sorted(set(rubrics) - set(prompts))
    if missing_prompts:
        raise RuntimeError(f"Missing task prompts: {missing_prompts}")

    uqe_bundles, oc_bundles, warnings = build_all_evidence(config)
    all_jobs = build_pair_jobs(config, uqe_bundles, oc_bundles)
    jobs = all_jobs
    if pair_ids:
        known = {job.pair_id for job in jobs}
        missing = sorted(pair_ids - known)
        if missing:
            raise RuntimeError(f"Unknown pair ids: {missing}")
        jobs = [job for job in jobs if job.pair_id in pair_ids]
    if max_pairs is not None:
        jobs = jobs[:max_pairs]
    write_pair_manifest(config.output_root / "audit" / "blind_pair_manifest_PRIVATE.csv", all_jobs)
    write_public_manifest(config.output_root / "audit" / "blind_pair_manifest_PUBLIC.csv", all_jobs)
    write_run_metadata(config.output_root / "audit" / "run_config.json", config, len(all_jobs), warnings)

    if dry_run:
        print(f"Prepared {len(jobs)} blind pair jobs; no API calls made.")
        return {}

    # Avoid stale derived tables when a previous one-judge or older-protocol WorkRoot is reused.
    # Raw response cache is intentionally retained for safe resumability; request fingerprints decide reuse.
    if not pair_ids:
        old_tables = config.output_root / "tables"
        if old_tables.exists():
            shutil.rmtree(old_tables)

    api_key = os.getenv("CHATANYWHERE_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("CHATANYWHERE_API_KEY is missing. Put it in .env or the process environment.")
    model = os.getenv("UQE_JUDGE_MODEL", config.model).strip() or config.model
    base_url = os.getenv("CHATANYWHERE_BASE_URL", config.base_url).strip() or config.base_url
    judge = ChatAnywhereJudge(
        api_key=api_key,
        base_url=base_url,
        model=model,
        temperature=config.temperature,
        timeout_seconds=config.timeout_seconds,
        max_concurrency=config.max_concurrency,
        max_completion_tokens=config.max_completion_tokens,
    )
    results = asyncio.run(
        score_all(
            jobs,
            rubrics,
            prompts,
            judge,
            config.output_root / "raw_judge_responses",
        )
    )
    if pair_ids:
        print(f"Cached {len(results)} selected pair jobs. Re-run without --pair-id to build complete tables.")
        return {}
    details = flatten_scores(results, rubrics)
    run_scores = make_run_scores(details)
    outputs = write_outputs(config.output_root, details, run_scores)
    write_api_usage(config.output_root / "audit" / "api_usage_summary.json", results)
    print(f"Completed {len(jobs)} blind pair jobs. RAW item-level judgments: {outputs['score_details']}")
    return outputs


def write_api_usage(path: Path, results: list[dict]) -> None:
    usage_rows = [row.get("usage", {}) for row in results]
    summary = {
        "selected_response_records": len(results),
        "note": "Token totals cover the response records selected for the final table; they are not an incremental-run billing log.",
        "actual_models": sorted({str(row.get("model", "")) for row in results}),
        "prompt_tokens": sum(int(row.get("prompt_tokens", 0) or 0) for row in usage_rows),
        "completion_tokens": sum(int(row.get("completion_tokens", 0) or 0) for row in usage_rows),
        "total_tokens": sum(int(row.get("total_tokens", 0) or 0) for row in usage_rows),
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")


def write_public_manifest(path: Path, jobs: list[PairJob]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=["pair_id", "task_id", "uqe_run", "judge_round", "candidate_A_digest", "candidate_B_digest"])
        writer.writeheader()
        for job in jobs:
            writer.writerow(
                {
                    "pair_id": job.pair_id,
                    "task_id": job.task_id,
                    "uqe_run": job.uqe_run,
                    "judge_round": job.judge_round,
                    "candidate_A_digest": job.candidate_a.digest,
                    "candidate_B_digest": job.candidate_b.digest,
                }
            )


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_run_metadata(path: Path, config: EvalConfig, pair_count: int, warnings: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    metadata = {
        "questionnaire": str(config.questionnaire),
        "questionnaire_sha256": _sha256_file(config.questionnaire),
        "prompts": str(config.prompts),
        "prompts_sha256": _sha256_file(config.prompts),
        "judge_system_prompt_sha256": hashlib.sha256(SYSTEM_PROMPT.encode("utf-8")).hexdigest(),
        "uqe_root": str(config.uqe_root),
        "oc_root": str(config.oc_root),
        "oc_extra_root": str(config.oc_extra_root),
        "oc_extra2_root": str(config.oc_extra2_root),
        "uqe_common_extract_root": str(config.uqe_common_extract_root) if config.uqe_common_extract_root else None,
        "oc_common_extract_root": str(config.oc_common_extract_root) if config.oc_common_extract_root else None,
        "pairing_manifest": str(config.pairing_manifest) if config.pairing_manifest else None,
        "oc_physical_run": config.oc_physical_run,
        "expected_uqe_runs": config.expected_uqe_runs,
        "model_requested": os.getenv("UQE_JUDGE_MODEL", config.model),
        "base_url": os.getenv("CHATANYWHERE_BASE_URL", config.base_url),
        "temperature": config.temperature,
        "random_seed": config.random_seed,
        "evidence_char_limit": config.evidence_char_limit,
        "max_completion_tokens": config.max_completion_tokens,
        "max_concurrency": config.max_concurrency,
        "timeout_seconds": config.timeout_seconds,
        "judge_repeats": config.judge_repeats,
        "pair_count": pair_count,
        "base_pair_count": pair_count // config.judge_repeats if config.judge_repeats else pair_count,
        "uqe_run_filter": config.uqe_run,
        "mirror_positions": config.mirror_positions,
        "scoring_set": "set2_binary_0_1",
        "extract_mode": config.extract_mode,
        "design": (
            "UQE-best5 task-specific selected runs vs five OC physical runs; each base evidence pair is judged "
            f"independently {config.judge_repeats} times; odd repeats preserve the blocked A/B assignment and even "
            "repeats swap A/B; all repeat-level responses are retained and summarized by mean/min/max"
            if config.pairing_manifest is not None
            else "Repeated independent binary 0/1/N/A LLM judging with explicit judge_round identifiers"
        ),
        "warnings": warnings,
    }
    path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
