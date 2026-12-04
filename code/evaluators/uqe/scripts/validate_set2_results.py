"""Offline validation of existing judge evidence and RAW item-scoring records.

No dependency on deleted run_scores.csv; no imports from LLM/extraction modules.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def validate(output_root: Path) -> list[str]:
    errors: list[str] = []
    details_path = output_root / "tables" / "score_details_120_items.csv"
    manifest_path = output_root / "audit" / "blind_pair_manifest_PRIVATE.csv"
    if not details_path.is_file() or not manifest_path.is_file():
        return [f"Missing RAW detail or blind manifest: {output_root}"]
    details = load_csv(details_path)
    manifest = load_csv(manifest_path)
    expected = len(manifest) * 2 * 10
    if len(details) != expected:
        errors.append(f"Expected {expected} detail rows, got {len(details)}")
    if len(manifest) != 60:
        errors.append(f"Expected 60 pairs (12 tasks×5 judges), got {len(manifest)}")
    if len(set(r["pair_id"] for r in manifest)) != len(manifest):
        errors.append("Duplicate pair_id in manifest")
    if len(set(r["item_id"] for r in details)) != 120:
        errors.append("Expected 120 unique questionnaire items")
    invalid_scores = sorted({r["score"] for r in details} - {"0", "1", "N/A"})
    if invalid_scores:
        errors.append(f"Invalid binary score(s): {invalid_scores}")
    actual_counts = Counter(r["pair_id"] for r in details)
    for row in manifest:
        pair_id = row["pair_id"]
        if actual_counts[pair_id] != 20:
            errors.append(f"{pair_id}: expected 20 scored candidate-item rows, got {actual_counts[pair_id]}")
        response_path = output_root / "raw_judge_responses" / f"{pair_id}.json"
        if not response_path.is_file():
            errors.append(f"Missing response {pair_id}")
            continue
        response = json.loads(response_path.read_text(encoding="utf-8"))
        expected_hashes = {"A": row["candidate_A_digest"], "B": row["candidate_B_digest"]}
        if response.get("evidence_digest") != expected_hashes:
            errors.append(f"Evidence digest mismatch {pair_id}")
        if not re.fullmatch(r"[0-9a-f]{64}", str(response.get("request_fingerprint", ""))):
            errors.append(f"Missing/invalid request fingerprint {pair_id}")
        if int(response.get("judge_round", 0)) != int(row["judge_round"]):
            errors.append(f"Judge round mismatch {pair_id}")
    if set(actual_counts) != {r["pair_id"] for r in manifest}:
        errors.append("RAW score detail pair IDs do not match private manifest")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate existing raw judge results offline")
    parser.add_argument("--output-root", type=Path, required=True)
    args = parser.parse_args()
    errors = validate(args.output_root)
    if errors:
        print("VALIDATION FAILED\n" + "\n".join(errors))
        return 1
    print(f"VALIDATION PASS: {args.output_root.name}, all raw judgments and cached digests match")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
