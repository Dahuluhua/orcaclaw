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
| raw_5eb71806deed | compound_2_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -702.005035541788 |  |  | 2.134 | 1.786 | 0.34799999999999986 | True | `compound_2_TDDFT\compound_2.out` |
| raw_8a8668e949ee | compound_5_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -964.283503479941 |  |  | 3.196 | 2.898 | 0.29800000000000004 | True | `compound_5_TDDFT\compound_5.out` |
| raw_c9b1522592e4 | compound_3_TDDFT | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -608.800370377372 |  |  | 1.698 | 1.442 | 0.256 | True | `compound_3_TDDFT\compound_3.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
