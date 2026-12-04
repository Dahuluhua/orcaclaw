"""Prepare or run the isolated Round18 CQE06/CQE11 50-job Judge5 protocol.

The script never extracts science.  It consumes a fresh, verified common_extract
tree produced with the formal common extractor, then creates exactly 50 paired
jobs.  Preparation is local-only; --run is the sole API-capable mode.
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import hashlib
import json
import os
import sys
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
TASKS = ("CQE06", "CQE11")
SYSTEMS = ("CQEEI", "ORCACLAW")
RUNS = ("1", "2", "3", "4", "5")
JUDGES = (1, 2, 3, 4, 5)
MODEL = "deepseek-v4.1-flash"
BASE_URL = "https://api.openai-proxy.org/v1"
TEMPERATURE = 0.0
REASONING = "provider_default"
MAX_TOKENS = 40000
TIMEOUT = 1200.0

sys.path.insert(0, str(ROOT))
from cqe_eval.evidence import build_evidence, display_digest, render_display_view
from cqe_eval.judge5_reporting import write_judge5_reports
from cqe_eval.llm_judge import parse_json_content
from cqe_eval.pair_judge import (
    PairJudge, PairJudgeJob, _cache_expected, build_pair_request_payload,
    build_pair_user_prompt, make_pair_judge_config_digest, score_all_pairs,
    validate_pair_result,
)
from cqe_eval.questionnaire import parse_prompts, parse_questionnaire


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    pending = path.with_name(path.name + ".tmp")
    pending.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    pending.replace(path)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    if not rows:
        raise ValueError(f"Refusing empty CSV: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def md_text(bundle: Any) -> str:
    view = render_display_view(bundle)
    metadata = {
        "display_schema_version": view.display_schema_version,
        "display_transform": view.display_transform,
        "task_id": view.task_id,
        "run_id": view.run_id,
        "display_digest": view.display_digest,
        "source_bundle_digest": view.source_bundle_digest,
        "source_index_digest": view.source_index_digest,
    }
    return f"---\n{json.dumps(metadata, ensure_ascii=False)}\n---\n\n{view.text}"


def code_guard() -> dict[str, str]:
    names = (
        "scripts/run_cqe06_cqe11_judge5_round18.py",
        "extrac_CQE/cqe_extract.py",
        "extrac_CQE/cqe_extract_common.py",
        "cqe_eval/evidence.py",
        "cqe_eval/pair_judge.py",
        "cqe_eval/questionnaire.py",
        "cqe_eval/judge5_reporting.py",
        "metadata/CQE15_450_declarative_catalog.json",
        "metadata/CQE15_150_item_map.csv",
        "CQE_Expert_Questionnaire_15x10_OC_EN.md",
        "prompts/CQE15_prompts.md",
        "metadata/CQE15_metadata.json",
    )
    return {name: sha(ROOT / name) for name in names}


def scope_check(scope: dict[str, Any]) -> None:
    expected = {
        "tasks": list(TASKS), "runs": [1, 2, 3, 4, 5], "judges": [1, 2, 3, 4, 5],
        "model": MODEL, "temperature": 0, "reasoning_effort": REASONING,
        "max_completion_tokens": MAX_TOKENS,
    }
    for key, value in expected.items():
        if scope.get(key) != value:
            raise ValueError(f"Scope mismatch for {key}: expected {value!r}, got {scope.get(key)!r}")


def _bundle(task: str, run: str, common_root: Path, system: str, expected_items: list[tuple[str, str]]):
    return build_evidence(
        task, common_root / system / f"run{run}" / task,
        common_root / system / f"run{run}" / task, run, 40000, expected_items,
        ROOT / "metadata" / "CQE15_150_item_map.csv",
    )


def _common_manifest_rows(common_root: Path, system: str) -> list[dict[str, str]]:
    manifest = common_root / system / "extraction_manifest.csv"
    rows = read_csv(manifest)
    expected = {(task, run) for task in TASKS for run in RUNS}
    actual = {(str(row.get("task_id")), str(row.get("run_id"))) for row in rows}
    if actual != expected or len(rows) != 10:
        raise RuntimeError(f"{system}: common extraction manifest must contain exactly CQE06/CQE11 × five runs")
    for row in rows:
        task, run = str(row["task_id"]), str(row["run_id"])
        target = common_root / system / f"run{run}" / task
        for name in ("evidence_index.md", "extraction_meta.json", "calculation_ledger.csv"):
            if not (target / name).is_file():
                raise RuntimeError(f"{system}/{task}/run{run}: missing {name}")
        meta = json.loads((target / "extraction_meta.json").read_text(encoding="utf-8-sig"))
        if str(meta.get("task_id")) != task or str(meta.get("run_id")) != run or int(meta.get("max_chars", 0)) != 40000:
            raise RuntimeError(f"{system}/{task}/run{run}: invalid common extraction metadata")
    return rows


def load_jobs(output: Path, common_root: Path, *, write_evidence: bool = True) -> tuple[list[PairJudgeJob], dict, dict, list[dict[str, str]], list[dict[str, str]], list[dict[str, str]]]:
    rubrics = parse_questionnaire(ROOT / "CQE_Expert_Questionnaire_15x10_OC_EN.md")
    prompts = parse_prompts(ROOT / "prompts/CQE15_prompts.md")
    if set(rubrics) != {"CQE01", "CQE02", "CQE03", "CQE04", "CQE05", "CQE06", "CQE07", "CQE08", "CQE09", "CQE10", "CQE11", "CQE12", "CQE13", "CQE14", "CQE15"}:
        raise RuntimeError("Current 15-task questionnaire mismatch")
    if set(prompts) != set(rubrics):
        raise RuntimeError("Current task prompt set mismatch")
    common_rows = {system: _common_manifest_rows(common_root, system) for system in SYSTEMS}
    pairs = read_csv(output / "pairing_manifest_10rows.csv")
    by_pair = {(str(row.get("task_id")), str(row.get("run_id"))): row for row in pairs}
    if len(pairs) != 10 or len(by_pair) != 10 or set(by_pair) != {(task, run) for task in TASKS for run in RUNS}:
        raise RuntimeError("Selected pairing manifest must contain exactly ten CQE06/CQE11 task-run rows")
    qdig = sha(ROOT / "CQE_Expert_Questionnaire_15x10_OC_EN.md")
    pdig = sha(ROOT / "prompts/CQE15_prompts.md")
    mdig = sha(ROOT / "metadata/CQE15_metadata.json")
    pairdig = sha(output / "pairing_manifest_10rows.csv")
    jdig = make_pair_judge_config_digest(MODEL, TEMPERATURE, REASONING, MAX_TOKENS)
    jobs: list[PairJudgeJob] = []
    rows: list[dict[str, str]] = []
    evidence: list[dict[str, str]] = []
    seen: set[tuple[str, str, str]] = set()
    for run in RUNS:
        for task in TASKS:
            pair = by_pair[(task, run)]
            if pair.get("pair_id") != f"{task}__run{run}__judge1" or {pair.get("candidate_A_system"), pair.get("candidate_B_system")} != set(SYSTEMS):
                raise RuntimeError(f"Blocked A/B mapping invalid for {task}/run{run}")
            expected = [(item.item_id, item.question) for item in rubrics[task].items]
            bundles = {system: _bundle(task, run, common_root, system, expected) for system in SYSTEMS}
            for system, bundle in bundles.items():
                key = (system, run, task)
                if key in seen:
                    continue
                seen.add(key)
                path = output / "paired_eval" / "evidence" / system / f"run{run}" / f"{task}.md"
                text = md_text(bundle)
                if write_evidence:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(text, encoding="utf-8")
                elif not path.is_file() or path.read_text(encoding="utf-8") != text:
                    raise RuntimeError(f"Stored evidence body/hash mismatch: {system}/run{run}/{task}")
                evidence.append({
                    "path": str(path.relative_to(output)).replace("\\", "/"),
                    "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                    "display_digest": display_digest(bundle),
                    "source_bundle_digest": bundle.digest,
                    "source_index_digest": bundle.extra_digest,
                })
            for judge in JUDGES:
                job = PairJudgeJob(
                    f"{task}__run{run}__judge{judge}", task, run, judge,
                    pair["candidate_A_system"], pair["candidate_B_system"],
                    bundles[pair["candidate_A_system"]], bundles[pair["candidate_B_system"]],
                    qdig, pdig, mdig, jdig, pairdig,
                )
                jobs.append(job)
                rows.append({
                    "pair_id": job.pair_id, "job_id": job.pair_id, "task_id": task, "run_id": run,
                    "judge_id": str(judge), "base_pair_id": f"{task}__run{run}__judge1",
                    "candidate_A_system": job.candidate_a_system, "candidate_B_system": job.candidate_b_system,
                    "candidate_A_digest": display_digest(job.candidate_a), "candidate_B_digest": display_digest(job.candidate_b),
                    "candidate_A_source_bundle_digest": job.candidate_a.digest, "candidate_B_source_bundle_digest": job.candidate_b.digest,
                    "candidate_A_extra_digest": job.candidate_a.extra_digest, "candidate_B_extra_digest": job.candidate_b.extra_digest,
                    "questionnaire_digest": qdig, "prompt_digest": pdig, "metadata_digest": mdig,
                    "judge_config_digest": jdig, "pairing_manifest_digest": pairdig,
                    "user_prompt_digest": hashlib.sha256(build_pair_user_prompt(job, rubrics[task], prompts[task]).encode()).hexdigest(),
                })
    if len(jobs) != 50 or len(rows) != 50 or len(evidence) != 20:
        raise RuntimeError("Selected protocol must construct 20 evidence views and 50 jobs")
    return jobs, rubrics, prompts, rows, evidence, [row for system in SYSTEMS for row in common_rows[system]]


def _validate_stored_preparation(output: Path, common_root: Path, scope: dict[str, Any]) -> tuple[list[PairJudgeJob], dict, dict, list[dict[str, str]], dict[str, Any]]:
    config_path = output / "paired_eval" / "run_config.json"
    config = json.loads(config_path.read_text(encoding="utf-8-sig"))
    if config.get("jobs") != 50 or tuple(config.get("included_tasks", ())) != TASKS:
        raise RuntimeError("Stored selected run configuration has the wrong scope")
    if config.get("scope_sha256") != sha(output / "scope_manifest.json"):
        raise RuntimeError("Stored scope manifest digest mismatch")
    locked = {
        "model": MODEL, "base_url": BASE_URL, "temperature": TEMPERATURE,
        "reasoning_effort": REASONING, "max_completion_tokens": MAX_TOKENS,
        "timeout_seconds": TIMEOUT, "max_concurrency": 1,
        "physical_runs": 5, "judge_replicas_per_task_run": 5,
        "base_pairs": 10, "candidate_item_judgments_if_complete": 1000,
        "item_means_if_complete": 200,
    }
    if any(config.get(key) != value for key, value in locked.items()):
        raise RuntimeError("Stored selected run configuration does not match locked protocol parameters")
    if config.get("source_code_sha256") != code_guard():
        raise RuntimeError("Source/code guard mismatch; do not resume with altered code")
    jobs, rubrics, prompts, rows, evidence, common_rows = load_jobs(output, common_root, write_evidence=False)
    manifest = output / "paired_eval" / "audit" / "judge5_job_manifest_50rows.csv"
    stored_rows = read_csv(manifest)
    if stored_rows != rows:
        raise RuntimeError("Stored 50-job manifest rows differ from current reconstructed rows")
    if config.get("job_manifest_sha256") != sha(manifest):
        raise RuntimeError("Stored 50-job manifest digest mismatch")
    semantic = hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()
    if semantic != config.get("semantic_job_digest"):
        raise RuntimeError("Reconstructed 50-job semantic manifest differs from stored prepared input")
    if evidence != config.get("evidence_files"):
        raise RuntimeError("Current 20 evidence file hashes/digests differ from stored preparation")
    common_digest = hashlib.sha256(json.dumps(common_rows, sort_keys=True).encode()).hexdigest()
    if common_digest != config.get("common_manifest_digest"):
        raise RuntimeError("Current common extraction manifests differ from stored preparation")
    return jobs, rubrics, prompts, rows, config


def _strict_cached(jobs: list[PairJudgeJob], rubrics: dict, prompts: dict, raw: Path) -> int:
    by_id = {job.pair_id: job for job in jobs}
    response_ids: set[str] = set()
    paths = sorted(raw.glob("*.json")) if raw.is_dir() else []
    for path in paths:
        row = json.loads(path.read_text(encoding="utf-8-sig"))
        job = by_id.get(str(row.get("pair_id")))
        if job is None or path.name != f"{job.pair_id}.json":
            raise RuntimeError(f"Unexpected raw response cache file: {path.name}")
        expected = dict(_cache_expected(job, rubrics[job.task_id], prompts[job.task_id]))
        if any(row.get(key) != value for key, value in expected.items()):
            raise RuntimeError(f"Cached response inputs mismatch: {path.name}")
        if parse_json_content(str(row.get("raw_content", ""))) != row.get("result"):
            raise RuntimeError(f"Cached response raw/result mismatch: {path.name}")
        validate_pair_result(row["result"], rubrics[job.task_id], job.task_id, job.run_id)
        response_id = row.get("response_id")
        if not isinstance(response_id, str) or not response_id.strip() or response_id in response_ids:
            raise RuntimeError(f"Cached response_id missing or non-unique: {path.name}")
        response_ids.add(response_id)
    return len(paths)


class Monitor:
    def __init__(self, trace: Path, output: Path):
        self.trace, self.output, self.lock = trace, output, threading.Lock()
        self.path = trace.parent / "monitor_status.json"
        self.data = {
            "state": "PREPARING", "pid": os.getpid(), "created_at": now(),
            "expected_jobs": 50, "successful_records": 0, "active_job": None,
            "actual_attempts": 0, "failed_attempts": 0, "exception": None,
        }

    def update(self, **changes: Any) -> None:
        with self.lock:
            self.data.update(changes)
            requests = self.trace / "actual" / "request_payloads"
            attempts = self.trace / "actual" / "judge_attempts"
            self.data.update(
                heartbeat_at=now(),
                successful_records=len(list((self.output / "paired_eval" / "raw_judge_responses").glob("*.json"))),
                actual_attempts=len(list(requests.glob("*.json"))) if requests.is_dir() else 0,
                failed_attempts=sum(
                    json.loads(path.read_text(encoding="utf-8-sig")).get("outcome") == "failed"
                    for path in attempts.glob("*.json")
                ) if attempts.is_dir() else 0,
            )
            dump(self.path, self.data)


def _load_env(path: Path) -> str:
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.removeprefix("export ").strip().split("=", 1)
            os.environ[key.strip()] = value.strip().strip("\"'")
    key = next((os.environ.get(name) for name in ("LLM_API_KEY", "CHATANYWHERE_API_KEY", "OPENAI_API_KEY") if os.environ.get(name)), None)
    if not key:
        raise RuntimeError("No authorized API key in the supplied environment file")
    return key


def prepare(output: Path, trace: Path, common_root: Path, pair_manifest: Path, scope_path: Path) -> dict[str, Any]:
    if not common_root.is_dir() or common_root != (output / "common_extract").resolve():
        raise ValueError("Round18 common root must be the prepared output/common_extract directory")
    if trace.exists():
        raise FileExistsError(f"Trace output must be fresh: {trace}")
    if (output / "paired_eval").exists() or (output / "pairing_manifest_10rows.csv").exists():
        raise FileExistsError("Prepared paired evaluation already exists; use --run or a fresh output")
    scope = json.loads(scope_path.read_text(encoding="utf-8-sig"))
    scope_check(scope)
    output.mkdir(parents=True, exist_ok=True)
    stored_scope = output / "scope_manifest.json"
    stored_scope.write_text(json.dumps(scope, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    source_pairs = [row for row in read_csv(pair_manifest) if row.get("task_id") in TASKS and str(row.get("run_id")) in RUNS]
    if len(source_pairs) != 10:
        raise RuntimeError("Full pairing manifest did not yield 10 selected rows")
    write_csv(output / "pairing_manifest_10rows.csv", source_pairs)
    jobs, rubrics, prompts, rows, evidence, common_rows = load_jobs(output, common_root)
    audit = output / "paired_eval" / "audit"
    write_csv(audit / "judge5_job_manifest_50rows.csv", rows)
    write_csv(audit / "judge5_base_pair_manifest_10rows.csv", source_pairs)
    (output / "paired_eval" / "raw_judge_responses").mkdir(parents=True)
    semantic = hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()
    common_digest = hashlib.sha256(json.dumps(common_rows, sort_keys=True).encode()).hexdigest()
    config = {
        "protocol": "CQE06/CQE11 paired Judge5 selected 50 live evaluation",
        "state": "PREPARED", "prepared_only": True, "llm_scoring_performed": False, "api_calls_made": 0,
        "systems": list(SYSTEMS), "included_tasks": list(TASKS), "physical_runs": 5,
        "judge_replicas_per_task_run": 5, "base_pairs": 10, "jobs": 50,
        "candidate_item_judgments_if_complete": 1000, "item_means_if_complete": 200,
        "model": MODEL, "base_url": BASE_URL, "temperature": TEMPERATURE, "reasoning_effort": REASONING,
        "max_completion_tokens": MAX_TOKENS, "timeout_seconds": TIMEOUT, "max_concurrency": 1,
        "raw_response_count": 0, "source_code_sha256": code_guard(),
        "scope_sha256": sha(stored_scope), "semantic_job_digest": semantic,
        "common_manifest_digest": common_digest, "evidence_files": evidence,
        "job_manifest": "paired_eval/audit/judge5_job_manifest_50rows.csv",
        "job_manifest_sha256": sha(audit / "judge5_job_manifest_50rows.csv"),
    }
    dump(output / "paired_eval" / "run_config.json", config)
    plans = [{
        "pair_id": job.pair_id,
        "user_prompt_digest": row["user_prompt_digest"],
        "payload": build_pair_request_payload(MODEL, TEMPERATURE, MAX_TOKENS, REASONING, build_pair_user_prompt(job, rubrics[job.task_id], prompts[job.task_id])),
    } for job, row in zip(jobs, rows)]
    dump(trace / "dry_plan_manifest.json", {
        "jobs": 50, "views": 20, "api_calls_made": 0,
        "semantic_job_digest": semantic,
        "evidence_file_digest": hashlib.sha256(json.dumps(evidence, sort_keys=True).encode()).hexdigest(),
        "request_plan_digest": hashlib.sha256(json.dumps(plans, sort_keys=True).encode()).hexdigest(),
    })
    for plan in plans:
        dump(trace / "dry_plan" / "request_payloads" / f"{plan['pair_id']}.json", plan)
    Monitor(trace, output).update(state="PREPARED", semantic_job_digest=semantic)
    return config


def run(output: Path, trace: Path, common_root: Path, env: Path) -> None:
    scope = json.loads((output / "scope_manifest.json").read_text(encoding="utf-8-sig"))
    scope_check(scope)
    jobs, rubrics, prompts, rows, config = _validate_stored_preparation(output, common_root, scope)
    raw = output / "paired_eval" / "raw_judge_responses"
    lock = trace / "runner.lock"
    try:
        lock.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump({"pid": os.getpid(), "created_at": now(), "output": str(output)}, handle, ensure_ascii=False)
        key = _load_env(env)
        monitor = Monitor(trace, output)
        monitor.update(state="RUNNING", active_job=None)
        judge = PairJudge(
            key, BASE_URL, MODEL, TEMPERATURE, REASONING, 1, TIMEOUT, MAX_TOKENS,
            trace / "actual" / "judge_attempts", trace / "actual" / "request_payloads",
            frozenset({401, 402, 403, 404}),
        )
        for job in jobs:
            monitor.update(state="RUNNING", active_job=job.pair_id, cached_records=_strict_cached(jobs, rubrics, prompts, raw))
            asyncio.run(score_all_pairs([job], rubrics, prompts, judge, raw, failure_audit_dir=trace / "actual" / "judge_failures"))
            _strict_cached(jobs, rubrics, prompts, raw)
        responses = [json.loads((raw / f"{job.pair_id}.json").read_text(encoding="utf-8-sig")) for job in jobs]
        summary = write_judge5_reports(output / "paired_eval", responses, rubrics, rows, task_ids=TASKS)
        config.update(state="COMPLETE", prepared_only=False, llm_scoring_performed=True,
                      raw_response_count=50,
                      api_calls_made=len(list((trace / "actual" / "request_payloads").glob("*.json"))),
                      summary=summary)
        dump(output / "paired_eval" / "run_config.json", config)
        monitor.update(state="COMPLETE", active_job=None, successful_records=50)
    except Exception as exc:
        config_path = output / "paired_eval" / "run_config.json"
        config = json.loads(config_path.read_text(encoding="utf-8-sig"))
        config.update(state="NEEDS_ATTENTION", raw_response_count=len(list(raw.glob("*.json"))))
        dump(config_path, config)
        Monitor(trace, output).update(state="NEEDS_ATTENTION", exception=f"{type(exc).__name__}: {exc}", active_job=None)
        raise
    finally:
        lock.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Prepare or run exactly CQE06/CQE11 × five run × five Judge5 jobs.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", action="store_true")
    mode.add_argument("--run", action="store_true")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--trace-output", required=True, type=Path)
    parser.add_argument("--common-root", required=True, type=Path)
    parser.add_argument("--pairing-manifest", required=True, type=Path)
    parser.add_argument("--scope-manifest", type=Path)
    parser.add_argument("--env-file", type=Path)
    args = parser.parse_args()
    output, trace, common = args.output.resolve(), args.trace_output.resolve(), args.common_root.resolve()
    if args.prepare:
        if args.scope_manifest is None:
            raise RuntimeError("--prepare requires --scope-manifest")
        config = prepare(output, trace, common, args.pairing_manifest.resolve(), args.scope_manifest.resolve())
        print(json.dumps({"status": "PREPARED", "jobs": 50, "views": 20, "api_calls_made": 0, "output": str(output)}, ensure_ascii=False))
    else:
        if args.env_file is None:
            raise RuntimeError("--run requires --env-file")
        run(output, trace, common, args.env_file.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
