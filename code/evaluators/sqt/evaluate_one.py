"""Evaluate one archived SQT evidence bundle with exactly one API request."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

import httpx
from dotenv import dotenv_values
from sqt_eval.evidence import EvidenceBundle
from sqt_eval.llm_judge import SYSTEM_PROMPT, JudgeJob, build_user_prompt, parse_json_content, validate_result
from sqt_eval.questionnaire import parse_questionnaire, parse_prompts

ROOT = Path(__file__).resolve().parents[3]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=[f"SQT{i:02d}" for i in range(1, 8)], default="SQT01")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--env-file", type=Path)
    parser.add_argument("--model")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.output.exists() or ROOT / "results" in args.output.resolve().parents:
        parser.error("Use a new output directory outside results/.")
    config = {**(dotenv_values(args.env_file) if args.env_file else {}), **os.environ}
    model = args.model or config.get("SQT_JUDGE_MODEL") or config.get("LLM_MODEL") or config.get("UQE_JUDGE_MODEL") or "deepseek-v4.1-flash"
    base = config.get("LLM_BASE_URL") or config.get("OPENAI_BASE_URL")
    key = config.get("LLM_API_KEY") or config.get("OPENAI_API_KEY")
    source = ROOT / "results/evaluation/sqt/evidence/run1" / f"{args.task}.md"
    evidence = EvidenceBundle(**json.loads(source.read_text(encoding="utf-8").splitlines()[1]))
    rubrics = parse_questionnaire(Path(__file__).parent / "SQT_Completion_Questionnaire_7x10_binary.md")
    prompts = parse_prompts(Path(__file__).parent / "prompts/SQT7_prompts.md")
    job = JudgeJob(args.task, "1", evidence, "", "", "", 1)
    prompt = build_user_prompt(job, rubrics[args.task], prompts[args.task])
    args.output.mkdir(parents=True)
    if args.dry_run:
        (args.output / "request.json").write_text(json.dumps({"model": model, "messages": [
            {"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": prompt}]}, indent=2), encoding="utf-8")
        print("PASS: one-task payload prepared; API calls: 0")
        return
    if not base or not key:
        parser.error("Set LLM_BASE_URL and LLM_API_KEY, or OPENAI_BASE_URL and OPENAI_API_KEY.")
    # No automatic retries: a failed request terminates this bounded demonstration.
    with httpx.Client(timeout=120) as client:
        response = client.post(base.rstrip("/") + "/chat/completions",
            headers={"Authorization": f"Bearer {key}"}, json={"model": model, "temperature": 0,
            "max_tokens": 8000, "messages": [{"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}]})
    response.raise_for_status()
    envelope = response.json()
    result = parse_json_content(envelope["choices"][0]["message"]["content"])
    validate_result(result, rubrics[args.task], args.task, "1")
    record = {"task": args.task, "api_calls": 1, "requested_model": model,
              "provider_model": envelope.get("model"), "usage": envelope.get("usage"),
              "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(), "result": result}
    (args.output / "judgment.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: record[k] for k in ["task", "api_calls", "requested_model", "provider_model", "usage"]}))


if __name__ == "__main__":
    main()
