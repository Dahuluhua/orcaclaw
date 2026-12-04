from __future__ import annotations

import csv
import hashlib
import json
import re
import tempfile
import unittest
from dataclasses import replace
from unittest.mock import patch
from pathlib import Path

from cqe_eval.evidence import EvidenceBundle, _catalog_entries, build_evidence, declarative_reference, render_display_view, write_bundle


class EvidenceTests(unittest.TestCase):
    task = "CQE03"
    expected = [(f"CQE03_{index:02d}", f"criterion {index}") for index in range(1, 11)]

    def write_index(self, extra: Path, headings: list[tuple[str, str]], *, task: str | None = None, run: str = "1", bad_hash: bool = False) -> None:
        text = "# frozen index\n\n" + "".join(f"### {item_id} [I] critical=False\nCriterion: {criterion}\nbody\n\n" for item_id, criterion in headings)
        raw = text.encode()
        (extra / "evidence_index.md").write_bytes(raw)
        (extra / "extraction_meta.json").write_text(json.dumps({
            "task_id": task or self.task, "run_id": run,
            "evidence_index_sha256": "0" * 64 if bad_hash else hashlib.sha256(raw).hexdigest(),
        }), encoding="utf-8")

    def write_mapping(self, path: Path, *, duplicate_source: bool = False, missing: bool = False, wrong_criterion: bool = False) -> None:
        rows = []
        for index, (item_id, criterion) in enumerate(self.expected, start=1):
            if missing and index == 10:
                continue
            mapped_id = self.expected[0][0] if duplicate_source and index == 2 else item_id
            value = "wrong" if wrong_criterion and index == 1 else criterion
            rows.append({
                "task_id": self.task, "item_id": mapped_id, "criterion": value,
                "source_criterion_sha256": hashlib.sha256(value.encode()).hexdigest(),
            })
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["task_id", "item_id", "criterion", "source_criterion_sha256"])
            writer.writeheader(); writer.writerows(rows)

    def build(self, extra: Path, mapping: Path, *, limit: int = 40000):
        return build_evidence(self.task, extra, extra, "1", limit, self.expected, mapping)

    def test_windows_newlines_use_extractor_character_budget(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); extra = root / "extra"; extra.mkdir()
            index_bytes = b"# CQE03\r\nfirst\r\nsecond\r\n"
            (extra / "evidence_index.md").write_bytes(index_bytes)
            (extra / "extraction_meta.json").write_text(json.dumps({"task_id": "CQE03", "run_id": "1", "evidence_index_sha256": hashlib.sha256(index_bytes).hexdigest()}), encoding="utf-8")
            bundle = build_evidence("CQE03", root, extra, "1", char_limit=21)
            self.assertIn("first\nsecond", bundle.text); self.assertNotIn("\r", bundle.text)
            self.assertEqual(bundle.extra_digest, hashlib.sha256(index_bytes).hexdigest())

    def test_complete_mapped_index_keeps_full_body_and_mapping(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); extra = root / "extra"; extra.mkdir(); mapping = root / "map.csv"
            headings = [(f"CQE03_{index:02d}", f"other {index}") for index in range(1, 11)] + [(f"CQE03_{10 + index:02d}", criterion) for index, (_, criterion) in enumerate(self.expected, start=1)] + [(f"CQE03_{index:02d}", f"other {index}") for index in range(21, 31)]
            self.write_index(extra, headings); self.write_mapping(mapping)
            bundle = self.build(extra, mapping)
            self.assertEqual(bundle.evidence_index_layout, "complete_mapped")
            self.assertEqual(len(bundle.item_id_mapping), 10)
            self.assertIn("### CQE03_01", bundle.text); self.assertIn("### CQE03_20", bundle.text)
            self.assertEqual(bundle.item_id_mapping[0], {"item_id": "CQE03_01", "evidence_heading_id": "CQE03_11"})

    def test_exact_current_ten_index_is_unambiguous_and_uses_current_headings(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); extra = root / "extra"; extra.mkdir(); mapping = root / "map.csv"
            self.write_index(extra, self.expected); self.write_mapping(mapping)
            bundle = self.build(extra, mapping)
            self.assertEqual(bundle.evidence_index_layout, "current_10")
            self.assertEqual(bundle.item_id_mapping[0], {"item_id": "CQE03_01", "evidence_heading_id": "CQE03_01"})

    def declarative_fixture(self, root: Path, *, wrong_hash: bool = False, missing_block: bool = False) -> tuple[EvidenceBundle, Path]:
        criteria = [f"synthetic source criterion {index}" for index in range(1, 31)]
        entries = [{
            "task_id": "CQE01", "evidence_ref": f"E{index:03d}", "source_sequence": index,
            "title": f"Neutral scientific topic {index}",
            "source_criterion_sha256": "0" * 64 if wrong_hash and index == 1 else hashlib.sha256(criteria[index - 1].encode()).hexdigest(),
        } for index in range(1, 31)]
        catalog = root / "catalog.json"
        catalog.write_text(json.dumps({"schema_version": "cqe-declarative-evidence-catalog-v3", "entries": entries}), encoding="utf-8")
        blocks = []
        for index, criterion in enumerate(criteria, 1):
            if missing_block and index == 30:
                continue
            blocks.append(f"### CQE01_{index:02d} [I] critical=False\nCriterion: {criterion}\npayload-{index}\nScientificTrueFalse=True\n\n")
        text = "# demo_release deterministic evidence index: CQE01\n## Rubric-directed evidence\n\n" + "".join(blocks)
        bundle = EvidenceBundle(
            task_id="CQE01", run_id="1", source_root="synthetic", digest=hashlib.sha256(text.encode()).hexdigest(),
            text=text, file_count=1, evidence_mode="frozen", extra_digest="1" * 64,
            extra_schema_version="synthetic", extra_release="demo_release",
            item_id_mapping=({"item_id": "CQE01_01", "evidence_heading_id": "CQE01_01"},),
            evidence_index_layout="complete_mapped",
        )
        return bundle, catalog

    def test_declarative_display_removes_source_headings_and_preserves_payloads(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); bundle, catalog = self.declarative_fixture(root)
            with patch("cqe_eval.evidence._CATALOG_PATH", catalog):
                view = render_display_view(bundle)
                self.assertIn("# Scientific evidence index: CQE01", view.text)
                self.assertNotIn("CQE01_01 [I]", view.text)
                self.assertNotIn("Criterion: synthetic source criterion", view.text)
                self.assertNotIn("critical=False", view.text)
                self.assertIn("### E001 — Neutral scientific topic 1", view.text)
                self.assertEqual([line for line in view.text.splitlines() if line.startswith("payload-")], [f"payload-{index}" for index in range(1, 31)])
                self.assertEqual(declarative_reference(bundle, "CQE01_01"), "E001 — Neutral scientific topic 1")
                out = root / "example" / "evidence" / "CQEEI" / "run1" / "CQE01.md"
                write_bundle(out, bundle)
            frontmatter, body = out.read_text(encoding="utf-8").split("---\n", 2)[1:]
            metadata = json.loads(frontmatter)
            self.assertNotIn("text", metadata)
            self.assertNotIn("lineage", metadata)
            self.assertEqual(metadata["display_digest"], view.display_digest)
            self.assertEqual(body, "\n" + view.text)

    def test_declarative_catalog_and_source_fail_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bundle, catalog = self.declarative_fixture(root, wrong_hash=True)
            with patch("cqe_eval.evidence._CATALOG_PATH", catalog):
                with self.assertRaisesRegex(ValueError, "Criterion mismatch"):
                    render_display_view(bundle)
            bundle, catalog = self.declarative_fixture(root, missing_block=True)
            with patch("cqe_eval.evidence._CATALOG_PATH", catalog):
                with self.assertRaisesRegex(ValueError, "30-block"):
                    render_display_view(bundle)
            with self.assertRaises(FileNotFoundError):
                _catalog_entries("CQE01", root / "missing_catalog.json")
            data = json.loads(catalog.read_text(encoding="utf-8"))
            data["entries"][1]["evidence_ref"] = "E001"
            catalog.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "30 unique"):
                _catalog_entries("CQE01", catalog)
            bundle, catalog = self.declarative_fixture(root)
            data = json.loads(catalog.read_text(encoding="utf-8"))
            data["schema_version"] = "unsupported"
            catalog.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unsupported"):
                _catalog_entries("CQE01", catalog)
            bundle, catalog = self.declarative_fixture(root)
            data = json.loads(catalog.read_text(encoding="utf-8"))
            data["entries"][1]["title"] = data["entries"][0]["title"]
            catalog.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "titles are duplicated"):
                _catalog_entries("CQE01", catalog)

    def test_rejects_invalid_mapping_or_index(self):
        cases = ("duplicate_mapping", "missing_mapping", "wrong_criterion", "source_wrong_criterion", "source_missing_heading", "duplicate_heading", "bad_hash", "bad_task_run", "small_budget")
        for case in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as directory:
                root = Path(directory); extra = root / "extra"; extra.mkdir(); mapping = root / "map.csv"
                headings = [(f"CQE03_{index:02d}", f"other {index}") for index in range(1, 11)] + [(f"CQE03_{10 + index:02d}", criterion) for index, (_, criterion) in enumerate(self.expected, start=1)] + [(f"CQE03_{index:02d}", f"other {index}") for index in range(21, 31)]
                if case == "source_wrong_criterion":
                    headings[10] = ("CQE03_11", "wrong source criterion")
                if case == "source_missing_heading":
                    headings = [row for row in headings if row[0] != "CQE03_11"]
                if case == "duplicate_heading": headings.append(headings[0])
                self.write_index(extra, headings, task="CQE04" if case == "bad_task_run" else None, run="2" if case == "bad_task_run" else "1", bad_hash=case == "bad_hash")
                self.write_mapping(mapping, duplicate_source=case == "duplicate_mapping", missing=case == "missing_mapping", wrong_criterion=case == "wrong_criterion")
                with self.assertRaises((ValueError, FileNotFoundError)):
                    self.build(extra, mapping, limit=10 if case == "small_budget" else 40000)


if __name__ == "__main__":
    unittest.main()
