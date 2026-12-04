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
| raw_022fc04d4edb | toulene_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -271.377751805739 | -271.24236234 | -271.27961758 |  |  |  | False | `toulene_OPT_FREQ\toulene.out` |
| raw_0a15e1e695de | benzene_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -232.089665561519 | -231.98364622 | -232.01579401 |  |  |  | False | `benzene_OPT_FREQ\benzene.out` |
| raw_1266aac9d3fc | C3H7+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 1 | -118.122129623408 | -118.02851945 | -118.05922211 |  |  |  | False | `C3H7+_OPT_FREQ\C3H7+.out` |
| raw_153e0d73748a | hydride_SP | `! SP FREQ B3LYP 6-31G*` | -1,1 | True | True | False | True | 0 | -0.455289237974 | -0.45292876 | -0.46528911 |  |  |  | False | `hydride_SP\hydride.out` |
| raw_35ea5aa61d5a | propene_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -117.817921323284 | -117.73287560 | -117.76291320 |  |  |  | False | `propene_OPT_FREQ\propene.out` |
| raw_37f2d612d061 | et3n+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -173.502865095418 | -173.38535963 | -173.41889876 |  |  |  | False | `et3n+_OPT_FREQ\et3n+.out` |
| raw_3afd3a2576de | ch4_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -40.481752883811 | -40.43275775 | -40.45389147 |  |  |  | False | `ch4_OPT_FREQ\ch4.out` |
| raw_3b27e343121d | C2H5+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -78.800463855144 | -78.73532661 | -78.76201827 |  |  |  | False | `C2H5+_OPT_FREQ\C2H5+.out` |
| raw_3dd71813303a | 2-methylpropyl+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 2 | -157.434638000342 | -157.31210650 | -157.34479437 |  |  |  | False | `2-methylpropyl+_OPT_FREQ\2-methylpropyl+.out` |
| raw_4e9b06c76eea | propene+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -116.889452106747 | -116.81601903 | -116.84537791 |  |  |  | False | `propene+_OPT_FREQ\propene+.out` |
| raw_5b5338c51058 | C3H7+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -118.122217808503 | -118.02771686 | -118.05958214 |  |  |  | False | `C3H7+_OPT_FREQ\C3H7+_round2.out` |
| raw_5d7c05614e15 | 2-methylpropyl+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -157.434625436543 | -157.31020841 | -157.34624410 |  |  |  | False | `2-methylpropyl+_OPT_FREQ\2-methylpropyl+_round2.out` |
| raw_6327fa6f326f | 2-methylpropane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -158.332606869439 | -158.19367576 | -158.22794133 |  |  |  | False | `2-methylpropane_OPT_FREQ\2-methylpropane.out` |
| raw_7e49d561a60e | et2o+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -154.021694986250 | -153.94752964 | -153.97757555 |  |  |  | False | `et2o+_OPT_FREQ\et2o+.out` |
| raw_7e91973ce9e6 | toulene+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -270.480260089229 | -270.35612345 | -270.39184302 |  |  |  | False | `toulene+_OPT_FREQ\toulene+.out` |
| raw_a97ebdb372bf | ch3+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -39.450671615071 | -39.41528164 | -39.43648044 |  |  |  | False | `ch3+_OPT_FREQ\ch3+.out` |
| raw_b0222c0c34cb | benzene+_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -231.110915353409 | -231.01998773 | -231.05346618 |  |  |  | False | `benzene+_OPT_FREQ\benzene+.out` |
| raw_b58ea837f124 | et3n_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -174.347436582845 | -174.22001464 | -174.25367488 |  |  |  | False | `et3n_OPT_FREQ\et3n.out` |
| raw_c052558f701a | et2o_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -154.927201821629 | -154.84168548 | -154.87227303 |  |  |  | False | `et2o_OPT_FREQ\et2o.out` |
| raw_de433641a998 | C2H6_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -79.763925589424 | -79.68432338 | -79.71016878 |  |  |  | False | `C2H6_OPT_FREQ\C2H6.out` |
| raw_deef139afef5 | C3H8_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -119.047892056649 | -118.93838263 | -118.96949809 |  |  |  | False | `C3H8_OPT_FREQ\C3H8.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

[no matching report/workflow evidence]
