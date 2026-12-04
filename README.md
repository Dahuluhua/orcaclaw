# ORCACLAW Code and Data

This package contains the source code, evaluation inputs, recorded outputs, and analysis tools used for the ORCACLAW study.

## Layout

| Path | Purpose |
| --- | --- |
| `code/agent/` | ORCACLAW agent source code |
| `code/evaluators/` | UQE, CQE, SQT, and process evaluators |
| `code/analysis/` | Offline reproduction and analysis entry points |
| `code/knowledge_graph_builder/` | Knowledge-graph construction code |
| `data/tasks/` | Task definitions and evaluation questionnaires |
| `results/evaluation/` | Recorded evaluation evidence and reports |
| `results/action_statistics/` | Recorded execution and planning statistics |
| `results/raw_runs/` | Session and calculation archives |
| `results/knowledge_graph/` | Knowledge-graph data |

## Complete research package

Download [ORCACLAW-research-package.zip](https://github.com/Dahuluhua/orcaclaw/releases/tag/research-2026-12-04) from the research release for the complete code and data bundle. Its SHA-256 checksum is recorded in [RELEASE_SHA256SUMS](RELEASE_SHA256SUMS); the extracted package includes a per-file `MANIFEST.sha256`.

The Git repository contains the source code, task definitions, evaluation evidence, and derived statistics. The large run archives under `results/raw_runs/`, the Neo4j dump, and `manual_sections.zip` are distributed in the release ZIP. Use the extracted complete package for raw-session analysis or knowledge-graph restoration. GitHub's automatically generated source ZIP does not include those data files.

## Installation

Python 3.10 or later is recommended for offline analysis.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-analysis.txt
```

Agent deployment has additional external requirements. See [Installation](docs/INSTALLATION.md).

## Execution

Rebuild the recorded evaluation summaries and action statistics into new output directories:

```bash
python -B code/analysis/reproduce.py --output reproduced/evaluation
python -B code/analysis/reproduce_actions.py --output reproduced/actions
```

Use `--suite uqe`, `--suite cqe`, `--suite sqt`, or `--suite process` with `reproduce.py` to run one evaluation family. Use `--tables-only` with `reproduce_actions.py` when raw-session extraction is not required.

## Evaluation tests

```bash
python -B code/analysis/run_tests.py --output reproduced/evaluator-tests
```

Generated files must be written to a new directory outside `results/`. See [Reproduction](docs/REPRODUCING.md) and the [Data guide](docs/DATA_GUIDE.md) for the input/output mapping.

## License and citation

Original source code is licensed under `LICENSE`; original research data is licensed under `LICENSE-DATA`. Third-party materials retain their own terms as described in `THIRD_PARTY_NOTICES.md`. Citation metadata are provided in `CITATION.cff`.
