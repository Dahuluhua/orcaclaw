# Deterministic artifact evidence: UQE08

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 12. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 12/12 |
| SCF convergence marker | 12/12 |
| geometry optimization convergence | 12/12 |
| frequency block | 12/12 |
| final energy | 12/12 |
| enthalpy | 12/12 |
| Gibbs free energy | 12/12 |
| MO table | 12/12 |
| Mulliken charges | 12/12 |
| Loewdin charges | 12/12 |
| Hirshfeld charges | 12/12 |
| TDDFT excited states | 0/12 |
| fosc(P2) table | 0/12 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G(d)`: 12 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_01f9f2112b23 | C5H10 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.408004257189 | -196.26052391 | -196.29560537 |  |  |  | False | `C5H10\C5H10.out` |
| raw_07dc7a02f2cd | C5H9_CH3 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.693610326566 | -235.51670625 | -235.55442040 |  |  |  | False | `C5H9_CH3\C5H9_CH3.out` |
| raw_49d49691cab3 | C3H5_CH3 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.092712488969 | -156.97713515 | -157.00924504 |  |  |  | False | `C3H5_CH3\C3H5_CH3.out` |
| raw_65629c0fe3ab | C4H8 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 1 | -157.092657128287 | -156.97718898 | -157.00737197 |  |  |  | False | `C4H8\C4H8.out` |
| raw_8e280c61a4bc | C3H6 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -117.805748717980 | -117.71976041 | -117.74770206 |  |  |  | False | `C3H6\C3H6.out` |
| raw_9397b3072c7a | C4H7_CH3 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.381161831369 | -196.23529018 | -196.26988368 |  |  |  | False | `C4H7_CH3\C4H7_CH3.out` |
| raw_9acb827ff95a | C6H11_CH3 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.986706842134 | -274.77956824 | -274.81821702 |  |  |  | False | `C6H11_CH3\C6H11_CH3.out` |
| raw_a26434665700 | C6H12 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.691131679793 | -235.51319490 | -235.54940021 |  |  |  | False | `C6H12\C6H12.out` |
| raw_a9545648bab1 | C8H16 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.248794502490 | -314.01064701 | -314.05190428 |  |  |  | False | `C8H16\C8H16.out` |
| raw_b57f7e491008 | C7H14 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.974604808265 | -274.76661839 | -274.80524601 |  |  |  | False | `C7H14\C7H14.out` |
| raw_bb8c2eb9d009 | C7H13_CH3 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.252772142799 | -314.01498741 | -314.05692134 |  |  |  | False | `C7H13_CH3\C7H13_CH3.out` |
| raw_d42e7289def0 | C4H8 | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.093924387662 | -156.97750623 | -157.00875133 |  |  |  | False | `C4H8\C4H8_distorted.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `report.md:1`: # Ring Strain Energies in Cycloalkanes
- `report.md:4`: This report presents the thermodynamic analysis of cycloalkane ring strain energies. The calculations were performed at the B3LYP/6-31G(d) level of theory for cycloalkanes ranging from 3 to 8 carbon atoms (cyclopropane to cyclooctane).
- `report.md:9`: 3. Determined ring strain energies using cyclohexane as the reference (zero strain) point
- `report.md:14`: | n | Reaction                                    | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `report.md:16`: | 4 | Cyclobutane → Cyclopropylmethane            |        0.23   |       –0.31   |
- `report.md:17`: | 5 | Cyclopentane → Cyclobutylmethane            |       15.83   |       16.14   |
- `report.md:18`: | 6 | Cyclohexane → Cyclopentylmethane            |       –2.20   |       –3.15   |
- `report.md:19`: | 7 | Cycloheptane → Cyclohexylmethane            |       –8.13   |       –8.14   |
- `report.md:20`: | 8 | Cyclooctane → Cycloheptylmethane            |       –2.72   |       –3.15   |
- `report.md:22`: ## Ring Strain Energies
- `report.md:24`: | n | Cycloalkane    | Ring Strain Enthalpy (kcal/mol) | Ring Strain Free Energy (kcal/mol) |
- `report.md:26`: | 3 | Cyclopropane   |                          23.12  |                             16.94  |
- `report.md:27`: | 4 | Cyclobutane    |                          19.64  |                             15.17  |
- `report.md:28`: | 5 | Cyclopentane   |                           0.30  |                             –2.79  |
- `report.md:29`: | 6 | Cyclohexane    |                           0.00  |                              0.00  |
- `report.md:30`: | 7 | Cycloheptane   |                          –0.77  |                              1.50  |
- `report.md:31`: | 8 | Cyclooctane    |                           4.36  |                              8.76  |
- `report.md:35`: The ring strain energies follow the expected trend, with the smallest rings (cyclopropane and cyclobutane) showing the highest strain energies due to bond angle distortion. Cyclohexane is used as the reference point (zero strain) due to its chair conformation that minimizes strain. Cyclopentane shows minimal strain, while larger rings (particularly cyclooctane) show increasing strain due to transannular interactions.
- `report.md:37`: The reaction energies provide insight into the relative stability of different ring sizes. The highly positive reaction energy for cyclopentane → cyclobutylmethane indicates the energetic preference for the 5-membered ring over the strained 4-membered ring plus methyl substituent.
