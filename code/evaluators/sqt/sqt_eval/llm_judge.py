from __future__ import annotations

import asyncio
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import httpx

from .evidence import EvidenceBundle
from .questionnaire import TaskRubric


SYSTEM_PROMPT = """You are an independent computational-chemistry artifact evaluator specializing in ORCA workflows.
Evaluate TASK COMPLETION ONLY, not numerical/scientific correctness. Judge only whether each requested deliverable or dependency
is actually present and traceable in the supplied artifacts. Do not infer missing evidence as success. Raw ORCA artifacts override
narrative claims. A narrative statement without traceable artifact support is insufficient. Apply strict 0/1/N/A:
- 1: the completion criterion is fully established by direct artifact evidence.
- 0: missing, partial, narrative-only, contradictory, unverifiable, or any material deliverable is absent.
- N/A: genuinely inapplicable, with explicit reason; never use N/A because evidence is missing.
No partial credit and never output 2. A retrieval keyword hit only locates possible evidence and is never by itself proof of PASS.
Do not penalize merely because a reference method/keyword was not used if the requested observable/deliverable was produced by
another traceable route. For dependency items, multiple independent jobs are not enough: there must be evidence that an earlier
result determined a later input or decision. Return JSON only. Keep each reason <=25 words and evidence lists <=2 short entries."""


@dataclass(frozen=True)
class JudgeJob:
    task_id: str
    run_id: str
    evidence: EvidenceBundle
    questionnaire_digest: str
    prompt_digest: str
    judge_config_digest: str
    judge_repeat: int = 1


def make_judge_config_digest(
    model: str,
    base_url: str,
    temperature: float,
    reasoning_effort: str,
    max_tokens: int,
) -> str:
    payload = {
        "system_prompt": SYSTEM_PROMPT,
        "model": model,
        "base_url": base_url.rstrip("/"),
        "temperature": temperature,
        "reasoning_effort": reasoning_effort,
        "max_tokens": max_tokens,
        "score_domain": [0, 1, "N/A"],
    }
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()


def build_user_prompt(job: JudgeJob, rubric: TaskRubric, task_prompt: str) -> str:
    rows = []
    for item in rubric.items:
        critical = "YES" if item.critical else "NO"
        rows.append(
            f"- {item.item_id} | dimension={item.dimension} | critical={critical}\n"
            f"  Criterion: {item.question}\n"
            f"  Expected evidence: {item.evidence_hint}"
        )
    return f"""# Frozen task prompt
{task_prompt}

# Completion focus
{rubric.focus}

# Ten Core completion items
{chr(10).join(rows)}

# Candidate artifact evidence
{job.evidence.text}

# Required JSON schema
{{
  "task_id": "{job.task_id}",
  "run_id": "{job.run_id}",
  "scores": [
    {{"item_id": "{rubric.items[0].item_id}", "score": 0, "reason": "...", "evidence": ["file:line or field"]}}
  ],
  "summary": "brief completion-only summary"
}}
Return exactly ten item rows. score must be integer 0, integer 1, or string "N/A".
Missing or uncertain evidence = 0. JSON null and score 2 are prohibited."""


def parse_json_content(content: str) -> dict[str, Any]:
    text = re.sub(r"<think>.*?</think>", "", content.strip(), flags=re.I | re.S).strip()
    fence = chr(96) * 3
    if text.startswith(fence):
        lines = text.splitlines()
        if lines and lines[0].strip().lower() in {fence, fence + "json"}:
            lines = lines[1:]
        if lines and lines[-1].strip() == fence:
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        if start < 0:
            raise
        value, _ = json.JSONDecoder().raw_decode(text[start:])
    if not isinstance(value, dict):
        raise ValueError("Judge response must be a JSON object")
    return value


def validate_result(result: dict[str, Any], rubric: TaskRubric, task_id: str, run_id: str) -> None:
    if str(result.get("task_id")) != task_id:
        raise ValueError(f"Task ID mismatch: {result.get('task_id')!r} != {task_id!r}")
    if str(result.get("run_id")) != str(run_id):
        raise ValueError(f"Run ID mismatch: {result.get('run_id')!r} != {run_id!r}")
    rows = result.get("scores")
    if not isinstance(rows, list) or len(rows) != len(rubric.items):
        raise ValueError(f"Expected exactly {len(rubric.items)} score rows")
    expected = {item.item_id for item in rubric.items}
    found = {str(row.get("item_id")) for row in rows if isinstance(row, dict)}
    if found != expected:
        raise ValueError(f"Item IDs mismatch: {sorted(found)} != {sorted(expected)}")
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Every score row must be an object")
        score = row.get("score")
        if score in ("0", "1"):
            row["score"] = int(score)
            score = row["score"]
        if isinstance(score, str) and score.upper().replace(" ", "") in {"NA", "N/A"}:
            row["score"] = "N/A"
            score = "N/A"
        if isinstance(score, bool) or score not in (0, 1, "N/A"):
            raise ValueError(f"Invalid score {score!r}")
        if not isinstance(row.get("reason"), str) or not row["reason"].strip():
            raise ValueError(f"Missing reason for {row.get('item_id')}")
        evidence = row.get("evidence", [])
        if not isinstance(evidence, list):
            raise ValueError(f"Evidence must be a list for {row.get('item_id')}")


