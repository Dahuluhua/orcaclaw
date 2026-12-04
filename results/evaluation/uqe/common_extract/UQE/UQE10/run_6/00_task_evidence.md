# Deterministic artifact evidence: UQE10

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 9. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 9/9 |
| SCF convergence marker | 9/9 |
| geometry optimization convergence | 9/9 |
| frequency block | 8/9 |
| final energy | 9/9 |
| enthalpy | 8/9 |
| Gibbs free energy | 8/9 |
| MO table | 9/9 |
| Mulliken charges | 9/9 |
| Loewdin charges | 9/9 |
| Hirshfeld charges | 9/9 |
| TDDFT excited states | 0/9 |
| fosc(P2) table | 0/9 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G* CPCM(Water)`: 8 unique records
- `! OPT B3LYP 6-31G* CPCM(Water)`: 1 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_07e5e9bc1d5c | acetic_acid_optfreq | `! OPT FREQ B3LYP 6-31G* CPCM(Water)` | 0,1 | True | True | True | True | 0 | -228.968762523840 | -228.90160851 | -228.93401544 |  |  |  | False | `acetic_acid_optfreq\acetic_acid_optfreq.out` |
| raw_17a98b5650eb | chlorofluoroacetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* CPCM(Water)` | -1,1 | True | True | True | True | 0 | -787.219381831212 | -787.18002242 | -787.21699482 |  |  |  | False | `chlorofluoroacetate_ion_optfreq\chlorofluoroacetate_ion_optfreq.out` |
| raw_297c9116b9f1 | acetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* CPCM(Water)` | -1,1 | True | True | True | True | 0 | -228.483439131109 | -228.42944998 | -228.46232720 |  |  |  | False | `acetate_ion_optfreq\acetate_ion_optfreq.out` |
| raw_2d5dcb9a0ae9 | proton_optfreq | `! OPT B3LYP 6-31G* CPCM(Water)` | 1,2 | True | True | True | False | 0 | -0.767051830314 |  |  |  |  |  | False | `proton_optfreq\proton_optfreq.out` |
| raw_47f3d13ea5a8 | chlorofluoroacetic_acid_optfreq | `! OPT FREQ B3LYP 6-31G* CPCM(Water)` | 0,1 | True | True | True | True | 0 | -787.683124218248 | -787.63075005 | -787.66794756 |  |  |  | False | `chlorofluoroacetic_acid_optfreq\chlorofluoroacetic_acid_optfreq.out` |
| raw_689f58b65996 | chloroacetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* CPCM(Water)` | -1,1 | True | True | True | True | 0 | -688.021593070717 | -687.97520581 | -688.01028899 |  |  |  | False | `chloroacetate_ion_optfreq\chloroacetate_ion_optfreq.out` |
| raw_75a2405272ee | fluoroacetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* CPCM(Water)` | -1,1 | True | True | True | True | 0 | -327.681827220317 | -327.63409847 | -327.66787851 |  |  |  | False | `fluoroacetate_ion_optfreq\fluoroacetate_ion_optfreq.out` |
| raw_993a600b1133 | chloroacetic_acid_optfreq | `! OPT FREQ B3LYP 6-31G* CPCM(Water)` | 0,1 | True | True | True | True | 0 | -688.491193897542 | -688.43171699 | -688.46763055 |  |  |  | False | `chloroacetic_acid_optfreq\chloroacetic_acid_optfreq.out` |
| raw_f23aeaa4e584 | fluoroacetic_acid_optfreq | `! OPT FREQ B3LYP 6-31G* CPCM(Water)` | 0,1 | True | True | True | True | 0 | -328.156202516430 | -328.09543279 | -328.12958016 |  |  |  | False | `fluoroacetic_acid_optfreq\fluoroacetic_acid_optfreq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
