from __future__ import annotations

import json
import os
import shutil
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from cqe_eval.config import TASK_IDS
from cqe_eval.judge5_reporting import validate_judge5_responses, write_judge5_reports
from cqe_eval.questionnaire import parse_questionnaire


class Judge5ReportingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp_root = Path(os.environ["CQE_JUDGE5_TEST_TMP"]).resolve()
        cls.tmp_root.mkdir(parents=True, exist_ok=True)
        cls.rubrics = parse_questionnaire(ROOT / "CQE_Expert_Questionnaire_15x10_OC_EN.md")

    def setUp(self) -> None:
        self.work = self.tmp_root / self._testMethodName
        if self.work.exists():
            shutil.rmtree(self.work)
        self.work.mkdir(parents=True)

    def fixture(self) -> tuple[list[dict], list[dict[str, str]]]:
        responses, manifest = [], []
        for task_id in TASK_IDS:
            for run_id in map(str, range(1, 6)):
                for judge_id in range(1, 6):
                    pair_id = f"{task_id}__run{run_id}__judge{judge_id}"
                    common = {
                        "pair_id": pair_id, "job_id": pair_id, "base_pair_id": f"{task_id}__run{run_id}__judge1", "task_id": task_id, "run_id": run_id, "judge_id": judge_id,
                        "candidate_A_system": "CQEEI", "candidate_B_system": "ORCACLAW",
                        "candidate_A_digest": f"ei-view-{task_id}-{run_id}", "candidate_B_digest": f"oc-view-{task_id}-{run_id}",
                        "candidate_A_source_bundle_digest": f"ei-source-{task_id}-{run_id}", "candidate_B_source_bundle_digest": f"oc-source-{task_id}-{run_id}",
                        "candidate_A_extra_digest": f"ei-extra-{task_id}-{run_id}", "candidate_B_extra_digest": f"oc-extra-{task_id}-{run_id}",
                        "questionnaire_digest": "q", "prompt_digest": "p", "metadata_digest": "m",
                        "judge_config_digest": "j", "pairing_manifest_digest": "pair", "user_prompt_digest": "up",
                    }
                    manifest.append({key: str(value) for key, value in common.items()})
                    scores = []
                    for index, item in enumerate(self.rubrics[task_id].items, 1):
                        a = 1 if index == 1 and judge_id == 5 else 0
                        b = 1 if index == 1 and judge_id <= 4 else 0
                        scores.append({"item_id": item.item_id, "A": {"score": a, "reason": f"A-{judge_id}", "evidence": ["a:1"]}, "B": {"score": b, "reason": f"B-{judge_id}", "evidence": ["b:1"]}})
                    result = {"task_id": task_id, "run_id": run_id, "scores": scores, "candidate_A_summary": "", "candidate_B_summary": ""}
                    responses.append({**common, "record_kind": "synthetic_judge5_fixture", "synthetic": True, "user_prompt_digest": "up", "request_prompt_digest": "rp", "response_id": f"r-{pair_id}", "usage": {}, "raw_content": json.dumps(result), "result": result})
        return responses, manifest

    def test_full_fixture_writes_7500_raw_and_1500_means(self) -> None:
        responses, manifest = self.fixture()
        summary = write_judge5_reports(self.work, responses, self.rubrics, manifest, allow_synthetic=True)
        self.assertEqual(summary["raw_binary_judgments"], 7500)
        self.assertEqual(summary["item_means"], 1500)
        self.assertEqual(summary["replica_critical_validity_rows"], 750)
        self.assertEqual(summary["task_run_critical_validity_rows"], 150)
        rows = (self.work / "judge5_item_means.csv").read_text(encoding="utf-8-sig").splitlines()
        self.assertEqual(len(rows), 1501)
        self.assertIn(",0.2,", "\n".join(rows))
        self.assertIn(",0.8,", "\n".join(rows))
        self.assertEqual(len((self.work / "judge5_replica_critical_flags.csv").read_text(encoding="utf-8-sig").splitlines()), 751)
        self.assertEqual(len((self.work / "judge5_task_run_critical_validity.csv").read_text(encoding="utf-8-sig").splitlines()), 151)

    def test_rejects_duplicate_or_missing_judge(self) -> None:
        responses, manifest = self.fixture()
        responses[-1] = dict(responses[-1])
        responses[-1]["pair_id"] = responses[-2]["pair_id"]
        with self.assertRaises(ValueError):
            validate_judge5_responses(responses, self.rubrics, manifest, allow_synthetic=True)

    def test_rejects_float_and_nested_mismatch(self) -> None:
        responses, manifest = self.fixture()
        responses[0]["result"]["scores"][0]["A"]["score"] = 1.0
        responses[0]["raw_content"] = json.dumps(responses[0]["result"])
        with self.assertRaises(ValueError):
            validate_judge5_responses(responses, self.rubrics, manifest, allow_synthetic=True)

    def test_rejects_string_score_without_mutating_result_or_raw_content(self) -> None:
        responses, manifest = self.fixture()
        responses[0]["result"]["scores"][0]["A"]["score"] = "1"
        responses[0]["raw_content"] = json.dumps(responses[0]["result"])
        result_before = json.dumps(responses[0]["result"], ensure_ascii=False, sort_keys=True)
        raw_before = responses[0]["raw_content"]
        with self.assertRaises(ValueError):
            validate_judge5_responses(responses, self.rubrics, manifest, allow_synthetic=True)
        self.assertEqual(json.dumps(responses[0]["result"], ensure_ascii=False, sort_keys=True), result_before)
        self.assertEqual(responses[0]["raw_content"], raw_before)

    def test_accepts_fenced_json_but_rejects_nested_task_run_mismatch(self) -> None:
        responses, manifest = self.fixture()
        responses[0]["raw_content"] = "```json\n" + responses[0]["raw_content"] + "\n```"
        validate_judge5_responses(responses, self.rubrics, manifest, allow_synthetic=True)
        responses, manifest = self.fixture()
        nested = json.loads(responses[0]["raw_content"])
        nested["run_id"] = "99"
        responses[0]["raw_content"] = json.dumps(nested)
        with self.assertRaises(ValueError):
            validate_judge5_responses(responses, self.rubrics, manifest, allow_synthetic=True)
        responses, manifest = self.fixture()
        nested = json.loads(responses[0]["raw_content"])
        nested["scores"][0]["A"]["score"] = 1
        responses[0]["raw_content"] = json.dumps(nested)
        with self.assertRaises(ValueError):
            validate_judge5_responses(responses, self.rubrics, manifest, allow_synthetic=True)

    def test_rejects_mixed_sources_even_when_manifest_is_changed(self) -> None:
        responses, manifest = self.fixture()
        target = responses[4]
        target["candidate_A_digest"] = "different-source"
        manifest[4]["candidate_A_digest"] = "different-source"
        with self.assertRaises(ValueError):
            validate_judge5_responses(responses, self.rubrics, manifest, allow_synthetic=True)

    def test_rejects_manifest_replica_prompt_or_identity_mismatch(self) -> None:
        responses, manifest = self.fixture()
        manifest[1]["user_prompt_digest"] = "different-prompt"
        with self.assertRaises(ValueError):
            validate_judge5_responses(responses, self.rubrics, manifest, allow_synthetic=True)
        responses, manifest = self.fixture()
        manifest[1]["judge_id"] = "1"
        with self.assertRaises(ValueError):
            validate_judge5_responses(responses, self.rubrics, manifest, allow_synthetic=True)


if __name__ == "__main__":
    unittest.main()

