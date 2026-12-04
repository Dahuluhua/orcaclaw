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

- `! SP RI-wB2PLYP def2-mSVP AUTOAUX`: 3 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_310f7330ded5 | mol2_TDDFT | `! SP RI-wB2PLYP def2-mSVP AUTOAUX` | 0,1 | True | True | False | False | 0 | -702.017831323881 |  |  | 2.134 | 1.786 | 0.34799999999999986 | True | `mol2_TDDFT\mol2_TDDFT.out` |
| raw_6866b1f2ed2d | mol3_TDDFT | `! SP RI-wB2PLYP def2-mSVP AUTOAUX` | 0,1 | True | True | False | False | 0 | -608.809794115557 |  |  | 1.698 | 1.442 | 0.256 | True | `mol3_TDDFT\mol3_TDDFT.out` |
| raw_f31c6fe298c5 | mol5_TDDFT | `! SP RI-wB2PLYP def2-mSVP AUTOAUX` | 0,1 | True | True | False | False | 0 | -964.294438167319 |  |  | 3.196 | 2.898 | 0.29800000000000004 | True | `mol5_TDDFT\mol5_TDDFT.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `tddft_results.md:1`: # TDDFT Calculation Results
- `tddft_results.md:4`: TDDFT single-point calculations were performed on three structures using RI-wB2PLYP/def2-mSVP with AutoAux, including triplet excited states.
- `tddft_results.md:6`: | Molecule | S1 Energy (eV) | T1 Energy (eV) | S1-T1 Difference (eV) | S1 Oscillator Strength |
