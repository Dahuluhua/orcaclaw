from __future__ import annotations

import asyncio
import os
import shutil
import unittest
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT))

from cqe_eval.evidence import EvidenceBundle
from cqe_eval.pair_judge import PairJudge, PairJudgeJob, score_all_pairs
from cqe_eval.questionnaire import parse_prompts, parse_questionnaire


class _NeverCalledJudge:
    def __init__(self) -> None:
        self.calls = 0

    async def score(self, *_args, **_kwargs):
        self.calls += 1
        raise AssertionError("network-facing score must not be reached")


class _FailingJudge:
    def __init__(self) -> None:
        self.calls: list[str] = []
        self.invocation_id = "test-invocation"
        self.model = "fixture"
        self.timeout = 1
        self.max_tokens = 1

    def redact_text(self, value: str) -> str:
        return value

    async def score(self, _client, job, *_args):
        self.calls.append(job.pair_id)
        raise RuntimeError("synthetic stop")


class Judge5CacheTests(unittest.TestCase):
    def _job(self):
        rubrics = parse_questionnaire(ROOT / "CQE_Expert_Questionnaire_15x10_OC_EN.md")
        prompts = parse_prompts(ROOT / "prompts" / "CQE15_prompts.md")
        task_id = "CQE01"
        mapping = tuple({"item_id": item.item_id, "evidence_heading_id": item.item_id} for item in rubrics[task_id].items)
        bundle = EvidenceBundle(task_id, "1", "fixture", "digest", "fixture evidence", 1, "fixture", "extra", "schema", "release", mapping)
        return PairJudgeJob("CQE01__run1__judge1", task_id, "1", 1, "CQEEI", "ORCACLAW", bundle, bundle, "q", "p", "m", "j", "pair"), rubrics, prompts

    def test_mismatched_existing_raw_is_rejected_before_score(self) -> None:
        temp = Path(os.environ["CQE_JUDGE5_TEST_TMP"]) / "cache_guard"
        temp.mkdir(parents=True, exist_ok=True)
        cache = temp / "raw_judge_responses"
        cache.mkdir(parents=True, exist_ok=True)
        job, rubrics, prompts = self._job()
        (cache / f"{job.pair_id}.json").write_text("{bad json", encoding="utf-8")
        judge = _NeverCalledJudge()
        with self.assertRaisesRegex(RuntimeError, "Existing raw Judge5 record"):
            asyncio.run(score_all_pairs([job], rubrics, prompts, judge, cache))
        self.assertEqual(judge.calls, 0)

    def test_attempt_audits_are_redacted_and_unique_across_invocations(self) -> None:
        job, _rubrics, _prompts = self._job()
        audit = Path(os.environ["CQE_JUDGE5_TEST_TMP"]) / "attempt_audit"
        if audit.exists():
            shutil.rmtree(audit)
        secret = "sentinel-api-key"
        first = PairJudge(secret, "https://example.invalid", "fixture", attempt_audit_dir=audit)
        second = PairJudge(secret, "https://example.invalid", "fixture", attempt_audit_dir=audit)
        envelope = {"message": f"Bearer {secret}; echoed={secret}"}
        first._record_attempt(job, 0, "u", "u", "failed", envelope, RuntimeError(secret))
        second._record_attempt(job, 0, "u", "u", "failed", envelope, RuntimeError(secret))
        files = sorted(audit.glob("*.json"))
        self.assertEqual(len(files), 2)
        self.assertNotEqual(files[0].name, files[1].name)
        text = "\n".join(path.read_text(encoding="utf-8") for path in files)
        self.assertNotIn(secret, text)
        self.assertIn("redaction_applied", text)

    def test_first_failed_job_stops_before_later_job_is_started(self) -> None:
        temp = Path(os.environ["CQE_JUDGE5_TEST_TMP"]) / "serial_stop"
        if temp.exists():
            shutil.rmtree(temp)
        cache = temp / "raw_judge_responses"
        job, rubrics, prompts = self._job()
        later = replace(job, pair_id="CQE01__run1__judge2", judge_id=2)
        judge = _FailingJudge()
        with self.assertRaisesRegex(RuntimeError, "stopped at CQE01__run1__judge1"):
            asyncio.run(score_all_pairs([job, later], rubrics, prompts, judge, cache))
        self.assertEqual(judge.calls, [job.pair_id])


if __name__ == "__main__":
    unittest.main()

