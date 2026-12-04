# Deterministic artifact evidence: UQE06

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 23. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 23/23 |
| SCF convergence marker | 23/23 |
| geometry optimization convergence | 22/23 |
| frequency block | 23/23 |
| final energy | 23/23 |
| enthalpy | 23/23 |
| Gibbs free energy | 23/23 |
| MO table | 23/23 |
| Mulliken charges | 23/23 |
| Loewdin charges | 23/23 |
| Hirshfeld charges | 23/23 |
| TDDFT excited states | 0/23 |
| fosc(P2) table | 0/23 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G*`: 22 unique records
- `! SP FREQ B3LYP 6-31G*`: 1 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_04f2a597e6b9 | toluene_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -271.377749068801 | -271.24235237 | -271.27951971 |  |  |  | False | `toluene_neutral_optfreq_b3lyp\toluene_neutral_optfreq.out` |
| raw_0e27362b2df5 | methyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -39.450670955671 | -39.41528213 | -39.43648095 |  |  |  | False | `methyl_cation_optfreq_b3lyp\methyl_cation_optfreq.out` |
| raw_2787d9bac6da | hydride_anion_optfreq_b3lyp | `! SP FREQ B3LYP 6-31G*` | -1,1 | True | True | False | True | 0 | -0.455289236640 | -0.45292876 | -0.46528911 |  |  |  | False | `hydride_anion_optfreq_b3lyp\hydride_anion_optfreq.out` |
| raw_3a485f28de9f | tertbutyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -157.434632576386 | -157.31021742 | -157.34616139 |  |  |  | False | `tertbutyl_cation_optfreq_b3lyp\tertbutyl_cation_optfreq_new.out` |
| raw_45bba64d3b1b | propyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -118.122216915387 | -118.02771972 | -118.05957891 |  |  |  | False | `propyl_cation_optfreq_b3lyp\propyl_cation_optfreq_new.out` |
| raw_4782afbfbb91 | ethane_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -79.763925070456 | -79.68432322 | -79.71016848 |  |  |  | False | `ethane_neutral_optfreq_b3lyp\ethane_neutral_optfreq.out` |
| raw_685a9f0170a9 | methylpropane_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -158.332617243195 | -158.19369035 | -158.22795526 |  |  |  | False | `methylpropane_neutral_optfreq_b3lyp\methylpropane_neutral_optfreq.out` |
| raw_70fa76fed0df | propene_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 1 | -117.814618351549 | -117.73055274 | -117.75963494 |  |  |  | False | `propene_neutral_optfreq_b3lyp\propene_neutral_optfreq.out` |
| raw_7cf7e0aaa3f0 | methoxymethyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -154.021691128920 | -153.94752303 | -153.97756605 |  |  |  | False | `methoxymethyl_cation_optfreq_b3lyp\methoxymethyl_cation_optfreq.out` |
| raw_7de0bc99782d | methane_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -40.481752626961 | -40.43275670 | -40.45389043 |  |  |  | False | `methane_neutral_optfreq_b3lyp\methane_neutral_optfreq.out` |
| raw_8613f2bcde5e | trimethylamine_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -174.347436903544 | -174.22001427 | -174.25367542 |  |  |  | False | `trimethylamine_neutral_optfreq_b3lyp\trimethylamine_neutral_optfreq.out` |
| raw_8837c34668a4 | benzene_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -232.089662016165 | -231.98363977 | -232.01409527 |  |  |  | False | `benzene_neutral_optfreq_b3lyp\benzene_neutral_optfreq.out` |
| raw_8bf032c4d99f | propane_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -119.047888704110 | -118.93838013 | -118.96949940 |  |  |  | False | `propane_neutral_optfreq_b3lyp\propane_neutral_optfreq.out` |
| raw_9dc45a42159c | propene_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -117.817921092571 | -117.73287474 | -117.76290986 |  |  |  | False | `propene_neutral_optfreq_b3lyp\propene_neutral_optfreq_new.out` |
| raw_a4c21ab62fbb | allyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -116.889450989772 | -116.81601770 | -116.84472327 |  |  |  | False | `allyl_cation_optfreq_b3lyp\allyl_cation_optfreq.out` |
| raw_a7c503f60b40 | tertbutyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 2 | -157.432509178694 | -157.30987636 | -157.34290729 |  |  |  | False | `tertbutyl_cation_optfreq_b3lyp\tertbutyl_cation_optfreq.out` |
| raw_aa1326e739bd | phenyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -231.110904504497 | -231.01997735 | -231.05345695 |  |  |  | False | `phenyl_cation_optfreq_b3lyp\phenyl_cation_optfreq.out` |
| raw_b22c74b89a75 | ethyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 1 | -78.796063638512 | -78.73224378 | -78.75884140 |  |  |  | False | `ethyl_cation_optfreq_b3lyp\ethyl_cation_optfreq.out` |
| raw_ba0b46abebb4 | propyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 1 | -118.122119057634 | -118.02850717 | -118.05920816 |  |  |  | False | `propyl_cation_optfreq_b3lyp\propyl_cation_optfreq.out` |
| raw_d86eb4348d92 | benzyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -270.480260205735 | -270.35611825 | -270.39183300 |  |  |  | False | `benzyl_cation_optfreq_b3lyp\benzyl_cation_optfreq.out` |
| raw_d9ba73d6e12e | ethyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -78.800465265630 | -78.73532994 | -78.76202208 |  |  |  | False | `ethyl_cation_optfreq_b3lyp\ethyl_cation_optfreq_new.out` |
| raw_ea00cb8f5b1f | dimethylaminomethyl_cation_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -173.502862254165 | -173.38535323 | -173.41888986 |  |  |  | False | `dimethylaminomethyl_cation_optfreq_b3lyp\dimethylaminomethyl_cation_optfreq.out` |
| raw_ea49291bddc8 | dimethylether_neutral_optfreq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -154.927203138756 | -154.84168991 | -154.87227692 |  |  |  | False | `dimethylether_neutral_optfreq_b3lyp\dimethylether_neutral_optfreq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
