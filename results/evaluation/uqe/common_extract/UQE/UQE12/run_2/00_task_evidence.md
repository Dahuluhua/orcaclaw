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
| Hirshfeld charges | 0/3 |
| TDDFT excited states | 3/3 |
| fosc(P2) table | 3/3 |

## Input methods observed

- `! SP B3LYP def2-mSVP`: 3 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_7a78a7796f23 | 2_TDDFT | `! SP B3LYP def2-mSVP` | 0,1 | True | True | False | False | 0 | -703.809150582454 |  |  | 1.795 | 1.428 | 0.367 | True | `2_TDDFT\2_tddft.out` |
| raw_a36af12e7f8e | 5_TDDFT | `! SP B3LYP def2-mSVP` | 0,1 | True | True | False | False | 0 | -966.721088050612 |  |  | 2.741 | 2.404 | 0.3370000000000002 | True | `5_TDDFT\5_tddft.out` |
| raw_e49a2dd83792 | 3_TDDFT | `! SP B3LYP def2-mSVP` | 0,1 | True | True | False | False | 0 | -610.384567704783 |  |  | 1.466 | 1.117 | 0.349 | True | `3_TDDFT\3_tddft.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `tddft_results_report.md:1`: # TDDFT Calculation Results
- `tddft_results_report.md:4`: - TDDFT single-point calculations using B3LYP/def2-mSVP
- `tddft_results_report.md:6`: - All systems calculated with charge 0, multiplicity 1
- `tddft_results_report.md:10`: | Molecule | S1 Energy (eV) | T1 Energy (eV) | S1-T1 Energy Gap (eV) | Oscillator Strength to S1 |
- `tddft_results_report.md:20`: 1. Molecule 3 has the lowest S1 excitation energy (1.466 eV), followed by Molecule 2 (1.795 eV) and Molecule 5 (2.741 eV).
- `tddft_results_report.md:21`: 2. All three molecules show similar S1-T1 energy gaps in the range of 0.337-0.367 eV.
- `tddft_results_report.md:22`: 3. Molecule 2 has the highest oscillator strength (0.02236), indicating it would have the strongest absorption among the three.
