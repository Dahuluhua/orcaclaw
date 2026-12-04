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

- `! SP PBE def2-SV(P)`: 3 unique records
- `! SP RI-wB2PLYP def2-mSVP AutoAux`: 3 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_413700a7acc8 | 5_TDDFT | `! SP PBE def2-SV(P)` | 0,1 | True | True | False | False | 0 | -965.482297228851 |  |  | 2.187 | 1.995 | 0.19199999999999973 | True | `5_TDDFT\5.out` |
| raw_577dbe0fcc14 | 3_TDDFT | `! SP PBE def2-SV(P)` | 0,1 | True | True | False | False | 0 | -609.597536774842 |  |  | 1.306 | 1.007 | 0.29900000000000015 | True | `3_TDDFT\3.out` |
| raw_712b0702b84b | 5_TDDFT_wB2PLYP | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -964.283483059025 |  |  | 3.196 | 2.892 | 0.30400000000000027 | True | `5_TDDFT_wB2PLYP\5.out` |
| raw_d2651aae0f07 | 3_TDDFT_wB2PLYP | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -608.800371563093 |  |  | 1.698 | 1.442 | 0.256 | True | `3_TDDFT_wB2PLYP\3.out` |
| raw_e31958557ffa | 2_TDDFT_wB2PLYP | `! SP RI-wB2PLYP def2-mSVP AutoAux` | 0,1 | True | True | False | False | 0 | -702.005034247293 |  |  | 2.134 | 1.786 | 0.34799999999999986 | True | `2_TDDFT_wB2PLYP\2.out` |
| raw_f8f266b7f958 | 2_TDDFT | `! SP PBE def2-SV(P)` | 0,1 | True | True | False | False | 0 | -702.904265339670 |  |  | 1.419 | 1.175 | 0.244 | True | `2_TDDFT\2.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
