"""Aggregate the 35 archived SQT judgments with the original reporting code."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code/evaluators/sqt"))
from sqt_eval.questionnaire import parse_questionnaire
from sqt_eval.reporting import write_all_reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    source = ROOT / "results/evaluation/sqt"
    if args.output.resolve() == source or source in args.output.resolve().parents:
        parser.error("Output must be separate from the archived judgments")
    responses = [json.loads(p.read_text(encoding="utf-8"))
                 for p in sorted((source / "raw_judge_responses").glob("*.json"))]
    if len(responses) != 35:
        raise ValueError("Expected seven tasks and five judge repeats")
    rubrics = parse_questionnaire(ROOT / "code/evaluators/sqt/SQT_Completion_Questionnaire_7x10_binary.md")
    args.output.mkdir(parents=True, exist_ok=True)
    summary = write_all_reports(args.output, responses, rubrics)
    if summary != json.loads((source / "summary.json").read_text(encoding="utf-8")):
        raise ValueError("Rebuilt SQT summary differs from the archived summary")
    print("PASS: SQT summary matches archived judgments")


if __name__ == "__main__":
    main()
