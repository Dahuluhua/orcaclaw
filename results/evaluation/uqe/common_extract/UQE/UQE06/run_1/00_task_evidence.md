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
| raw_188b7cd576cc | dimethyl_ether_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -154.927203138784 | -154.84168992 | -154.87227693 |  |  |  | False | `dimethyl_ether_B3LYP_opt_freq\dimethyl_ether.out` |
| raw_1b2d9ae24b6f | tert-butyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 2 | -157.432508405080 | -157.30987087 | -157.34291308 |  |  |  | False | `tert-butyl_cation_B3LYP_opt_freq\tert-butyl_cation.out` |
| raw_2d677f48bab1 | methyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -39.450670955469 | -39.41528202 | -39.43648084 |  |  |  | False | `methyl_cation_B3LYP_opt_freq\methyl_cation.out` |
| raw_330180529b21 | propyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -118.122220989442 | -118.02771775 | -118.05969331 |  |  |  | False | `propyl_cation_B3LYP_opt_freq\propyl_cation_distorted.out` |
| raw_356a9cccc42a | ethyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 1 | -78.796061283858 | -78.73223986 | -78.75883679 |  |  |  | False | `ethyl_cation_B3LYP_opt_freq\ethyl_cation.out` |
| raw_3957042141cc | methane_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -40.481752626962 | -40.43275670 | -40.45389043 |  |  |  | False | `methane_B3LYP_opt_freq\methane.out` |
| raw_462bf35814e4 | propyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 1 | -118.122129325962 | -118.02851841 | -118.05922394 |  |  |  | False | `propyl_cation_B3LYP_opt_freq\propyl_cation.out` |
| raw_512b260945e7 | propane_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -119.047888704144 | -118.93838012 | -118.96949938 |  |  |  | False | `propane_B3LYP_opt_freq\propane.out` |
| raw_61c4808c3698 | 2-methylpropane_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -158.332617243372 | -158.19369035 | -158.22795526 |  |  |  | False | `2-methylpropane_B3LYP_opt_freq\2-methylpropane.out` |
| raw_63e9c93aca2e | methoxymethyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -154.021693980422 | -153.94752488 | -153.97757426 |  |  |  | False | `methoxymethyl_cation_B3LYP_opt_freq\methoxymethyl_cation.out` |
| raw_72f8f258e46f | ethane_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -79.763925070602 | -79.68432322 | -79.71016848 |  |  |  | False | `ethane_B3LYP_opt_freq\ethane.out` |
| raw_7e6a639d373b | propene_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 1 | -117.814618351549 | -117.73055274 | -117.75963494 |  |  |  | False | `propene_B3LYP_opt_freq\propene.out` |
| raw_857e6746aa00 | tert-butyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -157.434642348393 | -157.31022549 | -157.34647341 |  |  |  | False | `tert-butyl_cation_B3LYP_opt_freq\tert-butyl_cation_distorted_v006.out` |
| raw_8c9390f8d85c | phenyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -231.110906204803 | -231.01997718 | -231.05345581 |  |  |  | False | `phenyl_cation_B3LYP_opt_freq\phenyl_cation.out` |
| raw_8f5a774f23df | allyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -116.889450931365 | -116.81602206 | -116.84538326 |  |  |  | False | `allyl_cation_B3LYP_opt_freq\allyl_cation.out` |
| raw_a83351a4f194 | benzene_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -232.089662016860 | -231.98363978 | -232.01409528 |  |  |  | False | `benzene_B3LYP_opt_freq\benzene.out` |
| raw_b6f063280249 | hydride_ion_B3LYP_sp_freq | `! B3LYP 6-31G* SP FREQ` | -1,1 | True | True | False | True | 0 | -0.455289236640 | -0.45292876 | -0.46528911 |  |  |  | False | `hydride_ion_B3LYP_sp_freq\hydride_ion.out` |
| raw_cde37d00e025 | propene_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -117.817921092571 | -117.73287474 | -117.76290986 |  |  |  | False | `propene_B3LYP_opt_freq\propene_distorted.out` |
| raw_dbfd3e2c5310 | toluene_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -271.377749069047 | -271.24235237 | -271.27951974 |  |  |  | False | `toluene_B3LYP_opt_freq\toluene.out` |
| raw_e4b116f82e61 | ethyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -78.800465391025 | -78.73532814 | -78.76201997 |  |  |  | False | `ethyl_cation_B3LYP_opt_freq\ethyl_cation_distorted.out` |
| raw_e9526a53bd71 | dimethylaminomethyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -173.502863038087 | -173.38535374 | -173.41888694 |  |  |  | False | `dimethylaminomethyl_cation_B3LYP_opt_freq\dimethylaminomethyl_cation.out` |
| raw_ed3deec4ffaf | benzyl_cation_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -270.480262168766 | -270.35612459 | -270.39118343 |  |  |  | False | `benzyl_cation_B3LYP_opt_freq\benzyl_cation.out` |
| raw_f05819fd39d6 | trimethylamine_B3LYP_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -174.347436904054 | -174.22001427 | -174.25367542 |  |  |  | False | `trimethylamine_B3LYP_opt_freq\trimethylamine.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `results\carbocation_formation_energies.txt:5`: | R-H Molecule | R+ Carbocation | ΔH (kcal/mol) | ΔG (kcal/mol) |
