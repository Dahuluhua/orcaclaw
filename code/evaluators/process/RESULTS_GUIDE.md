# Reading the current v3 evaluation outputs

The result set is `outputs_v3/CQE15_runs_final/`. It contains **75 complete sessions**, one for each `(run, CQE)` pair, and **7,500 judgments** (75 × 20 rubric items × 5 repeats). The root `judge_manifest.csv` reports all 75 sessions as complete.

## Root files

| File | Contents |
|:--|:--|
| `extraction_manifest.csv` | The 75 source sessions, extraction counts, warnings, and output locations. |
| `judge_manifest.csv` | Completion status and expected/completed judgment counts for each session. |
| `item_positive_rate_and_repeat_agreement.csv` | Positive-judgment rate and five-repeat agreement for each AP01–AP20 item. |
| `scores_by_session_repeat_dimension.csv` | Per-session, per-repeat overall and dimension scores. |
| `scores_by_session_mean.csv` | Session means across the five judge repeats. |
| `scores_by_task.csv` | Aggregation by CQE task and dimension. |
| `scores_dataset.csv` | Dataset-level aggregation by dimension and overall. |
| `rubric_used.md` | Exact frozen rubric bytes used by the archived judgments. |

The current dataset-level overall mean recorded in `scores_dataset.csv` is **0.8508 across 75 complete sessions**. This is an evaluator output, not an independent validation of scientific correctness.

## Per-session files

Each `runN/CQEN/session/<UUID>/` directory contains:

- `summary.json`: source provenance, event/tool counts, runtime metrics, and warnings.
- `event_ledger.json` and `event_ledger.csv`: the complete redacted event ledger with stable `E` IDs.
- `behavior_spans.csv`: heuristic navigation spans; these are not scores.
- `session_report.md`: the evidence report supplied to the item judge.
- `judgments.jsonl`: 100 item judgments (20 items × 5 repeats), including rubric/report hashes and model metadata.
- `scores.json`: saved per-repeat, per-dimension, and session aggregate scores.

## Reproducibility checks

`python verify_archive.py` re-validates judgment provenance and saved scores and regenerates the root aggregate tables without contacting the judge model. Re-running the full extraction requires the original 75-session raw CQE15 dataset.

The two event-ledger representations (`.json` and `.csv`) are intentionally both retained: JSON preserves structured audit content while CSV is convenient for spreadsheet inspection.
