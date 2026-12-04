# UQE-best5 vs ORCACLAW — corrected offline run-level statistics

## Primary result (100-point scale)

**Mean ± SD is calculated from FIVE run/manifest-slot scores, NOT from five judge repeats.**
Sample SD uses n−1; the min–max range is an observed range, not a CI.

| System | Mean ± run/slot SD | Min–Max | Lower / upper deviation | Five run/slot scores |
|---|---:|---:|---:|---|
| UQE-best5 | 65.70 ± 7.52 | [56.83, 72.83] | −8.87 / +7.13 | 58.83, 67.50, 72.83, 72.50, 56.83 |
| ORCACLAW | 82.37 ± 4.13 | [75.67, 86.17] | −6.70 / +3.80 | 86.17, 75.67, 84.67, 81.33, 84.00 |
| ORCACLAW_minus_UQE | 16.67 ± 9.76 | [8.17, 27.33] | −8.50 / +10.67 | 27.33, 8.17, 11.83, 8.83, 27.17 |

## Per-task results

| Task | UQE-best5 Mean ± SD [Min,Max] | ORCACLAW Mean ± SD [Min,Max] | OC−UQE paired-slot Mean ± SD |
|---|---:|---:|---:|
| UQE01 | 96.80 ± 3.35 [92.00, 100.00] | 95.60 ± 6.39 [86.00, 100.00] | -1.20 ± 7.69 |
| UQE02 | 54.80 ± 15.53 [28.00, 68.00] | 67.60 ± 5.55 [62.00, 74.00] | +12.80 ± 18.90 |
| UQE03 | 80.00 ± 27.20 [32.00, 98.00] | 84.80 ± 24.36 [42.00, 100.00] | +4.80 ± 44.29 |
| UQE04 | 60.00 ± 18.22 [36.00, 86.00] | 80.00 ± 3.74 [74.00, 84.00] | +20.00 ± 21.45 |
| UQE05 | 75.60 ± 16.88 [56.00, 94.00] | 75.20 ± 17.53 [44.00, 86.00] | -0.40 ± 15.84 |
| UQE06 | 89.60 ± 10.99 [72.00, 98.00] | 70.80 ± 7.29 [60.00, 80.00] | -18.80 ± 17.18 |
| UQE07 | 30.40 ± 12.28 [22.00, 52.00] | 85.60 ± 8.76 [70.00, 90.00] | +55.20 ± 20.91 |
| UQE08 | 46.80 ± 16.65 [24.00, 66.00] | 97.60 ± 3.29 [92.00, 100.00] | +50.80 ± 16.10 |
| UQE09 | 63.20 ± 18.47 [40.00, 84.00] | 69.60 ± 16.99 [44.00, 90.00] | +6.40 ± 20.80 |
| UQE10 | 48.80 ± 13.31 [36.00, 70.00] | 90.80 ± 8.90 [80.00, 100.00] | +42.00 ± 9.49 |
| UQE11 | 83.20 ± 15.01 [64.00, 100.00] | 86.40 ± 8.88 [76.00, 100.00] | +3.20 ± 14.87 |
| UQE12 | 59.20 ± 12.05 [46.00, 72.00] | 84.40 ± 3.29 [80.00, 88.00] | +25.20 ± 10.35 |

## Definition of run / pairing

- Each (task, system, slot) has 5 LLM judge results; their five 100-point scores are averaged to ONE slot score. The judge variance is never reported.
- Each task has 5 selected observations. Per-task Mean/SD/Min/Max are computed over those FIVE values.
- Each of the 5 slots has an overall score: equal average of all 12 task scores. Overall Mean/SD/Min/Max are computed over the FIVE slot scores.
- ORCACLAW slot k is physical run k. UQE slot k is a task-specific Top5 selected source run; UQE's cross-task slot score is a composite, **not** a complete independent UQE run.
- The OC−UQE comparison is paired by predetermined manifest slot k, **not** by identical physical source-run identity. Its SD describes five slot contrasts; do not treat it as a physically matched-run inferential SD.
- UQE's intentional 10-select-best-5 selection is retained without modification; this is a favorable UQE baseline and must be disclosed when comparing systems.
- Item and dimension tables also average judges first, then describe five run/slot values; dimension averages weight every applicable rubric item equally.
- All analysis is offline from score_details_120_items.csv and pairing_manifest_best5_60rows.csv. No .env, extraction, network or judge API is used.

## Regeneration (offline)

```bash
python scripts/finalize_existing_judge5.py --work-root /path/to/clean_experiment_root
```
