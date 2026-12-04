from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import os
import shutil
import tempfile
import zipfile
from pathlib import Path

from .config import EvalConfig
from .discovery import discover
from .evidence import build_evidence, write_bundle
from .llm_judge import Judge, JudgeJob, make_judge_config_digest, score_all
from .questionnaire import parse_prompts, parse_questionnaire
from .reporting import write_all_reports


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_env_file(path: Path | None) -> None:
    if path is None:
        return
    if not path.is_file():
        raise FileNotFoundError(f"Environment file not found: {path}")
    for raw_line in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.lower().startswith("export "):
            line = line[7:].lstrip()
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        if key:
            # Explicit .env is authoritative for this run, even if the parent
            # Jupyter/PowerShell process already has stale values.
            os.environ[key] = value


def maybe_unzip(path: Path) -> tuple[Path, Path | None]:
    if path.is_dir():
        return path, None
    if path.suffix.lower() != ".zip":
        raise ValueError("dataset must be a directory or zip")
    temporary = Path(tempfile.mkdtemp(prefix="sqt_eval_"))
    base = temporary.resolve()
    with zipfile.ZipFile(path) as archive:
        for member in archive.infolist():
            target = (temporary / member.filename).resolve()
            if base != target and base not in target.parents:
                raise ValueError(f"Unsafe zip member: {member.filename}")
        archive.extractall(temporary)
    children = [child for child in temporary.iterdir() if child.is_dir()]
    return (children[0] if len(children) == 1 else temporary), temporary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Score SQT artifacts with the mandatory extrac_SQT evidence adapter."
    )
    parser.add_argument("--dataset", required=True, type=Path)
    parser.add_argument("--extra-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--questionnaire", type=Path)
    parser.add_argument("--prompts", type=Path)
    parser.add_argument("--source-workbook", type=Path)
    parser.add_argument("--env-file", type=Path)
    parser.add_argument("--model")
    parser.add_argument("--base-url")
    parser.add_argument("--evidence-char-limit", type=int)
    parser.add_argument("--judge-repeats", type=int)
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    config = EvalConfig()
    package_root = Path(__file__).resolve().parents[1]
    load_env_file(args.env_file.resolve() if args.env_file else None)
    questionnaire_path = (args.questionnaire or package_root / config.questionnaire).resolve()
    prompts_path = (args.prompts or package_root / config.prompts).resolve()
    source_workbook = (
        args.source_workbook
        or package_root / "SQT_ORCACLAW_7_Questions.xlsx"
    ).resolve()
    extra_root = args.extra_root.resolve()
    output = args.output.resolve()
    # Configuration precedence is intentionally ENV-FIRST. The user may switch
    # relay/provider/model by editing .env without touching code or notebooks.
    model = (
        os.environ.get("SQT_JUDGE_MODEL")
        or os.environ.get("UQE_JUDGE_MODEL")
        or args.model
        or config.model
    )
    base_url = (
        os.environ.get("LLM_BASE_URL")
        or os.environ.get("CHATANYWHERE_BASE_URL")
        or args.base_url
        or config.base_url
    )
    char_limit = args.evidence_char_limit or config.evidence_char_limit
    judge_repeats = args.judge_repeats or config.judge_repeats
    if judge_repeats < 2:
        raise ValueError("--judge-repeats must be at least 2 for mean/SD reporting")
    if char_limit < 12000:
        raise ValueError("--evidence-char-limit must be at least 12000")

    rubrics = parse_questionnaire(questionnaire_path)
    prompts = parse_prompts(prompts_path)
    if set(prompts) != set(rubrics):
        raise ValueError(f"Prompt/rubric task mismatch: {sorted(set(rubrics) ^ set(prompts))}")
    questionnaire_digest = sha256_file(questionnaire_path)
    prompt_digest = sha256_file(prompts_path)
    config_digest = make_judge_config_digest(
        model,
        base_url,
        config.temperature,
        config.reasoning_effort,
        config.max_completion_tokens,
    )

    dataset_root: Path
    temporary: Path | None
    dataset_root, temporary = maybe_unzip(args.dataset.resolve())
    try:
        runs = discover(dataset_root)
        evidence_root = output / "evidence"
        jobs: list[JudgeJob] = []
        base_job_count = 0
        extra_versions: set[str] = set()
        for run_id, mapping in sorted(runs.items()):
            for task_id, task_root in sorted(mapping.items()):
                extra_dir = extra_root / f"run{run_id}" / task_id
                bundle = build_evidence(task_id, task_root, extra_dir, run_id, char_limit)
                extra_versions.add(bundle.extra_schema_version)
                write_bundle(evidence_root / f"run{run_id}" / f"{task_id}.md", bundle)
                base_job_count += 1
                for judge_repeat in range(1, judge_repeats + 1):
                    jobs.append(
                        JudgeJob(
                            task_id,
                            str(run_id),
                            bundle,
                            questionnaire_digest,
                            prompt_digest,
                            config_digest,
                            judge_repeat,
                        )
                    )

        items_per_task = len(next(iter(rubrics.values())).items)
        manifest = {
            "protocol": f"SQT selected-7 binary completion questionnaire; {judge_repeats} independent LLM judge repeats",
            "score_domain": [0, 1, "N/A"],
            "evidence_mode": "with_extrac_sqt",
            "dataset": str(args.dataset.resolve()),
            "extra_root": str(extra_root),
            "output": str(output),
            "runs": sorted(runs),
            "base_task_run_units": base_job_count,
            "judge_repeats": judge_repeats,
            "jobs": len(jobs),
            "items_per_task": items_per_task,
            "items": len(jobs) * items_per_task,
            "questionnaire": str(questionnaire_path),
            "questionnaire_digest": questionnaire_digest,
            "prompts": str(prompts_path),
            "prompt_digest": prompt_digest,
            "source_workbook": str(source_workbook) if source_workbook.is_file() else None,
            "source_workbook_digest": sha256_file(source_workbook) if source_workbook.is_file() else None,
            "evidence_char_limit": char_limit,
            "model": model,
            "base_url": base_url,
            "temperature": config.temperature,
            "reasoning_effort": config.reasoning_effort,
            "max_completion_tokens": config.max_completion_tokens,
            "judge_config_digest": config_digest,
            "evaluator_version": config.evaluator_version,
            "extrac_sqt_versions": sorted(extra_versions),
        }
        output.mkdir(parents=True, exist_ok=True)
        (output / "run_config.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        if args.dry_run:
            print(json.dumps(manifest, ensure_ascii=False, indent=2))
            return 0

        api_key = (
            os.environ.get("LLM_API_KEY")
            or os.environ.get("CHATANYWHERE_API_KEY")
            or os.environ.get("OPENAI_API_KEY")
        )
        if not api_key:
            raise RuntimeError(
                "Set LLM_API_KEY (or a legacy key variable), or pass --env-file containing it"
            )
        judge = Judge(
            api_key,
            base_url,
            model,
            config.temperature,
            config.reasoning_effort,
            config.max_concurrency,
            config.timeout_seconds,
            config.max_completion_tokens,
        )
        responses = asyncio.run(
            score_all(jobs, rubrics, prompts, judge, output / "raw_judge_responses")
        )
        summary = write_all_reports(output, responses, rubrics)
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0
    finally:
        if temporary is not None:
            shutil.rmtree(temporary, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
