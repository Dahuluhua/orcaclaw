# Deterministic artifact evidence: UQE06

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 25. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 25/25 |
| SCF convergence marker | 25/25 |
| geometry optimization convergence | 24/25 |
| frequency block | 25/25 |
| final energy | 25/25 |
| enthalpy | 25/25 |
| Gibbs free energy | 25/25 |
| MO table | 25/25 |
| Mulliken charges | 25/25 |
| Loewdin charges | 25/25 |
| Hirshfeld charges | 25/25 |
| TDDFT excited states | 0/25 |
| fosc(P2) table | 0/25 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G*`: 24 unique records
- `! SP FREQ B3LYP 6-31G*`: 1 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_01e3b2e0397c | ethyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -78.800462119443 | -78.73532166 | -78.76201270 |  |  |  | False | `ethyl_cation_optfreq\ethyl_cation_distorted.out` |
| raw_054c0af7bc04 | methoxymethyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -154.021691128910 | -153.94752304 | -153.97756605 |  |  |  | False | `methoxymethyl_cation_optfreq\methoxymethyl_cation.out` |
| raw_13d718bd6772 | benzyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -270.480260205587 | -270.35611825 | -270.39183299 |  |  |  | False | `benzyl_cation_optfreq\benzyl_cation.out` |
| raw_1792b297345a | phenyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -231.110904504497 | -231.01997735 | -231.05345695 |  |  |  | False | `phenyl_cation_optfreq\phenyl_cation.out` |
| raw_2e2efb20faed | propyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -118.122216915308 | -118.02771972 | -118.05957891 |  |  |  | False | `propyl_cation_optfreq\propyl_cation_distorted.out` |
| raw_322ed4f02041 | allyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -116.889450989772 | -116.81601770 | -116.84472327 |  |  |  | False | `allyl_cation_optfreq\allyl_cation.out` |
| raw_463f3e90d7e3 | methane_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -40.481752626962 | -40.43275670 | -40.45389043 |  |  |  | False | `methane_optfreq\methane.out` |
| raw_465991b9570a | toluene_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -271.377749068929 | -271.24235237 | -271.27951976 |  |  |  | False | `toluene_optfreq\toluene.out` |
| raw_4be66d2fd45c | tert-butyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 2 | -157.432509178635 | -157.30987636 | -157.34290729 |  |  |  | False | `tert-butyl_cation_optfreq\tert-butyl_cation.out` |
| raw_4ed487297665 | hydride_spfreq | `! SP FREQ B3LYP 6-31G*` | -1,1 | True | True | False | True | 0 | -0.455289236640 | -0.45292876 | -0.46528911 |  |  |  | False | `hydride_spfreq\hydride.out` |
| raw_4f98235eb9fe | tert-butyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -157.434632577044 | -157.31021742 | -157.34616120 |  |  |  | False | `tert-butyl_cation_optfreq\tert-butyl_cation_distorted.out` |
| raw_5abf23edb1bb | propane_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -119.047888704122 | -118.93838014 | -118.96949940 |  |  |  | False | `propane_optfreq\propane.out` |
| raw_5ec4c078952f | 2-methylpropane_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -158.332617241480 | -158.19369034 | -158.22795525 |  |  |  | False | `2-methylpropane_optfreq\2-methylpropane.out` |
| raw_6b076ec22cb4 | tert-butyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 1 | -157.434637071930 | -157.31116231 | -157.34594117 |  |  |  | False | `tert-butyl_cation_optfreq\tert-butyl_cation_distorted2.out` |
| raw_7e887d64e987 | ethane_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -79.763925070463 | -79.68432323 | -79.71016849 |  |  |  | False | `ethane_optfreq\ethane.out` |
| raw_8cceb0e7d5b7 | trimethylamine_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -174.347436904086 | -174.22001427 | -174.25367543 |  |  |  | False | `trimethylamine_optfreq\trimethylamine.out` |
| raw_baa8d917c07e | trimethylaminomethyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -173.502862254216 | -173.38535323 | -173.41888985 |  |  |  | False | `trimethylaminomethyl_cation_optfreq\trimethylaminomethyl_cation.out` |
| raw_bcd48f6fffe2 | dimethylether_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -154.927203138778 | -154.84168991 | -154.87227693 |  |  |  | False | `dimethylether_optfreq\dimethylether.out` |
| raw_c02c58754f44 | propene_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -117.817921092571 | -117.73287474 | -117.76290986 |  |  |  | False | `propene_optfreq\propene_distorted.out` |
| raw_c6cc83972b88 | methyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 0 | -39.450670955671 | -39.41528213 | -39.43648095 |  |  |  | False | `methyl_cation_optfreq\methyl_cation.out` |
| raw_d77e3de72d23 | tert-butyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 1 | -157.434647039308 | -157.31117400 | -157.34571058 |  |  |  | False | `tert-butyl_cation_optfreq\tert-butyl_cation_distorted3.out` |
| raw_e3e3b1ecb075 | ethyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 1 | -78.796065250507 | -78.73224215 | -78.75883986 |  |  |  | False | `ethyl_cation_optfreq\ethyl_cation.out` |
| raw_e940d7544545 | propyl_cation_optfreq | `! OPT FREQ B3LYP 6-31G*` | 1,1 | True | True | True | True | 1 | -118.122119057604 | -118.02850718 | -118.05920817 |  |  |  | False | `propyl_cation_optfreq\propyl_cation.out` |
| raw_ea41c1f132d3 | propene_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 1 | -117.814618351549 | -117.73055274 | -117.75963494 |  |  |  | False | `propene_optfreq\propene.out` |
| raw_ffafa8845e40 | benzene_optfreq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -232.089662014160 | -231.98363977 | -232.01409528 |  |  |  | False | `benzene_optfreq\benzene.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `results\carbocation_formation_energies.md:3`: | R-H Molecule | R-H SMILES | R+ Carbocation | R+ SMILES | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `results\carbocation_formation_report.md:4`: This report presents the results of DFT calculations (B3LYP/6-31G*) for carbocation formation energies according to the reaction:
- `results\carbocation_formation_report.md:17`: | R-H Molecule | R-H SMILES | R+ Carbocation | R+ SMILES | ΔH (kcal/mol) | ΔG (kcal/mol) |
