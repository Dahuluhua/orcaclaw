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
| raw_69027cc4cc96 | mol5_tddft_job | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -964.283503418555 |  |  | 3.196 | 2.898 | 0.29800000000000004 | True | `mol5_tddft_job\mol5_tddft.out` |
| raw_7700fbe832f4 | mol3_tddft_job | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -608.800370463011 |  |  | 1.698 | 1.442 | 0.256 | True | `mol3_tddft_job\mol3_tddft.out` |
| raw_91b8b28b87b8 | mol2_tddft_job | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -702.005035469346 |  |  | 2.134 | 1.786 | 0.34799999999999986 | True | `mol2_tddft_job\mol2_tddft.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `jobinfo\excited_state_data.md:2`: # Excited State Data
- `jobinfo\excited_state_data.md:4`: | Molecule | S1 Energy (eV) | T1 Energy (eV) | Oscillator Strength (S1, fosc) |
- `results\final_excited_state_report.md:1`: # Excited State Calculation Results
- `results\final_excited_state_report.md:3`: ## Summary of TDDFT Calculations (RI-wB2PLYP/def2-mSVP)
- `results\final_excited_state_report.md:5`: | Molecule | S1 Energy (eV) | T1 Energy (eV) | S1-T1 Energy Gap (eV) | Oscillator Strength (S1) |
- `results\final_excited_state_report.md:15`: - Both singlet and triplet excited states were calculated
- `results\final_excited_state_report.md:16`: - Oscillator strength values correspond to fosc(P2) in the output
