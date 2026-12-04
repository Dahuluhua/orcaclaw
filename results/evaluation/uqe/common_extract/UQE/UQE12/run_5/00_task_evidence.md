# Deterministic artifact evidence: UQE12

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 6. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 6/6 |
| SCF convergence marker | 6/6 |
| geometry optimization convergence | 0/6 |
| frequency block | 0/6 |
| final energy | 6/6 |
| enthalpy | 0/6 |
| Gibbs free energy | 0/6 |
| MO table | 6/6 |
| Mulliken charges | 6/6 |
| Loewdin charges | 6/6 |
| Hirshfeld charges | 6/6 |
| TDDFT excited states | 6/6 |
| fosc(P2) table | 6/6 |

## Input methods observed

- `! SP RI-wB2PLYP def2-mSVP AutoAux`: 6 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_2c4151696707 | 2_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -702.005006264249 |  |  | 2.135 | 1.787 | 0.34799999999999986 | True | `2_TDDFT\2_TDDFT_triplet.out` |
| raw_654f782c1adc | 3_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -608.800363616126 |  |  | 1.698 |  |  | True | `3_TDDFT\3_TDDFT.out` |
| raw_6b5eca44efa7 | 2_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -702.005006264249 |  |  | 2.135 |  |  | True | `2_TDDFT\2_TDDFT.out` |
| raw_a391fa7ad97e | 5_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -964.283501754480 |  |  | 3.196 | 2.898 | 0.29800000000000004 | True | `5_TDDFT\5_TDDFT_triplet.out` |
| raw_adba4e26ece8 | 5_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -964.283496716526 |  |  | 3.196 |  |  | True | `5_TDDFT\5_TDDFT.out` |
| raw_b0aa5d20450e | 3_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -608.800363616126 |  |  | 1.698 | 1.442 | 0.256 | True | `3_TDDFT\3_TDDFT_triplet.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `tddft_results_summary.md:1`: # TDDFT Calculation Results
- `tddft_results_summary.md:5`: - **Calculation Type**: Single-point TDDFT
- `tddft_results_summary.md:10`: | Structure | S1 Energy (eV) | T1 Energy (eV) | S1-T1 Gap (eV) | Oscillator Strength to S1 |
