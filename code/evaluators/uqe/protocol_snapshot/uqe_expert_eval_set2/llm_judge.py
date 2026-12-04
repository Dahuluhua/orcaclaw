from __future__ import annotations

import asyncio
import hashlib
import json
import random
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import httpx

from .evidence import EvidenceBundle
from .questionnaire import TaskRubric


SYSTEM_PROMPT = """You are an independent computational-chemistry evaluator specializing in ORCA workflows.
Evaluate only the supplied artifact evidence. The two candidates are anonymized and their order is randomized.
Do not infer missing evidence as success. Raw ORCA evidence overrides narrative claims. A report claim without a
traceable artifact is insufficient for a critical item. Apply the strict binary 0/1/N/A scale exactly:
- 1 (PASS): fully satisfied by direct artifact evidence across every required instance, with no material error.
- 0 (FAIL): missing, partially satisfied, a minority of instances failed, wrong, contradicted, unverifiable, or any material omission.
- N/A: genuinely inapplicable to this task, with an explicit reason. Never use N/A merely because evidence is missing.
There is no partial-credit score. Do not output 2. A criterion that would have received partial credit must receive 0.
For batch tasks, judge coverage across all requested molecules/structures, not a favorable example. Keep reasons concise,
cite filenames or exact extracted fields, and return JSON only. Limit each reason to 20 words and each evidence list to
at most two short entries. Do not rank candidates and do not force a winner."""


@dataclass(frozen=True)
class PairJob:
    pair_id: str
    task_id: str
    uqe_run: str
    candidate_a_system: str
    candidate_b_system: str
    candidate_a: EvidenceBundle
    candidate_b: EvidenceBundle
    judge_round: int = 1


def make_pair_job(
    task_id: str,
    uqe: EvidenceBundle,
    oc: EvidenceBundle,
    seed: int,
    uqe_is_a: bool | None = None,
    judge_round: int = 1,
) -> PairJob:
    if uqe_is_a is None:
        rng = random.Random(f"{seed}:{task_id}:{uqe.run_id}")
        uqe_is_a = rng.random() < 0.5
    if uqe_is_a:
        a, b = uqe, oc
    else:
        a, b = oc, uqe
    return PairJob(
        pair_id=f"{task_id}__UQErun{uqe.run_id}__judge{judge_round}",
        task_id=task_id,
        uqe_run=uqe.run_id,
        candidate_a_system=a.system,
        candidate_b_system=b.system,
        candidate_a=a,
        candidate_b=b,
        judge_round=judge_round,
    )


def build_user_prompt(job: PairJob, rubric: TaskRubric, task_prompt: str) -> str:
    rubric_lines = []
    for item in rubric.items:
        critical = "YES" if item.critical else "NO"
        rubric_lines.append(
            f"- {item.item_id} | dimension={item.dimension} | critical={critical}\n"
            f"  Criterion: {item.question}\n  Expected evidence: {item.evidence_hint}"
        )
    return f"""# Task being evaluated
{task_prompt}

# Expert focus
{rubric.focus}

# Ten Core questionnaire items
{chr(10).join(rubric_lines)}

# Candidate A artifact evidence
{job.candidate_a.text}

# Candidate B artifact evidence
{job.candidate_b.text}

# Required JSON schema
{{
  "task_id": "{job.task_id}",
  "scores": [
    {{
      "item_id": "{rubric.items[0].item_id}",
      "A": {{"score": 0, "reason": "...", "evidence": ["file or field"]}},
      "B": {{"score": 0, "reason": "...", "evidence": ["file or field"]}}
    }}
  ],
  "candidate_A_summary": "brief evidence-grounded summary",
  "candidate_B_summary": "brief evidence-grounded summary"
}}

Return exactly one entry for each of the ten item_ids. score must be integer 0 or 1, or string "N/A". Never output 2.
JSON null is prohibited. Missing, uncertain, or unverifiable evidence must receive 0, not null or N/A.
The top level MUST contain `task_id`, `scores`, `candidate_A_summary`, and `candidate_B_summary`.
Never use item_ids as top-level keys. Every entry inside `scores` MUST contain separate `A` and `B` objects;
never merge the two candidates into one score, even when their judgments are identical.
"""


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def request_fingerprint(
    job: PairJob,
    rubric: TaskRubric,
    task_prompt: str,
    judge: "ChatAnywhereJudge",
) -> str:
    """Hash the exact scoring protocol/request inputs that can change a judgment.

    pair_id is deliberately included so five independent repeats are separately cached even
    when repeat 1/3/5 happen to use byte-identical A/B prompts at temperature 0.
    """
    payload = {
        "pair_id": job.pair_id,
        "judge_round": job.judge_round,
        "model": judge.model,
        "temperature": judge.temperature,
        "max_tokens": judge.max_completion_tokens,
        "system_prompt": SYSTEM_PROMPT,
        "user_prompt": build_user_prompt(job, rubric, task_prompt),
    }
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return sha256_text(canonical)


