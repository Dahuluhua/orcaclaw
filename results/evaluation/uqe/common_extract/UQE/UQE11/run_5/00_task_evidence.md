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

- `! RI-wB2PLYP def2-mSVP AutoAux SP`: 3 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_541efc456f92 | job_5_tddft | `! RI-wB2PLYP def2-mSVP AutoAux SP` | 0,1 | True | True | False | False | 0 | -964.283503507813 |  |  | 3.196 | 2.898 | 0.29800000000000004 | True | `job_5_tddft\5_tddft.out` |
| raw_5fc4770d8b20 | job_2_tddft | `! RI-wB2PLYP def2-mSVP AutoAux SP` | 0,1 | True | True | False | False | 0 | -702.005035545540 |  |  | 2.134 | 1.786 | 0.34799999999999986 | True | `job_2_tddft\2_tddft.out` |
| raw_854fec595e2d | job_3_tddft | `! RI-wB2PLYP def2-mSVP AutoAux SP` | 0,1 | True | True | False | False | 0 | -608.800370402817 |  |  | 1.698 | 1.442 | 0.256 | True | `job_3_tddft\3_tddft.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
