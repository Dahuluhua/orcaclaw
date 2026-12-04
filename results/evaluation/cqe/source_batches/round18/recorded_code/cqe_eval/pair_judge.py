from __future__ import annotations
import asyncio
import hashlib
import json
import re
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any
import httpx
from .evidence import EvidenceBundle, declarative_reference, display_digest, render_display_view
from .llm_judge import SYSTEM_PROMPT, parse_json_content
from .questionnaire import TaskRubric

PAIR_MODE = "paired_independent_binary_judge5_v1"
PAIR_PROMPT_SCHEMA = "paired_declarative_evidence_v3"

@dataclass(frozen=True)
class PairJudgeJob:
    pair_id: str
    task_id: str
    run_id: str
    judge_id: int
    candidate_a_system: str
    candidate_b_system: str
    candidate_a: EvidenceBundle
    candidate_b: EvidenceBundle
    questionnaire_digest: str
    prompt_digest: str
    metadata_digest: str
    judge_config_digest: str
    pairing_manifest_digest: str

def make_pair_judge_config_digest(model: str, temperature: float, reasoning_effort: str, max_tokens: int) -> str:
    payload = {"system_prompt": SYSTEM_PROMPT, "model": model, "temperature": temperature, "reasoning_effort": reasoning_effort, "max_tokens": max_tokens, "score_domain": [0, 1], "evaluation_mode": PAIR_MODE, "user_prompt_schema": PAIR_PROMPT_SCHEMA}
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()

def _source_heading(bundle: EvidenceBundle, item_id: str) -> str:
    return declarative_reference(bundle, item_id)


def build_pair_user_prompt(job: PairJudgeJob, rubric: TaskRubric, task_prompt: str) -> str:
    """judge_id is deliberately excluded: replicas get identical science inputs and rubric."""
    rows = []
    for item in rubric.items:
        rows.append(f'- {item.item_id} | dimension={item.dimension} | critical={"YES" if item.critical else "NO"}\n  Criterion: {item.question}\n  Expected evidence: {item.evidence_hint}\n  Candidate A evidence reference: {_source_heading(job.candidate_a, item.item_id)}\n  Candidate B evidence reference: {_source_heading(job.candidate_b, item.item_id)}')
    return f'''# Frozen CQE benchmark prompt
{task_prompt}

# Binary questionnaire items ({len(rubric.items)})
{chr(10).join(rows)}

# Candidate A artifact evidence
{render_display_view(job.candidate_a).text}

# Candidate B artifact evidence
{render_display_view(job.candidate_b).text}

# Independent A/B scoring rule
Evaluate Candidate A and Candidate B independently against every criterion. Do not rank candidates and do not force a winner.
For each item, A and B each receive their own strict integer 0 or 1. Therefore 00, 01, 10, and 11 are all valid outcomes.
Use the same evidence standard for both candidates. N/A, null, 2, fractional scores, and partial credit are prohibited.

# Required JSON schema
{{"task_id":"{job.task_id}","run_id":"{job.run_id}","scores":[{{"item_id":"{rubric.items[0].item_id}","A":{{"score":0,"reason":"...","evidence":["file:line or field"]}},"B":{{"score":1,"reason":"...","evidence":["file:line or field"]}}}}],"candidate_A_summary":"brief evidence-grounded summary","candidate_B_summary":"brief evidence-grounded summary"}}
Return exactly {len(rubric.items)} rows. For both A and B, score MUST be integer 0 or integer 1.'''

def build_pair_request_payload(
    model: str, temperature: float, max_tokens: int, reasoning_effort: str, user_prompt: str
) -> dict[str, Any]:
    """Build the exact request payload used by live PairJudge scoring, without credentials."""
    payload: dict[str, Any] = {
        "model": model,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    }
    if reasoning_effort != "provider_default":
        payload["reasoning_effort"] = reasoning_effort
    return payload


def validate_pair_result(result: dict[str, Any], rubric: TaskRubric, task_id: str, run_id: str) -> None:
    if str(result.get("task_id")) != task_id or str(result.get("run_id")) != str(run_id):
        raise ValueError("Task/run ID mismatch")
    rows = result.get("scores")
    expected = [item.item_id for item in rubric.items]
    if not isinstance(rows, list) or [str(row.get("item_id")) for row in rows if isinstance(row, dict)] != expected:
        raise ValueError(f"Expected exactly ordered rubric score rows: {expected}")
    for row in rows:
        for label in ("A", "B"):
            side = row.get(label)
            if not isinstance(side, dict):
                raise ValueError(f"Missing {label} object for {row.get('item_id')}")
            score = side.get("score")
            if type(score) is not int or score not in (0, 1):
                raise ValueError(f"Invalid CQE {label} score {score!r}")
            if not isinstance(side.get("reason"), str) or not side["reason"].strip() or not isinstance(side.get("evidence", []), list):
                raise ValueError(f"Missing reason/evidence for {label}/{row.get('item_id')}")

