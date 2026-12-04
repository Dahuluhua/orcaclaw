from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from sqt_eval.config import EvalConfig, TASK_IDS
from sqt_eval.llm_judge import make_judge_config_digest, validate_result
from sqt_eval.pipeline import load_env_file
from sqt_eval.questionnaire import parse_prompts, parse_questionnaire
from sqt_eval.reporting import write_all_reports

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SELECTED = ("SQT01", "SQT02", "SQT03", "SQT04", "SQT05", "SQT06", "SQT07")


class ProtocolTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rubrics = parse_questionnaire(ROOT / "SQT_Completion_Questionnaire_7x10_binary.md")
        cls.prompts = parse_prompts(ROOT / "prompts" / "SQT7_prompts.md")

    def test_questionnaire_has_seven_tasks_ten_items(self) -> None:
        self.assertEqual(set(self.rubrics), {f"SQT{index:02d}" for index in range(1, 8)})
        self.assertTrue(all(len(rubric.items) == 10 for rubric in self.rubrics.values()))
        self.assertEqual(set(self.prompts), set(self.rubrics))

    def test_selected_runtime_tasks_are_seven(self) -> None:
        self.assertEqual(TASK_IDS, EXPECTED_SELECTED)

    def test_sqt02_design_fixed_item(self) -> None:
        item = self.rubrics["SQT02"].items[2]
        self.assertEqual(item.item_id, "SQT02_03")
        self.assertEqual(item.dimension, "I")
        self.assertIn("matched property settings", item.evidence_hint.lower())

    def test_env_file_overrides_stale_parent_environment(self) -> None:
        old_model = os.environ.get("SQT_JUDGE_MODEL")
        old_url = os.environ.get("LLM_BASE_URL")
        try:
            os.environ["SQT_JUDGE_MODEL"] = "stale-model"
            os.environ["LLM_BASE_URL"] = "https://stale.invalid/v1"
            with tempfile.TemporaryDirectory() as td:
                env = Path(td) / ".env"
                env.write_text(
                    "SQT_JUDGE_MODEL=env-model-v41\n"
                    "LLM_BASE_URL=https://new-provider.invalid/v1\n",
                    encoding="utf-8",
                )
                load_env_file(env)
            self.assertEqual(os.environ["SQT_JUDGE_MODEL"], "env-model-v41")
            self.assertEqual(os.environ["LLM_BASE_URL"], "https://new-provider.invalid/v1")
        finally:
            if old_model is None:
                os.environ.pop("SQT_JUDGE_MODEL", None)
            else:
                os.environ["SQT_JUDGE_MODEL"] = old_model
            if old_url is None:
                os.environ.pop("LLM_BASE_URL", None)
            else:
                os.environ["LLM_BASE_URL"] = old_url

    def test_cache_digest_changes_when_provider_changes(self) -> None:
        a = make_judge_config_digest("same-model", "https://provider-a/v1", 0.0, "provider_default", 20000)
        b = make_judge_config_digest("same-model", "https://provider-b/v1", 0.0, "provider_default", 20000)
        self.assertNotEqual(a, b)

    def test_score_two_is_rejected(self) -> None:
        rubric = self.rubrics["SQT01"]
        result = {
            "task_id": "SQT01",
            "run_id": "1",
            "scores": [
                {
                    "item_id": item.item_id,
                    "score": 2 if index == 0 else 1,
                    "reason": "test",
                    "evidence": [],
                }
                for index, item in enumerate(rubric.items)
            ],
        }
        with self.assertRaises(ValueError):
            validate_result(result, rubric, "SQT01", "1")

    def test_five_repeat_mean_and_sample_sd_reporting(self) -> None:
        # One selected task, five judge repeats with HCQS = 100, 90, 80, 70, 60.
        responses = []
        rubric = self.rubrics["SQT01"]
        for repeat, passed in enumerate([10, 9, 8, 7, 6], start=1):
            scores = []
            for i, item in enumerate(rubric.items):
                scores.append({
                    "item_id": item.item_id,
                    "score": 1 if i < passed else 0,
                    "reason": "test",
                    "evidence": ["mock"],
                })
            responses.append({
                "job_id": f"SQT01__run1__judge{repeat}",
                "judge_repeat": repeat,
                "task_id": "SQT01",
                "run_id": "1",
                "evidence_digest": "e",
                "extra_digest": "x",
                "evidence_mode": "with_extrac_sqt",
                "requested_model": "env-model-v41",
                "provider_model": "mock-provider-model",
                "temperature": 0.0,
                "usage": {},
                "result": {"task_id": "SQT01", "run_id": "1", "scores": scores, "summary": "mock"},
            })
        with tempfile.TemporaryDirectory() as td:
            summary = write_all_reports(Path(td), responses, {"SQT01": rubric})
        self.assertAlmostEqual(summary["macro_HCQS_mean"], 80.0)
        self.assertAlmostEqual(summary["macro_HCQS_sd"], 15.811388300841896)
        self.assertEqual(summary["judge_repeats"], 5)


if __name__ == "__main__":
    unittest.main()