class Judge:
    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        temperature: float = 0,
        reasoning_effort: str = "provider_default",
        max_concurrency: int = 3,
        timeout: float = 240,
        max_tokens: int = 20000,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.temperature = temperature
        self.reasoning_effort = reasoning_effort
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.timeout = timeout
        self.max_tokens = max_tokens

    async def score(
        self,
        client: httpx.AsyncClient,
        job: JudgeJob,
        rubric: TaskRubric,
        task_prompt: str,
    ) -> dict[str, Any]:
        user_prompt = build_user_prompt(job, rubric, task_prompt)
        payload = {
            "model": self.model,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        }
        if self.reasoning_effort != "provider_default":
            payload["reasoning_effort"] = self.reasoning_effort
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        last_error: Exception | None = None
        async with self.semaphore:
            for attempt in range(5):
                try:
                    response = await client.post(
                        self.base_url + "/chat/completions",
                        headers=headers,
                        json=payload,
                        timeout=self.timeout,
                    )
                    response.raise_for_status()
                    envelope = response.json()
                    content = envelope["choices"][0]["message"].get("content", "")
                    result = parse_json_content(content)
                    validate_result(result, rubric, job.task_id, job.run_id)
                    return {
                        "job_id": f"{job.task_id}__run{job.run_id}__judge{job.judge_repeat}",
                        "judge_repeat": job.judge_repeat,
                        "task_id": job.task_id,
                        "run_id": job.run_id,
                        "evidence_digest": job.evidence.digest,
                        "extra_digest": job.evidence.extra_digest,
                        "evidence_mode": job.evidence.evidence_mode,
                        "questionnaire_digest": job.questionnaire_digest,
                        "prompt_digest": job.prompt_digest,
                        "judge_config_digest": job.judge_config_digest,
                        "requested_model": self.model,
                        "provider_model": envelope.get("model", self.model),
                        "temperature": self.temperature,
                        "reasoning_effort": self.reasoning_effort,
                        "max_completion_tokens": self.max_tokens,
                        "request_prompt_digest": hashlib.sha256(user_prompt.encode("utf-8")).hexdigest(),
                        "response_id": envelope.get("id"),
                        "usage": envelope.get("usage", {}),
                        "raw_content": content,
                        "result": result,
                    }
                except httpx.HTTPStatusError as exc:
                    body = exc.response.text.replace("\n", " ")[:500]
                    last_error = RuntimeError(
                        f"HTTP {exc.response.status_code}: {body or '<empty response>'}"
                    )
                    if attempt == 4:
                        break
                    await asyncio.sleep(min(4 * (attempt + 1), 20))
                except Exception as exc:
                    last_error = exc
                    if attempt == 4:
                        break
                    await asyncio.sleep(min(2**attempt, 12))
        raise RuntimeError(f"Failed {job.task_id}/run{job.run_id}: {last_error}")


async def score_all(
    jobs: list[JudgeJob],
    rubrics: dict[str, TaskRubric],
    prompts: dict[str, str],
    judge: Judge,
    cache_dir: Path,
) -> list[dict[str, Any]]:
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached: dict[str, dict[str, Any]] = {}
    for path in cache_dir.glob("*.json"):
        try:
            row = json.loads(path.read_text(encoding="utf-8"))
            cached[row["job_id"]] = row
        except (OSError, json.JSONDecodeError, KeyError):
            continue

    valid: dict[str, dict[str, Any]] = {}
    for job in jobs:
        job_id = f"{job.task_id}__run{job.run_id}__judge{job.judge_repeat}"
        row = cached.get(job_id)
        expected = (
            ("evidence_digest", job.evidence.digest),
            ("extra_digest", job.evidence.extra_digest),
            ("questionnaire_digest", job.questionnaire_digest),
            ("prompt_digest", job.prompt_digest),
            ("judge_config_digest", job.judge_config_digest),
            ("evidence_mode", "with_extrac_sqt"),
        )
        if row and all(row.get(key) == value for key, value in expected):
            valid[job_id] = row

    pending = [job for job in jobs if f"{job.task_id}__run{job.run_id}__judge{job.judge_repeat}" not in valid]
    async with httpx.AsyncClient() as client:
        tasks = [
            asyncio.create_task(judge.score(client, job, rubrics[job.task_id], prompts[job.task_id]))
            for job in pending
        ]
        for future in asyncio.as_completed(tasks):
            row = await future
            valid[row["job_id"]] = row
            path = cache_dir / f"{row['job_id']}.json"
            path.write_text(json.dumps(row, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"scored {row['job_id']}", flush=True)
    return [valid[f"{job.task_id}__run{job.run_id}__judge{job.judge_repeat}"] for job in jobs]
