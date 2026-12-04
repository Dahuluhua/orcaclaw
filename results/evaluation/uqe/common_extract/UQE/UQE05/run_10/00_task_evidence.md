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

- `! OPT FREQ B3LYP 6-31G*`: 20 unique records
- `! SP FREQ B3LYP 6-31G*`: 1 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_0a64d9241055 | et3nplus_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -173.502865095418 | -173.38535963 | -173.41889876 |  |  |  | False | `calculations\et3nplus_opt_freq_job\et3nplus_opt_freq.out` |
| raw_19806d01048a | C2H6_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -79.763925589424 | -79.68432338 | -79.71016879 |  |  |  | False | `calculations\C2H6_opt_freq_job\C2H6_opt_freq.out` |
| raw_24722d8b1999 | toulene_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -271.377751805739 | -271.24236234 | -271.27961758 |  |  |  | False | `calculations\toulene_opt_freq_job\toulene_opt_freq.out` |
| raw_4cd4607301f5 | C3H7plus_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 1 | -118.122129623408 | -118.02851945 | -118.05922211 |  |  |  | False | `calculations\C3H7plus_opt_freq_job\C3H7plus_opt_freq.out` |
| raw_6a2e62a28c1f | C3H8_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -119.047892056649 | -118.93838263 | -118.96949809 |  |  |  | False | `calculations\C3H8_opt_freq_job\C3H8_opt_freq.out` |
| raw_6c0b827d417d | touleneplus_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -270.480260089229 | -270.35612345 | -270.39184302 |  |  |  | False | `calculations\touleneplus_opt_freq_job\touleneplus_opt_freq.out` |
| raw_7b15f19537cf | propene_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -117.817921323284 | -117.73287560 | -117.76291320 |  |  |  | False | `calculations\propene_opt_freq_job\propene_opt_freq.out` |
| raw_8245ace52378 | ch4_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -40.481752883811 | -40.43275775 | -40.45389147 |  |  |  | False | `calculations\ch4_opt_freq_job\ch4_opt_freq.out` |
| raw_82fe21c4e734 | ch3plus_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -39.450671615071 | -39.41528164 | -39.43648044 |  |  |  | False | `calculations\ch3plus_opt_freq_job\ch3plus_opt_freq.out` |
| raw_84ef6a9416f6 | et3n_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -174.347436582827 | -174.22001464 | -174.25367488 |  |  |  | False | `calculations\et3n_opt_freq_job\et3n_opt_freq.out` |
| raw_93fd1b1b7cf9 | et2oplus_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -154.021694986250 | -153.94752964 | -153.97757555 |  |  |  | False | `calculations\et2oplus_opt_freq_job\et2oplus_opt_freq.out` |
| raw_a87b77ff1c8e | 2-methylpropane_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -158.332606869439 | -158.19367576 | -158.22794133 |  |  |  | False | `calculations\2-methylpropane_opt_freq_job\2-methylpropane_opt_freq.out` |
| raw_a9f222dc2d94 | 2-methylpropylplus_distorted_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -157.434625438139 | -157.31020841 | -157.34624424 |  |  |  | False | `calculations\2-methylpropylplus_distorted_opt_freq_job\2-methylpropylplus_distorted_opt_freq.out` |
| raw_b7fceafb54e6 | C3H7plus_distorted_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -118.122217808503 | -118.02771686 | -118.05958214 |  |  |  | False | `calculations\C3H7plus_distorted_opt_freq_job\C3H7plus_distorted_opt_freq.out` |
| raw_cf12bf95e2ac | C2H5plus_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -78.800463855144 | -78.73532661 | -78.76201827 |  |  |  | False | `calculations\C2H5plus_opt_freq_job\C2H5plus_opt_freq.out` |
| raw_cf917206b4bb | propeneplus_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -116.889452106747 | -116.81601903 | -116.84537791 |  |  |  | False | `calculations\propeneplus_opt_freq_job\propeneplus_opt_freq.out` |
| raw_d55a675945d3 | hydride_sp_freq_job | `! SP FREQ B3LYP 6-31G*` | -1,1 | True | True | False | True | 0 | -0.455289236640 | -0.45292876 | -0.46528911 |  |  |  | False | `calculations\hydride_sp_freq_job\hydride_sp_freq.out` |
| raw_e77e0309c92b | 2-methylpropylplus_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 2 | -157.434638000342 | -157.31210650 | -157.34479437 |  |  |  | False | `calculations\2-methylpropylplus_opt_freq_job\2-methylpropylplus_opt_freq.out` |
| raw_ea7a8148a392 | benzene_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -232.089665561530 | -231.98364622 | -232.01579401 |  |  |  | False | `calculations\benzene_opt_freq_job\benzene_opt_freq.out` |
| raw_ee33d3600c7d | benzeneplus_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -231.110915353409 | -231.01998773 | -231.05346618 |  |  |  | False | `calculations\benzeneplus_opt_freq_job\benzeneplus_opt_freq.out` |
| raw_fb903824c96d | et2o_opt_freq_job | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -154.927201821560 | -154.84168548 | -154.87227303 |  |  |  | False | `calculations\et2o_opt_freq_job\et2o_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
