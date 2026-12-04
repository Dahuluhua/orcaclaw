# Data guide

## Task families

- `UQE01`–`UQE12`: university-level quantum chemistry exercises.
- `CQE01`–`CQE15`: computational quantum chemistry exercises.
- `SQT01`–`SQT07`: specialized quantum chemistry tasks.

Task definitions and questionnaires are stored under `data/tasks/`. Evaluator-specific prompts and protocol files are stored under `code/evaluators/`.

## Recorded evaluation data

- `results/evaluation/uqe/`: UQE evidence and summaries.
- `results/evaluation/cqe/`: CQE evidence, paired judgments, and reports.
- `results/evaluation/sqt/`: SQT evidence, judge responses, and reports.
- `results/evaluation/process/`: process-evaluation records and rubric outputs.

## Recorded execution data

- `results/action_statistics/`: derived execution, planning, entity, and timing tables.
- `results/raw_runs/`: session and calculation archives used by the offline action analysis.
- `results/knowledge_graph/`: graph data used by the agent and graph-building code.

The files under `results/` are inputs to the reproduction commands and should remain unchanged. Write generated outputs to a new directory such as `reproduced/`.
