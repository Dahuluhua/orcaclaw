from __future__ import annotations

import argparse
import asyncio
import csv
import hashlib
import json
import os
from pathlib import Path

from .config import EvalConfig, FROZEN_COMMON_CHAR_LIMIT, TASK_IDS
from .discovery import discover
from .evidence import build_evidence, display_digest, write_bundle
from .judge5_reporting import write_judge5_reports
from .pair_judge import PairJudge, PairJudgeJob, build_pair_user_prompt, make_pair_judge_config_digest, score_all_pairs
from .pipeline import sha256_file
from .questionnaire import parse_prompts, parse_questionnaire

JUDGE_IDS = (1, 2, 3, 4, 5)


def load_env_file_override(path: Path | None) -> None:
    if path is None:
        return
    if not path.is_file():
        raise FileNotFoundError(path)
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.removeprefix("export ").strip().split("=", 1)
        os.environ[key.strip()] = value.strip().strip("\"'")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Prepare or explicitly execute the CQE 15x10 Judge5 paired protocol.")
    parser.add_argument("--ei-dataset", required=True, type=Path)
    parser.add_argument("--ei-dataset-manifest", required=True, type=Path)
    parser.add_argument("--oc-dataset", required=True, type=Path)
    parser.add_argument("--ei-extra-root", required=True, type=Path)
    parser.add_argument("--oc-extra-root", required=True, type=Path)
    parser.add_argument("--pairing-manifest", required=True, type=Path, help="75-row blocked A/B base manifest")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--questionnaire", type=Path)
    parser.add_argument("--prompts", type=Path)
    parser.add_argument("--metadata", type=Path)
    parser.add_argument("--item-mapping", type=Path)
    parser.add_argument("--env-file", type=Path)
    parser.add_argument("--model", default="deepseek-v4.1-flash")
    parser.add_argument("--base-url")
    parser.add_argument("--evidence-char-limit", type=int, default=FROZEN_COMMON_CHAR_LIMIT)
    parser.add_argument("--expected-runs", type=int, default=5)
    parser.add_argument("--max-concurrency", type=int, default=1)
    parser.add_argument("--timeout-seconds", type=float, default=1200.0)
    parser.add_argument("--max-completion-tokens", type=int, default=40000)
    parser.add_argument("--execute-judge", action="store_true", help="Required to create live provider requests; omitted means safe preparation only.")
    return parser.parse_args()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def validate_runs(runs: dict[str, dict[str, Path]], label: str, expected_runs: int) -> None:
    if len(runs) != expected_runs:
        raise RuntimeError(f"{label}: expected {expected_runs} runs, discovered {len(runs)}")
    for run_id, mapping in runs.items():
        if set(mapping) != set(TASK_IDS):
            raise RuntimeError(f"{label}/run{run_id}: task set does not match active 15-task protocol")


def _expected_base_pair_id(task_id: str, run_id: str) -> str:
    return f"{task_id}__run{run_id}__judge1"


def _write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def build_job_manifest_rows(jobs: list[PairJudgeJob], base_rows: list[dict[str, str]], rubrics, prompts) -> list[dict[str, str]]:
    base_by_unit = {(row["task_id"], str(row["run_id"])): row for row in base_rows}
    rows: list[dict[str, str]] = []
    for job in jobs:
        base = base_by_unit[(job.task_id, job.run_id)]
        rows.append({
            "pair_id": job.pair_id, "job_id": job.pair_id, "task_id": job.task_id, "run_id": job.run_id,
            "judge_id": str(job.judge_id), "base_pair_id": base["pair_id"],
            "candidate_A_system": job.candidate_a_system, "candidate_B_system": job.candidate_b_system,
            # candidate_*_digest is the exact display body sent to the judge.
            "candidate_A_digest": display_digest(job.candidate_a), "candidate_B_digest": display_digest(job.candidate_b),
            "candidate_A_source_bundle_digest": job.candidate_a.digest, "candidate_B_source_bundle_digest": job.candidate_b.digest,
            "candidate_A_extra_digest": job.candidate_a.extra_digest, "candidate_B_extra_digest": job.candidate_b.extra_digest,
            "questionnaire_digest": job.questionnaire_digest, "prompt_digest": job.prompt_digest,
            "metadata_digest": job.metadata_digest, "judge_config_digest": job.judge_config_digest,
            "pairing_manifest_digest": job.pairing_manifest_digest,
            "user_prompt_digest": hashlib.sha256(build_pair_user_prompt(job, rubrics[job.task_id], prompts[job.task_id]).encode()).hexdigest(),
        })
    if len(rows) != 375 or len({row["pair_id"] for row in rows}) != 375:
        raise RuntimeError("Judge5 preparation must produce exactly 375 unique jobs")
    return rows


