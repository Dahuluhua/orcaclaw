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

- `! B3LYP 6-31G* OPT FREQ`: 22 unique records
- `! B3LYP 6-31G* SP FREQ`: 1 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_07dae3023bfe | dimethylether_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -154.927203138766 | -154.84168991 | -154.87227692 |  |  |  | False | `calculations\dimethylether_opt_freq\dimethylether.out` |
| raw_1b185bfa9df7 | propane_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -118.122217962460 | -118.02771910 | -118.05959600 |  |  |  | False | `calculations\propane_cation_opt_freq\propane_cation_distorted.out` |
| raw_34e10636c74f | hydride_anion_opt_freq | `! B3LYP 6-31G* SP FREQ` | -1,1 | True | True | False | True | 0 | -0.455289236640 | -0.45292876 | -0.46528911 |  |  |  | False | `calculations\hydride_anion_opt_freq\hydride_anion.out` |
| raw_3f5efb7619bd | methane_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -39.450670955469 | -39.41528202 | -39.43648084 |  |  |  | False | `calculations\methane_cation_opt_freq\methane_cation.out` |
| raw_558223895244 | propene_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 1 | -117.814618351549 | -117.73055274 | -117.75963494 |  |  |  | False | `calculations\propene_opt_freq\propene.out` |
| raw_580cef810544 | trimethylamine_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -173.502863038396 | -173.38535373 | -173.41888688 |  |  |  | False | `calculations\trimethylamine_cation_opt_freq\trimethylamine_cation.out` |
| raw_582f3c01c6ac | propene_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -116.889450812630 | -116.81602096 | -116.84472777 |  |  |  | False | `calculations\propene_cation_opt_freq\propene_cation.out` |
| raw_58ad1a782591 | ethane_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -78.800465337820 | -78.73532667 | -78.76201800 |  |  |  | False | `calculations\ethane_cation_opt_freq\ethane_cation_distorted.out` |
| raw_7515a4cdd834 | dimethylether_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -154.021693980422 | -153.94752488 | -153.97757426 |  |  |  | False | `calculations\dimethylether_cation_opt_freq\dimethylether_cation.out` |
| raw_83d7cad52845 | benzene_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -232.089662013691 | -231.98363977 | -232.01409528 |  |  |  | False | `calculations\benzene_opt_freq\benzene.out` |
| raw_8702ffa00f65 | trimethylamine_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -174.347436903213 | -174.22001427 | -174.25367543 |  |  |  | False | `calculations\trimethylamine_opt_freq\trimethylamine.out` |
| raw_8866074c461f | methane_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -40.481752626962 | -40.43275670 | -40.45389043 |  |  |  | False | `calculations\methane_opt_freq\methane.out` |
| raw_88d9038b4601 | methylpropane_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 2 | -157.432508405123 | -157.30987086 | -157.34291308 |  |  |  | False | `calculations\methylpropane_cation_opt_freq\methylpropane_cation.out` |
| raw_899c0b502ffd | propane_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -119.047888704067 | -118.93838012 | -118.96949938 |  |  |  | False | `calculations\propane_opt_freq\propane.out` |
| raw_8eef4b314dd9 | methylpropane_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -158.332617241650 | -158.19369035 | -158.22795526 |  |  |  | False | `calculations\methylpropane_opt_freq\methylpropane.out` |
| raw_9365f8700204 | ethane_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -79.763925070470 | -79.68432322 | -79.71016848 |  |  |  | False | `calculations\ethane_opt_freq\ethane.out` |
| raw_9a1b2525f549 | propane_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 1 | -118.122118739034 | -118.02850965 | -118.05921174 |  |  |  | False | `calculations\propane_cation_opt_freq\propane_cation.out` |
| raw_ab3dd2884eb5 | toluene_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -270.480260596082 | -270.35612163 | -270.39183523 |  |  |  | False | `calculations\toluene_cation_opt_freq\toluene_cation.out` |
| raw_c26fd1cdde8f | propene_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -117.817921092571 | -117.73287474 | -117.76290986 |  |  |  | False | `calculations\propene_opt_freq\propene_distorted.out` |
| raw_ca546eaac887 | toluene_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -271.377749068603 | -271.24235236 | -271.27951977 |  |  |  | False | `calculations\toluene_opt_freq\toluene.out` |
| raw_e7832043d6dd | ethane_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 1 | -78.796061283858 | -78.73223986 | -78.75883679 |  |  |  | False | `calculations\ethane_cation_opt_freq\ethane_cation.out` |
| raw_e7b801373214 | methylpropane_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -157.434642348918 | -157.31022549 | -157.34647366 |  |  |  | False | `calculations\methylpropane_cation_opt_freq\methylpropane_cation_distorted.out` |
| raw_fc59578f87c9 | benzene_cation_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -231.110904590501 | -231.01997961 | -231.05345909 |  |  |  | False | `calculations\benzene_cation_opt_freq\benzene_cation.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `results\carbocation_formation_analysis.txt:3`: The formation of a carbocation from a neutral molecule (R-H -> R+ + H-) requires energy. The calculated enthalpies (ΔH) and Gibbs free energies (ΔG) in kcal/mol provide insight into the relative stability of different carbocations:
- `results\carbocation_formation_analysis.txt:5`: 1. **Stability Trend**: The enthalpy values decrease in the following order:
- `results\carbocation_formation_energies.md:3`: | Neutral Molecule | Neutral SMILES | Carbocation | Carbocation SMILES | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `results\carbocation_formation_energies.txt:5`: | Neutral Molecule   | Neutral SMILES | Carbocation                 | Carbocation SMILES | ΔH (kcal/mol) | ΔG (kcal/mol) |