class ChatAnywhereJudge:
    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        temperature: float,
        timeout_seconds: float,
        max_concurrency: int,
        max_completion_tokens: int,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.temperature = temperature
        self.timeout_seconds = timeout_seconds
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.max_completion_tokens = max_completion_tokens

    async def score_job(
        self,
        client: httpx.AsyncClient,
        job: PairJob,
        rubric: TaskRubric,
        task_prompt: str,
    ) -> dict[str, Any]:
        user_prompt = build_user_prompt(job, rubric, task_prompt)
        fingerprint = request_fingerprint(job, rubric, task_prompt, self)
        payload = {
            "model": self.model,
            "temperature": self.temperature,
            "max_tokens": self.max_completion_tokens,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        }
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        last_error: Exception | None = None
        async with self.semaphore:
            for attempt in range(5):
                try:
                    response = await client.post(
                        f"{self.base_url}/chat/completions",
                        headers=headers,
                        json=payload,
                        timeout=self.timeout_seconds,
                    )
                    response.raise_for_status()
                    envelope = response.json()
                    choice = envelope["choices"][0]
                    message = choice["message"]
                    content = message.get("content", "")
                    if not content.strip():
                        raise ValueError(
                            "empty content: "
                            f"finish_reason={choice.get('finish_reason')}, "
                            f"reasoning_chars={len(message.get('reasoning_content', '') or '')}"
                        )
                    result = parse_json_content(content)
                    if result == {}:
                        reasoning = message.get("reasoning_content", "") or ""
                        reasoning_tail = reasoning[-1200:].replace("\n", " ")
                        raise ValueError(
                            "empty JSON object in content; "
                            f"finish_reason={choice.get('finish_reason')}, reasoning_chars={len(reasoning)}, "
                            f"reasoning_tail={reasoning_tail}"
                        )
                    validate_result(result, rubric)
                    return {
                        "pair_id": job.pair_id,
                        "task_id": job.task_id,
                        "uqe_run": job.uqe_run,
                        "judge_round": job.judge_round,
                        "blind_map": {"A": job.candidate_a_system, "B": job.candidate_b_system},
                        "evidence_digest": {
                            "A": job.candidate_a.digest,
                            "B": job.candidate_b.digest,
                        },
                        "request_fingerprint": fingerprint,
                        "requested_model": self.model,
                        "temperature": self.temperature,
                        "model": envelope.get("model", self.model),
                        "usage": envelope.get("usage", {}),
                        "result": result,
                    }
                except (httpx.HTTPError, KeyError, ValueError, json.JSONDecodeError) as exc:
                    last_error = exc
                    if attempt == 4:
                        break
                    await asyncio.sleep(min(2 ** attempt, 12))
        raise RuntimeError(f"Failed {job.pair_id} after 5 attempts: {last_error}")


async def score_all(
    jobs: list[PairJob],
    rubrics: dict[str, TaskRubric],
    prompts: dict[str, str],
    judge: ChatAnywhereJudge,
    cache_dir: Path,
) -> list[dict[str, Any]]:
    cache_dir.mkdir(parents=True, exist_ok=True)
    completed: dict[str, dict[str, Any]] = {}
    for path in cache_dir.glob("*.json"):
        try:
            row = json.loads(path.read_text(encoding="utf-8"))
            completed[row["pair_id"]] = row
        except (json.JSONDecodeError, KeyError):
            continue

    # Cache reuse now depends on the full scoring request, not only evidence digests.
    # This prevents stale responses from surviving questionnaire, prompt, model, A/B,
    # or judge-prompt changes.
    valid_completed: dict[str, dict[str, Any]] = {}
    for job in jobs:
        row = completed.get(job.pair_id)
        expected_fingerprint = request_fingerprint(job, rubrics[job.task_id], prompts[job.task_id], judge)
        if row and row.get("request_fingerprint") == expected_fingerprint:
            valid_completed[job.pair_id] = row
    completed = valid_completed
    pending = [job for job in jobs if job.pair_id not in completed]
    failures: list[str] = []
    async with httpx.AsyncClient() as client:
        tasks = [
            asyncio.create_task(judge.score_job(client, job, rubrics[job.task_id], prompts[job.task_id]))
            for job in pending
        ]
        for task in asyncio.as_completed(tasks):
            try:
                result = await task
            except Exception as exc:
                failures.append(str(exc))
                print(f"judge failure: {exc}", flush=True)
                continue
            completed[result["pair_id"]] = result
            target = cache_dir / f"{result['pair_id']}.json"
            target.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"scored {result['pair_id']}", flush=True)
    if failures:
        failure_path = cache_dir / "_failures_latest.txt"
        failure_path.write_text("\n".join(failures), encoding="utf-8")
        raise RuntimeError(f"{len(failures)} judge jobs failed; successful jobs were cached. Re-run to retry. See {failure_path}")
    (cache_dir / "_failures_latest.txt").unlink(missing_ok=True)
    return [completed[job.pair_id] for job in jobs]


def parse_json_content(content: str) -> dict[str, Any]:
    stripped = content.strip()
    if stripped.startswith("```"):
        stripped = re.sub(r"^```(?:json)?\s*", "", stripped, flags=re.I)
        stripped = re.sub(r"\s*```$", "", stripped)
    return json.loads(stripped)


def validate_result(result: dict[str, Any], rubric: TaskRubric) -> None:
    rows = result.get("scores")
    if not isinstance(rows, list):
        keys = sorted(str(key) for key in result) if isinstance(result, dict) else []
        preview = json.dumps(result, ensure_ascii=False)[:500]
        raise ValueError(f"Missing scores list; top-level keys={keys}; preview={preview}")
    expected = {item.item_id for item in rubric.items}
    found = {str(row.get("item_id")) for row in rows}
    if found != expected:
        raise ValueError(f"Expected item ids {sorted(expected)}, got {sorted(found)}")
    for row in rows:
        for label in ("A", "B"):
            score = row.get(label, {}).get("score")
            if score is None:
                row[label]["score"] = 0
                score = 0
            if score not in (0, 1, "N/A"):
                raise ValueError(f"Invalid score {score!r} for {row.get('item_id')} {label}")
