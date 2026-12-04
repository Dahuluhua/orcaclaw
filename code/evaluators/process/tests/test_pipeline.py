import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from agent_eval import aggregate, extract, items, judge_one, judge_reports, output_relative_parent, parse_response, render_report


class OfflinePipelineTests(unittest.TestCase):
    def test_output_path_preserves_dataset_layout_for_single_file_or_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            dataset = Path(tmp) / "CQE15_runs_final"
            session = dataset / "run1" / "CQE01" / "session"
            session.mkdir(parents=True)
            source = session / "sample.jsonl"
            source.write_text(json.dumps({"type": "message", "id": "a", "message": {"role": "user", "content": [{"type": "text", "text": "Task"}]}}) + "\n", encoding="utf-8")
            expected = Path("run1") / "CQE01" / "session"
            self.assertEqual(output_relative_parent(source, dataset, Path(tmp) / "CQE15_runs_final"), expected)
            self.assertEqual(output_relative_parent(source, session, Path(tmp) / "CQE15_runs_final"), expected)
            self.assertEqual(output_relative_parent(source, session, Path(tmp) / "outputs"), Path("CQE15_runs_final") / expected)
            row = extract(source, Path(tmp) / "outputs")[0]
            self.assertEqual(Path(row["output"]), Path(tmp) / "outputs" / "CQE15_runs_final" / expected / "sample")
            unrelated = dataset / "run1" / "CQE01" / "output" / "events"
            unrelated.mkdir(parents=True)
            (unrelated / "tool_events.jsonl").write_text('{"status":"completed"}\n', encoding="utf-8")
            whole_dataset_rows = extract(dataset, Path(tmp) / "CQE15_runs_final")
            self.assertEqual(len(whole_dataset_rows), 1)
            whole_dataset_row = whole_dataset_rows[0]
            self.assertEqual(Path(whole_dataset_row["output"]), Path(tmp) / "CQE15_runs_final" / expected / "sample")

    def test_extract_prefers_raw_messages_and_counts_calls_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "run1" / "CQE01" / "session"
            root.mkdir(parents=True)
            raw = [
                {"type": "message", "id": "a", "timestamp": "2026-01-01T00:00:00Z", "message": {"role": "user", "content": [{"type": "text", "text": "Run task"}]}},
                {"type": "message", "id": "b", "timestamp": "2026-01-01T00:00:01Z", "message": {"role": "assistant", "content": [{"type": "text", "text": "Plan then submit"}, {"type": "toolCall", "id": "call1", "name": "orca__submit_orca_remote_jobs", "arguments": {"run_id": "r1"}}]}},
                {"type": "message", "id": "c", "timestamp": "2026-01-01T00:00:02Z", "message": {"role": "toolResult", "toolCallId": "call1", "toolName": "orca__submit_orca_remote_jobs", "content": [{"type": "text", "text": '{"status":"blocked"}'}]}},
            ]
            trace = [{"type": "model.completed", "ts": "2026-01-01T00:00:03Z", "data": {"messagesSnapshot": [x["message"] for x in raw], "usage": {"input": 10, "output": 3, "cacheRead": 2, "total": 15}}}, {"type": "trace.artifacts", "ts": "2026-01-01T00:00:04Z", "data": {"toolMetas": [{"toolName": "orca__submit_orca_remote_jobs"}]}}, {"type": "model.completed", "ts": "2026-01-01T00:00:05Z", "data": {"messagesSnapshot": [x["message"] for x in raw], "usage": {"input": 4, "output": 2, "cacheRead": 2, "total": 8}}}]
            for suffix, records in ((".jsonl", raw), (".trajectory.jsonl", trace)):
                (root / ("sample" + suffix)).write_text("\n".join(json.dumps(x) for x in records) + "\n", encoding="utf-8")
            manifest = extract(Path(tmp), Path(tmp) / "out")
            self.assertEqual(len(manifest), 1)
            self.assertEqual(manifest[0]["tool_call_count"], 1)
            summary = json.loads((Path(manifest[0]["output"]) / "summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["source"], "raw_session")
            self.assertEqual(summary["runtime"]["usage"]["input"], 14)
            self.assertEqual(summary["tool_category_counts"]["compute_submission"], 1)

    def test_item_parse_requires_binary_score(self):
        rubric = items()
        self.assertEqual(len(rubric), 20)
        self.assertTrue(all(not item["conditional"] for item in rubric))
        record = parse_response('{"item_id":"AP01","score":1,"evidence_ids":["E00001"],"reason":"Evidence."}', rubric[0], {"E00001"})
        self.assertEqual(record["score"], 1)
        with self.assertRaises(ValueError):
            parse_response('{"item_id":"AP01","score":1,"evidence_ids":["fake"],"reason":"Invented."}', rubric[0], {"E00001"})
        with self.assertRaises(ValueError):
            parse_response('{"item_id":"AP01","score":null,"evidence_ids":[],"reason":"Missing."}', rubric[0], {"E00001"})
        entries = [{"repeat": 1, "item_id": "AP01", "dimension": "Planning", "score": 1}, {"repeat": 1, "item_id": "AP02", "dimension": "Planning", "score": 0}]
        result = aggregate(entries, rubric)
        self.assertEqual(result["repeats"]["1"]["denominator"], 2)
        self.assertFalse(result["complete"])

    def test_trajectory_snapshot_fallback_flags_truncation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "only.trajectory.jsonl"
            m = {"role": "assistant", "timestamp": 1710000000000, "content": [{"type": "text", "text": "Check the state."}]}
            lines = [{"type": "model.completed", "ts": "2026-01-01T00:00:00Z", "data": {"messagesSnapshot": [m, {"truncated": True, "reason": "trajectory-array-size-limit"}], "usage": {}}}, {"type": "model.completed", "ts": "2026-01-01T00:00:01Z", "data": {"messagesSnapshot": [m], "usage": {}}}]
            path.write_text("\n".join(json.dumps(x) for x in lines), encoding="utf-8")
            record = extract(path, Path(tmp) / "out")[0]
            summary = json.loads((Path(record["output"]) / "summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["source"], "runtime_snapshot_fallback")
            self.assertEqual(summary["event_count"], 1)
            self.assertIn("trajectory-array-size-limit", " ".join(summary["warnings"]))

    def test_recovers_single_reset_raw_session(self):
        with tempfile.TemporaryDirectory() as tmp:
            session = Path(tmp) / "run1" / "CQE01" / "session"
            session.mkdir(parents=True)
            stem = "sample"
            reset = session / (stem + ".jsonl.reset.2026-01-01")
            reset.write_text(json.dumps({"type": "message", "id": "a", "message": {"role": "assistant", "content": [{"type": "toolCall", "id": "call1", "name": "read", "arguments": {"path": "x"}}]}}) + "\n", encoding="utf-8")
            trace = session / (stem + ".trajectory.jsonl")
            trace.write_text(json.dumps({"type": "trace.artifacts", "data": {"toolMetas": [{"toolName": "read"}]}}) + "\n", encoding="utf-8")
            record = extract(trace, Path(tmp) / "out")[0]
            summary = json.loads((Path(record["output"]) / "summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["source"], "raw_session")
            self.assertEqual(summary["tool_call_count"], 1)
            self.assertEqual(summary["source_files"]["raw"], str(reset))

    def test_adaptive_report_preserves_late_evidence_and_budget(self):
        events = [{"event_id": "E00001", "timestamp": "", "role": "toolResult", "kind": "tool_result", "category": "tool_feedback", "tool_name": "read_output", "status": "completed", "text": "prefix " + "x" * 3000 + " CHEMICAL SHIELDING SUMMARY Pt 225.634 caveat gauge " + "y" * 800, "arguments": ""}]
        report = render_report({"source": "raw_session"}, events, [], max_excerpt=1200, max_report_chars=8000)
        self.assertIn("225.634", report)
        self.assertIn("caveat", report)
        self.assertIn("[final source excerpt", report)
        self.assertLessEqual(len(report), 8000)
        with self.assertRaises(ValueError):
            render_report({"source": "raw_session"}, events, [], max_excerpt=1200, max_report_chars=50)

    def test_judge_requests_full_event_before_binary_score(self):
        item = items()[0]
        ledger = {"E00001": {"event_id": "E00001", "role": "toolResult", "kind": "tool_result", "tool_name": "read_output", "text": "Late decisive value 225.634", "arguments": ""}}

        class FakeCompletions:
            count = 0

            def create(self, **kwargs):
                self.count += 1
                content = kwargs["messages"][1]["content"]
                if self.count == 1:
                    return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=json.dumps({"item_id": item["id"], "needs_evidence": ["E00001"], "reason": "Excerpt omits value"})))], usage=None)
                self_test.assertIn("Late decisive value 225.634", content)
                return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=json.dumps({"item_id": item["id"], "score": 1, "evidence_ids": ["E00001"], "reason": "Full event supports it."})))], usage=None)

        self_test = self
        fake = FakeCompletions()
        result, _ = judge_one(SimpleNamespace(chat=SimpleNamespace(completions=fake)), "test-model", "short report", item, ledger, 0)
        self.assertEqual(fake.count, 2)
        self.assertEqual(result["score"], 1)

    def test_dry_run_does_not_overwrite_judge_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "run1" / "CQE01" / "sample"
            folder.mkdir(parents=True)
            (folder / "session_report.md").write_text("# report\n### E00001\nAgent planned work.", encoding="utf-8")
            (folder / "event_ledger.json").write_text('[{"event_id":"E00001"}]', encoding="utf-8")
            (folder / "summary.json").write_text('{"source":"raw_session","raw_message_count":1,"warnings":[]}', encoding="utf-8")
            manifest = root / "judge_manifest.csv"
            manifest.write_text("sentinel\n", encoding="utf-8")
            rows = judge_reports(root, root / ".env", repeats=1, dry_run=True)
            self.assertEqual(len(rows), 1)
            self.assertEqual(manifest.read_text(encoding="utf-8"), "sentinel\n")

    def test_one_item_per_request_five_repeats_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "run1" / "CQE01" / "sample"
            folder.mkdir(parents=True)
            (folder / "session_report.md").write_text("# report\n### E00001\nAgent planned work.", encoding="utf-8")
            (folder / "event_ledger.json").write_text('[{"event_id":"E00001"}]', encoding="utf-8")
            (folder / "summary.json").write_text('{"source":"raw_session","raw_message_count":1,"warnings":["Raw tool-call count differs from runtime toolMetas; retain both counts and review provenance."]}', encoding="utf-8")
            class FakeCompletions:
                count = 0
                def create(self, **kwargs):
                    self.count += 1
                    criterion = kwargs["messages"][1]["content"]
                    identifier = criterion.split("Criterion: ")[1][:4]
                    answer = json.dumps({"item_id": identifier, "score": 1, "evidence_ids": ["E00001"], "reason": "Observed in E00001."})
                    return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=answer))], usage=None)
            fake = FakeCompletions()
            with patch("agent_eval.load_client", return_value=(SimpleNamespace(chat=SimpleNamespace(completions=fake)), "test-model")):
                first = judge_reports(root, root / ".env")
                second = judge_reports(root, root / ".env")
            self.assertEqual(fake.count, 100)
            self.assertEqual(first[0]["status"], "COMPLETE")
            self.assertEqual(second[0]["status"], "COMPLETE")
            self.assertTrue((root / "scores_by_task.csv").exists())
            summary = json.loads((folder / "scores.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["score_mean"], 1)

    def test_one_repeat_pilot_completes_and_resumes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "sample"
            folder.mkdir()
            (folder / "session_report.md").write_text("# report\n### E00001\nAgent planned work.", encoding="utf-8")
            (folder / "event_ledger.json").write_text('[{"event_id":"E00001"}]', encoding="utf-8")
            (folder / "summary.json").write_text('{"source":"raw_session","raw_message_count":1,"warnings":[]}', encoding="utf-8")

            class FakeCompletions:
                count = 0

                def create(self, **kwargs):
                    self.count += 1
                    identifier = kwargs["messages"][1]["content"].split("Criterion: ")[1][:4]
                    answer = json.dumps({"item_id": identifier, "score": 1, "evidence_ids": ["E00001"], "reason": "Observed in E00001."})
                    return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=answer))], usage=None)

            fake = FakeCompletions()
            with patch("agent_eval.load_client", return_value=(SimpleNamespace(chat=SimpleNamespace(completions=fake)), "test-model")):
                first = judge_reports(root, root / ".env", repeats=1)
                second = judge_reports(root, root / ".env", repeats=1)
            self.assertEqual(fake.count, 20)
            self.assertEqual(first[0]["status"], "COMPLETE")
            self.assertEqual(second[0]["status"], "COMPLETE")
            summary = json.loads((folder / "scores.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["expected_judgments"], 20)
            self.assertEqual(summary["completed_judgments"], 20)
            self.assertEqual(summary["repeats"]["1"]["completed_items"], 20)
            self.assertNotIn("2", summary["repeats"])


if __name__ == "__main__":
    unittest.main()
