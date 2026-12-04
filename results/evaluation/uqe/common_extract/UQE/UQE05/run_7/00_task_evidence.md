# Deterministic artifact evidence: UQE05

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 24. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 22/24 |
| SCF convergence marker | 24/24 |
| geometry optimization convergence | 21/24 |
| frequency block | 22/24 |
| final energy | 22/24 |
| enthalpy | 22/24 |
| Gibbs free energy | 22/24 |
| MO table | 22/24 |
| Mulliken charges | 22/24 |
| Loewdin charges | 22/24 |
| Hirshfeld charges | 22/24 |
| TDDFT excited states | 0/24 |
| fosc(P2) table | 0/24 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G*`: 23 unique records
- `! SP FREQ B3LYP 6-31G*`: 1 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_0ab7e246dfb8 | propyl_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -118.122217808503 | -118.02771686 | -118.05958214 |  |  |  | False | `calculations\propyl_cation_opt_freq\propyl_distorted.out` |
| raw_2b192961cbfc | trimethylamine_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -173.502865095338 | -173.38535963 | -173.41889876 |  |  |  | False | `calculations\trimethylamine_cation_opt_freq\trimethylamine_cation_opt.out` |
| raw_2cc8fea7ae8f | hydride_anion_opt_freq | `! SP FREQ B3LYP 6-31G*` | -1,1 | True | True | False | True | 0 | -0.455289236640 | -0.45292876 | -0.46528911 |  |  |  | False | `calculations\hydride_anion_opt_freq\hydride_freq.out` |
| raw_359f931383fb | propene_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -117.817921323248 | -117.73287560 | -117.76291319 |  |  |  | False | `calculations\propene_opt_freq\propene_opt.out` |
| raw_463525b7e2d5 | toluene_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -270.480260089229 | -270.35612345 | -270.39184302 |  |  |  | False | `calculations\toluene_cation_opt_freq\toluene_cation_opt.out` |
| raw_47c3841e04b6 | ethyl_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -78.800463855144 | -78.73532661 | -78.76201827 |  |  |  | False | `calculations\ethyl_cation_opt_freq\ethyl_cation_opt.out` |
| raw_48284f813b1f | benzene_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -231.110915352994 | -231.01998773 | -231.05346618 |  |  |  | False | `calculations\benzene_cation_opt_freq\benzene_cation_opt.out` |
| raw_4fecbf920c86 | dimethyl_ether_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -154.021694986097 | -153.94752965 | -153.97757554 |  |  |  | False | `calculations\dimethyl_ether_cation_opt_freq\dimethyl_ether_cation_opt.out` |
| raw_548c64fb31b8 | methane_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -40.481752883858 | -40.43275775 | -40.45389147 |  |  |  | False | `calculations\methane_opt_freq\methane_opt.out` |
| raw_650fa79dcc9a | methylpropyl_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -157.434625438139 | -157.31020841 | -157.34624424 |  |  |  | False | `calculations\methylpropyl_cation_opt_freq\methylpropyl_distorted.out` |
| raw_749dcf42f778 | dimethyl_ether_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -154.927201821669 | -154.84168547 | -154.87227301 |  |  |  | False | `calculations\dimethyl_ether_opt_freq\dimethyl_ether_opt.out` |
| raw_8846986c48c8 | propyl_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `calculations\propyl_cation_opt_freq\propyl_cation_distorted_new.out` |
| raw_96e9982ddbca | benzene_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -232.089665561526 | -231.98364622 | -232.01579401 |  |  |  | False | `calculations\benzene_opt_freq\benzene_opt.out` |
| raw_a7f43015d3a3 | propyl_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 1 | -118.122129623408 | -118.02851945 | -118.05922211 |  |  |  | False | `calculations\propyl_cation_opt_freq\propyl_cation_opt.out` |
| raw_aeb8716e585a | propyl_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `calculations\propyl_cation_opt_freq\propyl_cation_distorted_opt.out` |
| raw_b2bab31b9f9b | methyl_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -39.450671615071 | -39.41528164 | -39.43648044 |  |  |  | False | `calculations\methyl_cation_opt_freq\methyl_cation_opt.out` |
| raw_baac232de688 | propene_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -116.889452106739 | -116.81601903 | -116.84537791 |  |  |  | False | `calculations\propene_cation_opt_freq\propene_cation_opt.out` |
| raw_c043be970765 | 2methylpropane_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -158.332606869439 | -158.19367576 | -158.22794133 |  |  |  | False | `calculations\2methylpropane_opt_freq\2methylpropane_opt.out` |
| raw_c818d321546b | toluene_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -271.377751805140 | -271.24236235 | -271.27961764 |  |  |  | False | `calculations\toluene_opt_freq\toluene_opt.out` |
| raw_d5b02c3b11a1 | methylpropyl_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -157.434636249039 | -157.31022141 | -157.34699911 |  |  |  | False | `calculations\methylpropyl_cation_opt_freq\methylpropyl_distorted_mode7.out` |
| raw_f2335811693e | trimethylamine_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -174.347436582835 | -174.22001464 | -174.25367489 |  |  |  | False | `calculations\trimethylamine_opt_freq\trimethylamine_opt.out` |
| raw_f5a30d3c8acc | ethane_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -79.763925589434 | -79.68432338 | -79.71016878 |  |  |  | False | `calculations\ethane_opt_freq\ethane_opt.out` |
| raw_f9167ad85b92 | methylpropyl_cation_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 2 | -157.434638000342 | -157.31210650 | -157.34479437 |  |  |  | False | `calculations\methylpropyl_cation_opt_freq\methylpropyl_cation_opt.out` |
| raw_f974c89db1c2 | propane_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -119.047892056649 | -118.93838263 | -118.96949809 |  |  |  | False | `calculations\propane_opt_freq\propane_opt.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `results\carbocation_formation_energies.txt:3`: | Molecule | Formation Enthalpy (ΔH) | Formation Gibbs Free Energy (ΔG) |
- `results\carbocation_formation_energies_report.md:5`: This report presents the calculated carbocation formation enthalpies and Gibbs free energies using DFT with B3LYP/6-31G*.
- `results\carbocation_formation_energies_report.md:9`: | Molecule | Formation Enthalpy (ΔH) (kcal/mol) | Formation Gibbs Free Energy (ΔG) (kcal/mol) |
- `results\carbocation_formation_energies_report.md:23`: - The most stable carbocation (lowest formation energy) is from trimethylamine with ΔH = 239.54 kcal/mol.
- `results\carbocation_formation_energies_report.md:24`: - The least stable carbocation (highest formation energy) is from methane with ΔH = 354.26 kcal/mol.
- `results\carbocation_formation_energies_report.md:25`: - The Gibbs free energies follow a similar trend as the enthalpies but are generally lower in value.