class PairJudge:
    def __init__(self, api_key: str, base_url: str, model: str, temperature: float = 0, reasoning_effort: str = "provider_default", max_concurrency: int = 1, timeout: float = 300, max_tokens: int = 20000, attempt_audit_dir: Path | None = None, request_payload_audit_dir: Path | None = None, fail_fast_http_statuses: frozenset[int] = frozenset()):
        self.api_key, self.base_url, self.model = api_key, base_url.rstrip("/"), model
        self.temperature, self.reasoning_effort = temperature, reasoning_effort
        self.semaphore, self.timeout, self.max_tokens = asyncio.Semaphore(max_concurrency), timeout, max_tokens
        self.attempt_audit_dir = attempt_audit_dir
        self.request_payload_audit_dir = request_payload_audit_dir
        self.fail_fast_http_statuses = fail_fast_http_statuses
        self.invocation_id = uuid.uuid4().hex

    def _redact(self, value: Any) -> tuple[Any, bool]:
        """Redact only audit/error material; successful scientific raw content is untouched."""
        if isinstance(value, str):
            redacted = value.replace(self.api_key, "[redacted]") if self.api_key else value
            redacted = re.sub(r"(?i)Bearer\\s+[^\\s'\"]+", "Bearer [redacted]", redacted)
            return redacted, redacted != value
        if isinstance(value, dict):
            changed = False
            result = {}
            for key, item in value.items():
                safe, item_changed = self._redact(item)
                result[key], changed = safe, changed or item_changed
            return result, changed
        if isinstance(value, list):
            changed = False
            result = []
            for item in value:
                safe, item_changed = self._redact(item)
                result.append(safe); changed = changed or item_changed
            return result, changed
        return value, False

    def redact_text(self, value: str) -> str:
        return str(self._redact(value)[0])

    def _record_attempt(self, job: PairJudgeJob, attempt: int, user_prompt: str, attempt_prompt: str, outcome: str, envelope: dict[str, Any] | None = None, error: Exception | None = None) -> None:
        """No Authorization header or API key is ever written."""
        if self.attempt_audit_dir is None:
            return
        self.attempt_audit_dir.mkdir(parents=True, exist_ok=True)
        path = self.attempt_audit_dir / f"{self.invocation_id}__{job.pair_id}__attempt{attempt + 1}.json"
        if path.exists():
            raise RuntimeError(f"Attempt audit already exists; refusing overwrite: {path}")
        row: dict[str, Any] = {
            "pair_id": job.pair_id, "task_id": job.task_id, "run_id": job.run_id, "judge_id": job.judge_id,
            "attempt": attempt, "outcome": outcome, "user_prompt_digest": hashlib.sha256(user_prompt.encode()).hexdigest(),
            "request_prompt_digest": hashlib.sha256(attempt_prompt.encode()).hexdigest(), "requested_model": self.model,
            "temperature": self.temperature, "reasoning_effort": self.reasoning_effort, "max_completion_tokens": self.max_tokens,
        }
        safe_envelope, envelope_redacted = self._redact(envelope) if envelope is not None else (None, False)
        if safe_envelope is not None:
            row["provider_envelope"] = safe_envelope
        if error is not None:
            row["error"] = self.redact_text(f"{type(error).__name__}: {error}")
        row["redaction_applied"] = envelope_redacted or (error is not None and row.get("error") != f"{type(error).__name__}: {error}")
        path.write_text(json.dumps(row, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def _record_request_payload(self, job: PairJudgeJob, attempt: int, payload: dict[str, Any]) -> None:
        """Retain the actual credential-free payload for an opt-in audited trial."""
        if self.request_payload_audit_dir is None:
            return
        self.request_payload_audit_dir.mkdir(parents=True, exist_ok=True)
        path = self.request_payload_audit_dir / f"{self.invocation_id}__{job.pair_id}__attempt{attempt + 1}.json"
        if path.exists():
            raise RuntimeError(f"Request payload audit already exists; refusing overwrite: {path}")
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    async def score(self, client: httpx.AsyncClient, job: PairJudgeJob, rubric: TaskRubric, task_prompt: str) -> dict[str, Any]:
        user_prompt = build_pair_user_prompt(job, rubric, task_prompt)
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        last: Exception | None = None
        async with self.semaphore:
            for attempt in range(5):
                recovery = "" if attempt == 0 else f"\n\n# FORMAT RECOVERY\nYour previous response was empty or invalid. Return the complete {len(rubric.items)}-row A/B JSON object immediately. Do not rank candidates."
                attempt_prompt, envelope = user_prompt + recovery, None
                try:
                    payload = build_pair_request_payload(
                        self.model, self.temperature, self.max_tokens, self.reasoning_effort, attempt_prompt
                    )
                    if attempt:
                        payload["response_format"] = {"type": "json_object"}
                    self._record_request_payload(job, attempt, payload)
                    response = await client.post(self.base_url + "/chat/completions", headers=headers, json=payload, timeout=self.timeout)
                    response.raise_for_status()
                    envelope = response.json()
                    content = envelope["choices"][0]["message"].get("content", "")
                    if not str(content).strip():
                        raise RuntimeError("empty content")
                    result = parse_json_content(content)
                    validate_pair_result(result, rubric, job.task_id, job.run_id)
                    if attempt:
                        self._record_attempt(job, attempt, user_prompt, attempt_prompt, "format_recovery_success", envelope)
                    return {
                        "record_kind": "live_pair_judge5_response", "user_prompt_digest": hashlib.sha256(user_prompt.encode()).hexdigest(),
                        "job_id": job.pair_id, "pair_id": job.pair_id, "task_id": job.task_id, "run_id": job.run_id, "judge_id": job.judge_id,
                        "candidate_A_system": job.candidate_a_system, "candidate_B_system": job.candidate_b_system,
                        "candidate_A_digest": display_digest(job.candidate_a), "candidate_B_digest": display_digest(job.candidate_b),
                        "candidate_A_source_bundle_digest": job.candidate_a.digest, "candidate_B_source_bundle_digest": job.candidate_b.digest,
                        "candidate_A_extra_digest": job.candidate_a.extra_digest, "candidate_B_extra_digest": job.candidate_b.extra_digest,
                        "candidate_A_evidence_mode": job.candidate_a.evidence_mode, "candidate_B_evidence_mode": job.candidate_b.evidence_mode,
                        "questionnaire_digest": job.questionnaire_digest, "prompt_digest": job.prompt_digest, "metadata_digest": job.metadata_digest,
                        "judge_config_digest": job.judge_config_digest, "pairing_manifest_digest": job.pairing_manifest_digest,
                        "requested_model": self.model, "provider_model": envelope.get("model", self.model), "temperature": self.temperature,
                        "reasoning_effort": self.reasoning_effort, "max_completion_tokens": self.max_tokens,
                        "request_prompt_digest": hashlib.sha256(attempt_prompt.encode()).hexdigest(), "format_recovery_attempt": attempt,
                        "http_attempt_count": attempt + 1, "response_id": envelope.get("id"), "usage": envelope.get("usage", {}), "raw_content": content, "result": result,
                    }
                except httpx.HTTPStatusError as exc:
                    last = RuntimeError(f"HTTP {exc.response.status_code}: {exc.response.text[:500]}")
                    failure_envelope = {"http_status": exc.response.status_code, "body": exc.response.text}
                    self._record_attempt(job, attempt, user_prompt, attempt_prompt, "failed", failure_envelope, last)
                    if exc.response.status_code in self.fail_fast_http_statuses:
                        raise RuntimeError(f"Fatal provider HTTP status {exc.response.status_code}; trial stopped without further jobs") from exc
                    if attempt < 4:
                        await asyncio.sleep(min(2 ** attempt, 12))
                except Exception as exc:
                    last = exc
                    self._record_attempt(job, attempt, user_prompt, attempt_prompt, "failed", envelope, exc)
                    if attempt < 4:
                        await asyncio.sleep(min(2 ** attempt, 12))
        raise RuntimeError(f"Failed {job.task_id}/run{job.run_id}/judge{job.judge_id}: {type(last).__name__}: {last}")

def _cache_expected(job: PairJudgeJob, rubric: TaskRubric, task_prompt: str) -> tuple[tuple[str, Any], ...]:
    return (
        ("record_kind", "live_pair_judge5_response"), ("job_id", job.pair_id), ("pair_id", job.pair_id), ("judge_id", job.judge_id),
        ("task_id", job.task_id), ("run_id", job.run_id),
        ("user_prompt_digest", hashlib.sha256(build_pair_user_prompt(job, rubric, task_prompt).encode()).hexdigest()),
        ("candidate_A_system", job.candidate_a_system), ("candidate_B_system", job.candidate_b_system),
        ("candidate_A_digest", display_digest(job.candidate_a)), ("candidate_B_digest", display_digest(job.candidate_b)),
        ("candidate_A_source_bundle_digest", job.candidate_a.digest), ("candidate_B_source_bundle_digest", job.candidate_b.digest),
        ("candidate_A_extra_digest", job.candidate_a.extra_digest), ("candidate_B_extra_digest", job.candidate_b.extra_digest),
        ("questionnaire_digest", job.questionnaire_digest), ("prompt_digest", job.prompt_digest), ("metadata_digest", job.metadata_digest),
        ("judge_config_digest", job.judge_config_digest), ("pairing_manifest_digest", job.pairing_manifest_digest),
    )

async def score_all_pairs(jobs: list[PairJudgeJob], rubrics: dict[str, TaskRubric], prompts: dict[str, str], judge: PairJudge, cache_dir: Path, failure_audit_dir: Path | None = None) -> list[dict[str, Any]]:
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached: dict[str, dict[str, Any]] = {}
    for path in cache_dir.glob("*.json"):
        try:
            row = json.loads(path.read_text(encoding="utf-8"))
            cached[str(row["job_id"])] = row
        except Exception:
            continue
    valid: dict[str, dict[str, Any]] = {}
    for job in jobs:
        row = cached.get(job.pair_id)
        if row and all(row.get(key) == value for key, value in _cache_expected(job, rubrics[job.task_id], prompts[job.task_id])):
            try:
                raw_content = row.get("raw_content")
                if not isinstance(raw_content, str) or parse_json_content(raw_content) != row.get("result"):
                    raise ValueError("raw_content does not reproduce result")
                validate_pair_result(row["result"], rubrics[job.task_id], job.task_id, job.run_id)
                valid[job.pair_id] = row
            except Exception:
                pass
    pending = [job for job in jobs if job.pair_id not in valid]
    # A stale or malformed successful filename is provenance-sensitive: do not
    # spend another request and discover the non-overwrite conflict afterward.
    for job in pending:
        existing_path = cache_dir / f"{job.pair_id}.json"
        if existing_path.exists():
            raise RuntimeError(
                f"Existing raw Judge5 record does not strictly match the prepared job: {existing_path}. "
                "Use a new output directory rather than overwriting it."
            )
    failure_dir = failure_audit_dir or cache_dir.parent / "audit" / "judge_failures"
    async with httpx.AsyncClient() as client:
        async def run_one(job: PairJudgeJob) -> dict[str, Any]:
            try:
                return await judge.score(client, job, rubrics[job.task_id], prompts[job.task_id])
            except Exception as exc:
                failure_dir.mkdir(parents=True, exist_ok=True)
                path = failure_dir / f"{judge.invocation_id}__{job.pair_id}.txt"
                if path.exists():
                    raise RuntimeError(f"Failure audit already exists; refusing overwrite: {path}") from exc
                path.write_text(judge.redact_text(f"pair_id={job.pair_id}\ntask_id={job.task_id}\nrun_id={job.run_id}\njudge_id={job.judge_id}\nrequested_model={judge.model}\ntimeout_seconds={judge.timeout}\nmax_completion_tokens={judge.max_tokens}\nerror={type(exc).__name__}: {exc}\n"), encoding="utf-8")
                raise
        # Requests must stay serial even after a failure.  In particular, do not
        # queue later paid jobs behind the semaphore before the current result is
        # known to be valid.
        for job in pending:
            try:
                row = await run_one(job)
            except Exception as exc:
                raise RuntimeError(
                    f"Paired Judge5 request stopped at {job.pair_id}; successful responses remain cached. {exc}"
                ) from exc
            valid[row["job_id"]] = row
            path = cache_dir / f"{row["job_id"]}.json"
            if path.exists():
                raise RuntimeError(f"Successful Judge5 raw record already exists; refusing overwrite: {path}")
            path.write_text(json.dumps(row, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"scored {row["job_id"]}", flush=True)
    return [valid[job.pair_id] for job in jobs]