def write_job_manifests(output: Path, rows: list[dict[str, str]], base_rows: list[dict[str, str]]) -> None:
    audit = output / "audit"
    audit.mkdir(parents=True, exist_ok=True)
    _write_csv(audit / "judge5_job_manifest_375rows.csv", rows)
    _write_csv(audit / "judge5_base_pair_manifest_75rows.csv", [dict(row) for row in base_rows])


def main() -> int:
    args = parse_args()
    cfg = EvalConfig()
    pkg = Path(__file__).resolve().parents[1]
    load_env_file_override(args.env_file.resolve() if args.env_file else None)
    qpath = (args.questionnaire or pkg / cfg.questionnaire).resolve()
    ppath = (args.prompts or pkg / cfg.prompts).resolve()
    mpath = (args.metadata or pkg / cfg.metadata).resolve()
    item_mapping = (args.item_mapping or pkg / "metadata" / "CQE15_150_item_map.csv").resolve()
    ei_root, oc_root = args.ei_dataset.resolve(), args.oc_dataset.resolve()
    ei_manifest, ei_extra, oc_extra = args.ei_dataset_manifest.resolve(), args.ei_extra_root.resolve(), args.oc_extra_root.resolve()
    pairing_manifest, output = args.pairing_manifest.resolve(), args.output.resolve()
    if args.expected_runs != 5 or args.max_concurrency != 1:
        raise ValueError("Judge5 protocol is fixed to five physical runs and concurrency=1")
    if args.evidence_char_limit < 1 or args.max_completion_tokens < 20000 or args.timeout_seconds < 60:
        raise ValueError("Invalid evidence/token/timeout setting")
    rubrics, prompts = parse_questionnaire(qpath), parse_prompts(ppath)
    metadata = json.loads(mpath.read_text(encoding="utf-8"))
    if set(rubrics) != set(TASK_IDS) or set(prompts) != set(TASK_IDS) or set(metadata) != set(TASK_IDS):
        raise ValueError("Questionnaire, prompts, and metadata must match the active 15-task protocol")
    qdig, pdig, mdig, pairdig = sha256_file(qpath), sha256_file(ppath), sha256_file(mpath), sha256_file(pairing_manifest)
    jdig = make_pair_judge_config_digest(args.model, cfg.temperature, cfg.reasoning_effort, args.max_completion_tokens)
    ei_runs, oc_runs = discover(ei_root, ei_manifest), discover(oc_root, None)
    validate_runs(ei_runs, "CQEEI", args.expected_runs)
    validate_runs(oc_runs, "ORCACLAW", args.expected_runs)
    base_rows = read_csv(pairing_manifest)
    expected_units = {(task, str(run)) for task in TASK_IDS for run in range(1, 6)}
    base_by_unit = {(row.get("task_id"), str(row.get("run_id"))): row for row in base_rows}
    if len(base_rows) != 75 or len(base_by_unit) != 75 or set(base_by_unit) != expected_units:
        raise RuntimeError("Base pairing manifest must contain exactly the 75 unique retained task/run units")

    jobs: list[PairJudgeJob] = []
    for run_id in map(str, range(1, 6)):
        for task_id in TASK_IDS:
            base = base_by_unit[(task_id, run_id)]
            if base.get("pair_id") != _expected_base_pair_id(task_id, run_id):
                raise RuntimeError(f"Unexpected base pair ID for {task_id}/run{run_id}")
            if {base.get("candidate_A_system"), base.get("candidate_B_system")} != {"CQEEI", "ORCACLAW"}:
                raise RuntimeError(f"Invalid blocked A/B direction for {task_id}/run{run_id}")
            expected_items = [(item.item_id, item.question) for item in rubrics[task_id].items]
            ei_bundle = build_evidence(task_id, ei_runs[run_id][task_id], ei_extra / f"run{run_id}" / task_id, run_id, args.evidence_char_limit, expected_items, item_mapping)
            oc_bundle = build_evidence(task_id, oc_runs[run_id][task_id], oc_extra / f"run{run_id}" / task_id, run_id, args.evidence_char_limit, expected_items, item_mapping)
            a, b = (ei_bundle, oc_bundle) if base["candidate_A_system"] == "CQEEI" else (oc_bundle, ei_bundle)
            for judge_id in JUDGE_IDS:
                jobs.append(PairJudgeJob(
                    pair_id=f"{task_id}__run{run_id}__judge{judge_id}", task_id=task_id, run_id=run_id, judge_id=judge_id,
                    candidate_a_system=base["candidate_A_system"], candidate_b_system=base["candidate_B_system"],
                    candidate_a=a, candidate_b=b, questionnaire_digest=qdig, prompt_digest=pdig, metadata_digest=mdig,
                    judge_config_digest=jdig, pairing_manifest_digest=pairdig,
                ))
    if len(jobs) != 375:
        raise RuntimeError("Expected exactly 375 Judge5 jobs")

    job_rows = build_job_manifest_rows(jobs, base_rows, rubrics, prompts)
    template_sources = {
        "pair_pipeline.py": sha256_file(Path(__file__)),
        "pair_judge.py": sha256_file(Path(__file__).with_name("pair_judge.py")),
        "evidence.py": sha256_file(Path(__file__).with_name("evidence.py")),
    }
    prepare_input_digest = hashlib.sha256(json.dumps({"job_rows": job_rows, "template_sources": template_sources}, sort_keys=True).encode()).hexdigest()
    config_path = output / "run_config.json"
    raw_root = output / "raw_judge_responses"
    raw_exists = raw_root.is_dir() and any(raw_root.glob("*.json"))
    if config_path.is_file():
        existing = json.loads(config_path.read_text(encoding="utf-8"))
        if raw_exists and existing.get("prepare_input_digest") != prepare_input_digest:
            raise RuntimeError("Prepared inputs changed after successful raw records exist; use a new results directory instead of overwriting Judge5 provenance")
        if not args.execute_judge and raw_exists:
            raise RuntimeError("Raw Judge5 responses already exist; safe preparation will not rewrite their prepared input view")
        if not args.execute_judge and existing.get("prepare_input_digest") == prepare_input_digest:
            print(json.dumps({"status": "PREPARED_CURRENT", "api_calls_made": 0, "jobs": 375, "output": str(output)}, ensure_ascii=False))
            return 0
    output.mkdir(parents=True, exist_ok=True)
    evidence_root = output / "evidence"
    seen_evidence: set[tuple[str, str]] = set()
    for job in jobs:
        key = (job.task_id, job.run_id)
        if key in seen_evidence:
            continue
        seen_evidence.add(key)
        write_bundle(evidence_root / "CQEEI" / f"run{job.run_id}" / f"{job.task_id}.md", job.candidate_a if job.candidate_a_system == "CQEEI" else job.candidate_b)
        write_bundle(evidence_root / "ORCACLAW" / f"run{job.run_id}" / f"{job.task_id}.md", job.candidate_a if job.candidate_a_system == "ORCACLAW" else job.candidate_b)
    write_job_manifests(output, job_rows, base_rows)
    job_manifest_path = output / "audit" / "judge5_job_manifest_375rows.csv"
    job_manifest_digest = sha256_file(job_manifest_path)
    manifest = {
        "protocol": "CQE 15x10 paired Judge5 strict binary evaluation",
        "prepared_only": not args.execute_judge, "llm_scoring_performed": False,
        "api_calls_made": 0 if not args.execute_judge else None,
        "systems": ["CQEEI", "ORCACLAW"], "included_tasks": list(TASK_IDS), "physical_runs": 5,
        "judge_replicas_per_task_run": 5, "base_pairs": 75, "jobs": 375,
        "candidate_item_judgments_if_complete": 7500, "items_per_task": 10,
        "pairing_manifest": str(pairing_manifest), "pairing_manifest_digest": pairdig,
        "questionnaire_digest": qdig, "prompt_digest": pdig, "metadata_digest": mdig,
        "judge_config_digest": jdig, "model": args.model, "temperature": cfg.temperature,
        "reasoning_effort": cfg.reasoning_effort, "max_completion_tokens": args.max_completion_tokens,
        "timeout_seconds": args.timeout_seconds, "max_concurrency": args.max_concurrency,
        "evidence_char_limit": args.evidence_char_limit, "raw_response_count": 0,
        "prepare_input_digest": prepare_input_digest, "template_source_sha256": template_sources,
        "job_manifest_sha256": job_manifest_digest,
        "source_input_roots": {"ei_dataset": str(ei_root), "oc_dataset": str(oc_root), "ei_common": str(ei_extra), "oc_common": str(oc_extra)},
        "job_manifest": "audit/judge5_job_manifest_375rows.csv",
    }
    (output / "run_config.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not args.execute_judge:
        print(json.dumps({"status": "PREPARED_ONLY", "api_calls_made": 0, "jobs": 375, "evidence_files": len(seen_evidence) * 2, "output": str(output)}, ensure_ascii=False))
        return 0

    key = os.environ.get("LLM_API_KEY") or os.environ.get("CHATANYWHERE_API_KEY") or os.environ.get("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("--execute-judge requires LLM_API_KEY or an explicit --env-file")
    judge = PairJudge(key, args.base_url or cfg.base_url, args.model, cfg.temperature, cfg.reasoning_effort, 1, args.timeout_seconds, args.max_completion_tokens, output / "audit" / "judge_attempts")
    responses = asyncio.run(score_all_pairs(jobs, rubrics, prompts, judge, output / "raw_judge_responses"))
    summary = write_judge5_reports(output, responses, rubrics, job_rows)
    manifest["prepared_only"], manifest["llm_scoring_performed"], manifest["completed_jobs"], manifest["raw_response_count"] = False, True, len(responses), len(responses)
    manifest["http_attempts"] = sum(int(row.get("http_attempt_count", 0)) for row in responses)
    manifest["api_calls_made"] = manifest["http_attempts"]
    manifest["summary"] = summary
    (output / "run_config.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

