# Deterministic artifact evidence: UQE05

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 21. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 21/21 |
| SCF convergence marker | 21/21 |
| geometry optimization convergence | 20/21 |
| frequency block | 21/21 |
| final energy | 21/21 |
| enthalpy | 21/21 |
| Gibbs free energy | 21/21 |
| MO table | 21/21 |
| Mulliken charges | 21/21 |
| Loewdin charges | 21/21 |
| Hirshfeld charges | 21/21 |
| TDDFT excited states | 0/21 |
| fosc(P2) table | 0/21 |

## Input methods observed

- `! B3LYP 6-31G* OPT FREQ`: 20 unique records
- `! B3LYP 6-31G* SP FREQ`: 1 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_0fda08b40a8b | trimethylamine_cation_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -173.502865095317 | -173.38535964 | -173.41889876 |  |  |  | False | `calculations\trimethylamine_cation_opt_freq_job\trimethylamine_cation_opt_freq.out` |
| raw_2e4952a953da | 2_methylpropyl_cation_distorted_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -157.434625439982 | -157.31020839 | -157.34624434 |  |  |  | False | `calculations\2_methylpropyl_cation_distorted_opt_freq_job\2_methylpropyl_cation_distorted_opt_freq.out` |
| raw_324ce5d8d4b4 | propene_cation_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -116.889452106708 | -116.81601903 | -116.84537791 |  |  |  | False | `calculations\propene_cation_opt_freq_job\propene_cation_opt_freq.out` |
| raw_3469cfef5cf4 | 2_methylpropyl_cation_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 2 | -157.434638003259 | -157.31210650 | -157.34479436 |  |  |  | False | `calculations\2_methylpropyl_cation_opt_freq_job\2_methylpropyl_cation_opt_freq.out` |
| raw_3a60ab7e5128 | toluene_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -271.377751805793 | -271.24236234 | -271.27961762 |  |  |  | False | `calculations\toluene_opt_freq_job\toluene_opt_freq.out` |
| raw_463b919e2dc1 | propyl_cation_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 1 | -118.122129623434 | -118.02851944 | -118.05922211 |  |  |  | False | `calculations\propyl_cation_opt_freq_job\propyl_cation_opt_freq.out` |
| raw_54be6aa94574 | 2_methylpropane_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -158.332606868863 | -158.19367578 | -158.22794138 |  |  |  | False | `calculations\2_methylpropane_opt_freq_job\2_methylpropane_opt_freq.out` |
| raw_5b7dab7c5274 | methane_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -40.481752883810 | -40.43275775 | -40.45389147 |  |  |  | False | `calculations\methane_opt_freq_job\methane_opt_freq.out` |
| raw_5eafb54a28a7 | propyl_cation_distorted_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -118.122217805772 | -118.02771687 | -118.05958217 |  |  |  | False | `calculations\propyl_cation_distorted_opt_freq_job\propyl_cation_distorted_opt_freq.out` |
| raw_5feb8ec768a0 | propene_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -117.817921323207 | -117.73287560 | -117.76291319 |  |  |  | False | `calculations\propene_opt_freq_job\propene_opt_freq.out` |
| raw_649a9cdb16ab | propane_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -119.047892056680 | -118.93838263 | -118.96949808 |  |  |  | False | `calculations\propane_opt_freq_job\propane_opt_freq.out` |
| raw_7ff5e2250692 | dimethyl_ether_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -154.927201821551 | -154.84168547 | -154.87227300 |  |  |  | False | `calculations\dimethyl_ether_opt_freq_job\dimethyl_ether_opt_freq.out` |
| raw_861d571c4885 | benzene_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -232.089665561493 | -231.98364621 | -232.01579401 |  |  |  | False | `calculations\benzene_opt_freq_job\benzene_opt_freq.out` |
| raw_8a332f326b03 | benzene_cation_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -231.110915353011 | -231.01998773 | -231.05346617 |  |  |  | False | `calculations\benzene_cation_opt_freq_job\benzene_cation_opt_freq.out` |
| raw_8d883f93761b | toluene_cation_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -270.480260088524 | -270.35612346 | -270.39184302 |  |  |  | False | `calculations\toluene_cation_opt_freq_job\toluene_cation_opt_freq.out` |
| raw_b90638acf3d1 | ethane_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -79.763925589424 | -79.68432338 | -79.71016878 |  |  |  | False | `calculations\ethane_opt_freq_job\ethane_opt_freq.out` |
| raw_cb5b18eb3eee | hydride_freq_job | `! B3LYP 6-31G* SP FREQ` | -1,1 | True | True | False | True | 0 | -0.455289236640 | -0.45292876 | -0.46528911 |  |  |  | False | `calculations\hydride_freq_job\h_freq.out` |
| raw_ec70a4eff878 | trimethylamine_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -174.347436582846 | -174.22001464 | -174.25367487 |  |  |  | False | `calculations\trimethylamine_opt_freq_job\trimethylamine_opt_freq.out` |
| raw_ecc780d81b61 | methyl_cation_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -39.450671615063 | -39.41528164 | -39.43648044 |  |  |  | False | `calculations\methyl_cation_opt_freq_job\methyl_cation_opt_freq.out` |
| raw_f8e5ec9361a5 | dimethyl_ether_cation_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -154.021694986142 | -153.94752966 | -153.97757555 |  |  |  | False | `calculations\dimethyl_ether_cation_opt_freq_job\dimethyl_ether_cation_opt_freq.out` |
| raw_fdf081d0eda5 | ethyl_cation_opt_freq_job | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -78.800463855182 | -78.73532660 | -78.76201826 |  |  |  | False | `calculations\ethyl_cation_opt_freq_job\ethyl_cation_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
