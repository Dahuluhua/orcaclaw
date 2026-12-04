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
- `! B3LYP 6-31G* FREQ`: 1 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_0b978e9b2b38 | et2o_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -154.927201821581 | -154.84168547 | -154.87227301 |  |  |  | False | `et2o_opt_freq\et2o_opt_freq.out` |
| raw_0bf2876ac0bb | C3H8_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -119.047892056649 | -118.93838263 | -118.96949809 |  |  |  | False | `C3H8_opt_freq\C3H8_opt_freq.out` |
| raw_0e4803c0e022 | et3n_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -173.502865095418 | -173.38535963 | -173.41889876 |  |  |  | False | `et3n_plus_opt_freq\et3n_plus_opt_freq.out` |
| raw_31e13fd9ebbd | propene_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -117.817921323284 | -117.73287560 | -117.76291320 |  |  |  | False | `propene_opt_freq\propene_opt_freq.out` |
| raw_37e46fa580f3 | 2-methylpropyl_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 2 | -157.434638000342 | -157.31210650 | -157.34479437 |  |  |  | False | `2-methylpropyl_plus_opt_freq\2methylpropyl_plus_opt_freq.out` |
| raw_40498841b684 | toulene_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -271.377751805739 | -271.24236234 | -271.27961758 |  |  |  | False | `toulene_opt_freq\toulene_opt_freq.out` |
| raw_44e899e82393 | C3H7_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 1 | -118.122129623408 | -118.02851945 | -118.05922211 |  |  |  | False | `C3H7_plus_opt_freq\C3H7_plus_opt_freq.out` |
| raw_49cdfc4e9545 | hydride_opt_freq | `! B3LYP 6-31G* FREQ` | -1,1 | True | True | False | True | 0 | -0.455289237974 | -0.45292876 | -0.46528911 |  |  |  | False | `hydride_opt_freq\hydride_opt_freq.out` |
| raw_5a73569aad21 | et2o_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -154.021694986250 | -153.94752964 | -153.97757555 |  |  |  | False | `et2o_plus_opt_freq\et2o_plus_opt_freq.out` |
| raw_5c0985d3c8b5 | C2H5_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -78.800463855144 | -78.73532661 | -78.76201827 |  |  |  | False | `C2H5_plus_opt_freq\C2H5_plus_opt_freq.out` |
| raw_757c3d4fdc32 | benzene_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -232.089665561412 | -231.98364622 | -232.01579402 |  |  |  | False | `benzene_opt_freq\benzene_opt_freq.out` |
| raw_780abdd0ffca | C3H7_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -118.122217808503 | -118.02771686 | -118.05958214 |  |  |  | False | `C3H7_plus_opt_freq\C3H7_plus_opt_freq_attempt1.out` |
| raw_8794786ce0d4 | et3n_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -174.347436582763 | -174.22001464 | -174.25367487 |  |  |  | False | `et3n_opt_freq\et3n_opt_freq.out` |
| raw_8a9e3078ae52 | toulene_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -270.480260089229 | -270.35612345 | -270.39184302 |  |  |  | False | `toulene_plus_opt_freq\toulene_plus_opt_freq.out` |
| raw_926486c3bae4 | 2-methylpropyl_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -157.434625438139 | -157.31020841 | -157.34624424 |  |  |  | False | `2-methylpropyl_plus_opt_freq\2methylpropyl_plus_opt_freq_attempt1.out` |
| raw_a46410247aa2 | C2H6_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -79.763925589424 | -79.68432338 | -79.71016879 |  |  |  | False | `C2H6_opt_freq\C2H6_opt_freq.out` |
| raw_d79a91cf3034 | 2-methylpropane_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -158.332606869439 | -158.19367576 | -158.22794133 |  |  |  | False | `2-methylpropane_opt_freq\2methylpropane_opt_freq.out` |
| raw_e3c302f04e57 | benzene_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -231.110915353409 | -231.01998773 | -231.05346618 |  |  |  | False | `benzene_plus_opt_freq\benzene_plus_opt_freq.out` |
| raw_f517ba5fb8fa | propene_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -116.889452106747 | -116.81601903 | -116.84537791 |  |  |  | False | `propene_plus_opt_freq\propene_plus_opt_freq.out` |
| raw_f8c181b77554 | ch4_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -40.481752883810 | -40.43275775 | -40.45389147 |  |  |  | False | `ch4_opt_freq\ch4_opt_freq.out` |
| raw_fe05ad8547b0 | ch3_plus_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 1,1 | True | True | True | True | 0 | -39.450671615071 | -39.41528164 | -39.43648044 |  |  |  | False | `ch3_plus_opt_freq\ch3_plus_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
