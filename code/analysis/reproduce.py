"""Rebuild published evaluations from archived judgments without model calls.

Run from any directory. All generated files go to a new --output directory.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]


def run(script: Path, *args: object) -> None:
    subprocess.run([sys.executable, "-B", str(script), *map(str, args)], check=True,
                   env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"})


def compare_csv(expected: Path, actual: Path, tolerance: float = 1e-10) -> None:
    def read(path):
        with path.open(encoding="utf-8-sig", newline="") as handle:
            return list(csv.reader(handle))
    a, b = read(expected), read(actual)
    if len(a) != len(b):
        raise ValueError(f"Row count differs: {expected.name}")
    for row_index, (left, right) in enumerate(zip(a, b)):
        if len(left) != len(right):
            raise ValueError(f"Column count differs: {expected.name}, row {row_index}")
        for column, (x, y) in enumerate(zip(left, right)):
            if x == y:
                continue
            try:
                equal = abs(float(x) - float(y)) <= tolerance
            except ValueError:
                equal = False
            if not equal:
                raise ValueError(f"Cell differs: {expected.name}, row {row_index}, column {column}: {x!r} / {y!r}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New directory, outside results/")
    parser.add_argument("--suite", choices=["all", "uqe", "cqe", "sqt", "process"], default="all")
    args = parser.parse_args()
    output = args.output.resolve()
    source = ROOT / "results" / "evaluation"
    if output.exists() or ROOT / "results" in output.parents:
        parser.error("Use a new output directory outside results/.")
    output.mkdir(parents=True)
    started = time.perf_counter()
    completed = {}
    for suite in (["uqe", "cqe", "sqt", "process"] if args.suite == "all" else [args.suite]):
        target = output / suite
        if suite == "uqe":
            shutil.copytree(source / suite, target)
            run(ROOT / "code/evaluators/uqe/scripts/finalize_existing_judge5.py", "--work-root", target)
            reports = sorted((source / suite / "summary").glob("*.csv"))
            for path in reports:
                compare_csv(path, target / "summary" / path.name)
            completed[suite] = {"judge_responses": 300, "matched_csv_reports": len(reports)}
        elif suite == "cqe":
            run(ROOT / "code/evaluators/cqe/code/scripts/frozen_full15_offline_replay.py",
                "--merged-root", source / suite, "--output", target)
            completed[suite] = {"judge_responses": 375, "matched_reports": 8}
        elif suite == "sqt":
            target.mkdir()
            run(ROOT / "code/analysis/reproduce_sqt.py", "--output", target)
            reports = sorted(target.glob("*.csv"))
            for path in reports:
                compare_csv(source / suite / path.name, path)
            completed[suite] = {"judge_responses": 35, "matched_csv_reports": len(reports)}
        else:
            shutil.copytree(source / suite, target)
            run(ROOT / "code/evaluators/process/verify_archive.py", "--output-root", target)
            completed[suite] = {"sessions": 75, "item_judgments": 7500, "matched_reports": 7}
        print(f"PASS: {suite}", flush=True)
    report = {"status": "PASS", "api_calls": 0, "suites": completed,
              "seconds": round(time.perf_counter() - started, 2), "python": sys.version}
    (output / "reproduction.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
