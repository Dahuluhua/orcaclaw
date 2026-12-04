# Deterministic artifact evidence: UQE11

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 3. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 3/3 |
| SCF convergence marker | 3/3 |
| geometry optimization convergence | 0/3 |
| frequency block | 0/3 |
| final energy | 3/3 |
| enthalpy | 0/3 |
| Gibbs free energy | 0/3 |
| MO table | 3/3 |
| Mulliken charges | 3/3 |
| Loewdin charges | 3/3 |
| Hirshfeld charges | 3/3 |
| TDDFT excited states | 3/3 |
| fosc(P2) table | 3/3 |

## Input methods observed

- `! SP RI-wB2PLYP def2-mSVP AutoAux`: 3 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_062b1da1aef0 | molecule_2_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -702.005035528244 |  |  | 2.134 | 1.786 | 0.34799999999999986 | True | `molecule_2_TDDFT\molecule2_tddft.out` |
| raw_236b85c5f55e | molecule_3_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -608.800370472746 |  |  | 1.698 | 1.442 | 0.256 | True | `molecule_3_TDDFT\molecule3_tddft.out` |
| raw_338332ddba21 | molecule_5_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -964.283503470152 |  |  | 3.196 | 2.898 | 0.29800000000000004 | True | `molecule_5_TDDFT\molecule5_tddft.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `tddft_results_summary.md:1`: # TDDFT Calculation Results
- `tddft_results_summary.md:3`: ## Summary of Excited State Properties
- `tddft_results_summary.md:5`: | Molecule | S1 Energy (eV) | T1 Energy (eV) | S1-T1 Difference (eV) | Oscillator Strength (fosc) |
