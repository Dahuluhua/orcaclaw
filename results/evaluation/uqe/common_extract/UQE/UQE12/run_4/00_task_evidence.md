# Deterministic artifact evidence: UQE12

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
| raw_3a0d406a77d2 | 3_TDDFT_SP | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -608.800370472746 |  |  | 1.698 | 1.442 | 0.256 | True | `3_TDDFT_SP\3_TDDFT_SP.out` |
| raw_91e5da61d9d1 | 5_TDDFT_SP | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -964.283503470152 |  |  | 3.196 | 2.898 | 0.29800000000000004 | True | `5_TDDFT_SP\5_TDDFT_SP.out` |
| raw_f2e82e758fdd | 2_TDDFT_SP | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -702.005035528244 |  |  | 2.134 | 1.786 | 0.34799999999999986 | True | `2_TDDFT_SP\2_TDDFT_SP.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `tddft_results_summary.md:1`: # TDDFT Calculation Results Summary
- `tddft_results_summary.md:5`: - Calculation type: Single-point TDDFT
- `tddft_results_summary.md:6`: - Charge: Neutral molecules
- `tddft_results_summary.md:8`: ## Excited State Properties
- `tddft_results_summary.md:10`: | Molecule | S1 Energy (eV) | T1 Energy (eV) | S1-T1 Gap (eV) | Oscillator Strength (S1) |
- `tddft_results_summary.md:18`: The excited state calculations revealed distinct electronic properties for each molecule:
- `tddft_results_summary.md:20`: 1. Molecule 2 shows an S1-T1 gap of 0.348 eV with moderate oscillator strength.
- `tddft_results_summary.md:21`: 2. Molecule 3 has the smallest S1-T1 gap (0.256 eV) and the lowest oscillator strength, suggesting weaker absorption.
- `tddft_results_summary.md:22`: 3. Molecule 5 exhibits the highest S1 energy (3.196 eV) and the strongest oscillator strength, indicating it may have the strongest absorption among the three molecules.
