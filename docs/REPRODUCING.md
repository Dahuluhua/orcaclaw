# Reproduction

Run all commands from the package root after installing `requirements-analysis.txt`. Each `--output` path must be new and outside `results/`.

## Evaluation summaries

```bash
python -B code/analysis/reproduce.py --output reproduced/evaluation
```

Select one evaluation family when needed:

```bash
python -B code/analysis/reproduce.py \
  --suite uqe \
  --output reproduced/uqe
```

Valid suite names are `uqe`, `cqe`, `sqt`, and `process`.

## Action statistics

```bash
python -B code/analysis/reproduce_actions.py \
  --output reproduced/actions
```

For table-only checks without extracting raw sessions:

```bash
python -B code/analysis/reproduce_actions.py \
  --tables-only \
  --output reproduced/actions-tables
```

## Evaluator tests

```bash
python -B code/analysis/run_tests.py \
  --output reproduced/evaluator-tests
```

These commands operate on the recorded evaluation and run artifacts. They do not start OpenClaw, ORCA, Neo4j, or a model service.
