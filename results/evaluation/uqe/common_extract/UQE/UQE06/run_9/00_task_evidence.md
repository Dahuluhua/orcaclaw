# Deterministic artifact evidence: UQE06

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 24. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 24/24 |
| SCF convergence marker | 24/24 |
| geometry optimization convergence | 23/24 |
| frequency block | 24/24 |
| final energy | 24/24 |
| enthalpy | 24/24 |
| Gibbs free energy | 24/24 |
| MO table | 24/24 |
| Mulliken charges | 24/24 |
| Loewdin charges | 24/24 |
| Hirshfeld charges | 24/24 |
| TDDFT excited states | 0/24 |
| fosc(P2) table | 0/24 |

## Input methods observed

- `! B3LYP 6-31G* OPT FREQ`: 23 unique records
- `! B3LYP 6-31G* SP FREQ`: 1 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_01e61b0f3ec7 | ethylcation_optfreq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 1 | -78.796061283858 | -78.73223986 | -78.75883679 |  |  |  | False | `calculations\ethylcation_optfreq\ethylcation.out` |
| raw_06d49b302d58 | ethylcation_optfreq_distorted | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -78.800465337820 | -78.73532667 | -78.76201800 |  |  |  | False | `calculations\ethylcation_optfreq_distorted\ethylcation_distorted.out` |
| raw_1dd5056049ee | propylcation_optfreq_distorted | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -118.122217962588 | -118.02771910 | -118.05959600 |  |  |  | False | `calculations\propylcation_optfreq_distorted\propylcation_distorted.out` |
| raw_29b907996912 | methoxymethylcation_optfreq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -154.021693980422 | -153.94752488 | -153.97757426 |  |  |  | False | `calculations\methoxymethylcation_optfreq\methoxymethylcation.out` |
| raw_31a9571476e5 | propene_optfreq_distorted | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -117.817921092571 | -117.73287474 | -117.76290986 |  |  |  | False | `calculations\propene_optfreq_distorted\propene_distorted.out` |
| raw_365b77752405 | 2methylpropane_optfreq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -158.332617241835 | -158.19369036 | -158.22795529 |  |  |  | False | `calculations\2methylpropane_optfreq\2methylpropane.out` |
| raw_432c1c4b308f | dimethylaminomethylcation_optfreq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -173.502863038037 | -173.38535373 | -173.41888693 |  |  |  | False | `calculations\dimethylaminomethylcation_optfreq\dimethylaminomethylcation.out` |
| raw_4fe75e0f5256 | methane_optfreq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -40.481752626962 | -40.43275670 | -40.45389043 |  |  |  | False | `calculations\methane_optfreq\methane.out` |
| raw_5e92abe04a76 | trimethylamine_optfreq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -174.347436903236 | -174.22001428 | -174.25367543 |  |  |  | False | `calculations\trimethylamine_optfreq\trimethylamine.out` |
| raw_60b19eef76ec | ethane_optfreq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -79.763925070596 | -79.68432322 | -79.71016848 |  |  |  | False | `calculations\ethane_optfreq\ethane.out` |
| raw_7741ff84ef17 | methylcation_optfreq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -39.450670955469 | -39.41528202 | -39.43648084 |  |  |  | False | `calculations\methylcation_optfreq\methylcation.out` |
| raw_83b292e24fcc | toluene_optfreq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -271.377749066980 | -271.24235237 | -271.27951971 |  |  |  | False | `calculations\toluene_optfreq\toluene.out` |
| raw_98cfd16078f1 | allylcation_optfreq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -116.889450812630 | -116.81602096 | -116.84472777 |  |  |  | False | `calculations\allylcation_optfreq\allylcation.out` |
| raw_9fc77fdd97d6 | benzene_optfreq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -232.089662014158 | -231.98363976 | -232.01409527 |  |  |  | False | `calculations\benzene_optfreq\benzene.out` |
| raw_a11bbd2ca5d0 | tertbutylcation_optfreq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 2 | -157.432508405160 | -157.30987086 | -157.34291307 |  |  |  | False | `calculations\tertbutylcation_optfreq\tertbutylcation.out` |
| raw_a18d8cc2e610 | benzylcation_optfreq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -270.480260596266 | -270.35612162 | -270.39183523 |  |  |  | False | `calculations\benzylcation_optfreq\benzylcation.out` |
| raw_b2352d35dc0b | propane_optfreq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -119.047888704144 | -118.93838012 | -118.96949938 |  |  |  | False | `calculations\propane_optfreq\propane.out` |
| raw_bb9bcaf06f8c | hydride_spfreq | `! B3LYP 6-31G* SP FREQ` | -1,1 | True | True | False | True | 0 | -0.455289237974 | -0.45292876 | -0.46528911 |  |  |  | False | `calculations\hydride_spfreq\hydride.out` |
| raw_be5b34fd58e9 | tertbutylcation_optfreq_distorted_mode7 | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -157.434634772676 | -157.31115745 | -157.34550329 |  |  |  | False | `calculations\tertbutylcation_optfreq_distorted_mode7\tertbutylcation_distorted_mode7.out` |
| raw_c4dd014ef1ca | dimethylether_optfreq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -154.927203138756 | -154.84168991 | -154.87227692 |  |  |  | False | `calculations\dimethylether_optfreq\dimethylether.out` |
| raw_d9f5841d142c | propene_optfreq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 1 | -117.814618351549 | -117.73055274 | -117.75963494 |  |  |  | False | `calculations\propene_optfreq\propene.out` |
| raw_e1ceffd004a7 | phenylcation_optfreq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -231.110904590502 | -231.01997961 | -231.05345909 |  |  |  | False | `calculations\phenylcation_optfreq\phenylcation.out` |
| raw_fa7a8d7e3d84 | tertbutylcation_optfreq_distorted_mode6 | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -157.434642348411 | -157.31022549 | -157.34647372 |  |  |  | False | `calculations\tertbutylcation_optfreq_distorted_mode6\tertbutylcation_distorted_mode6.out` |
| raw_faf2951ddd8b | propylcation_optfreq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 1 | -118.122118739045 | -118.02850965 | -118.05921174 |  |  |  | False | `calculations\propylcation_optfreq\propylcation.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
