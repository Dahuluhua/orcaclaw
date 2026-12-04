from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from cqe_eval.questionnaire import parse_questionnaire
from cqe_eval.reporting import write_all_reports
from cqe_eval.config import TASK_IDS


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Freeze one completed physical run and build independent CQE reports."
    )
    parser.add_argument("--source-output", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--run-id", default="1")
    return parser.parse_args()


def load_run_responses(
    source: Path, run_id: str, expected_tasks: set[str], items_per_task: int
) -> list[dict[str, Any]]:
    response_dir = source / "raw_judge_responses"
    responses = []
    for path in sorted(response_dir.glob("*.json")):
        response = json.loads(path.read_text(encoding="utf-8"))
        if str(response.get("run_id")) == run_id:
            responses.append(response)

    found_tasks = {str(response.get("task_id")) for response in responses}
    if found_tasks != expected_tasks or len(responses) != len(expected_tasks):
        raise RuntimeError(
            f"Run {run_id} is incomplete: expected {sorted(expected_tasks)}, "
            f"found {sorted(found_tasks)}"
        )

    for response in responses:
        scores = response.get("result", {}).get("scores", [])
        if len(scores) != items_per_task:
            raise RuntimeError(
                f"{response.get('task_id')} run {run_id}: expected {items_per_task} item scores"
            )
        invalid = [row.get("score") for row in scores if row.get("score") not in (0, 1)]
        if invalid:
            raise RuntimeError(
                f"{response.get('task_id')} run {run_id}: invalid binary scores {invalid}"
            )
    return responses


def main() -> int:
    args = parse_args()
    source = args.source_output.resolve()
    output = args.output.resolve()
    run_id = str(args.run_id)

    source_config = json.loads((source / "run_config.json").read_text(encoding="utf-8"))
    questionnaire = Path(source_config["questionnaire"])
    metadata_path = Path(source_config["metadata"])
    rubrics = parse_questionnaire(questionnaire)
    expected_tasks = set(TASK_IDS)
    if set(rubrics) != expected_tasks:
        raise RuntimeError(f"Questionnaire task set must be {sorted(expected_tasks)}")
    items_per_task = len(next(iter(rubrics.values())).items)
    if items_per_task != 10 or any(len(rubric.items) != items_per_task for rubric in rubrics.values()):
        raise RuntimeError("CQE 15x10 protocol requires exactly 10 items for every retained task")
    responses = load_run_responses(source, run_id, expected_tasks, items_per_task)
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))

    output.mkdir(parents=True, exist_ok=True)
    response_output = output / "raw_judge_responses"
    response_output.mkdir(parents=True, exist_ok=True)
    for response in responses:
        filename = f"{response['task_id']}__run{run_id}.json"
        shutil.copy2(source / "raw_judge_responses" / filename, response_output / filename)

    source_evidence = source / "evidence" / f"run{run_id}"
    if not source_evidence.is_dir():
        raise FileNotFoundError(source_evidence)
    shutil.copytree(
        source_evidence,
        output / "evidence" / f"run{run_id}",
        dirs_exist_ok=True,
    )

    run_config = dict(source_config)
    run_config.update(
        {
            "output": str(output),
            "runs": [run_id],
            "physical_runs": 1,
            "expected_runs": 1,
            "jobs": len(expected_tasks),
            "items_per_task": items_per_task,
            "items": len(expected_tasks) * items_per_task,
            "interim_single_run_report": True,
            "source_full_run_output": str(source),
            "subset_rule": f"Only completed physical run {run_id}; no other runs included.",
        }
    )
    (output / "run_config.json").write_text(
        json.dumps(run_config, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    summary = write_all_reports(output, responses, rubrics, metadata)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
