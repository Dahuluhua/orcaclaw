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

- `!OPT FREQ`: 12 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_2e6c83db2d45 | methylcyclobutane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -196.381161831596 | -196.23529018 | -196.26988368 |  |  |  | False | `methylcyclobutane_optfreq\methylcyclobutane_optfreq.out` |
| raw_4bbd07f7f885 | cyclobutane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 1 | -157.092657128825 | -156.97718898 | -157.00737197 |  |  |  | False | `cyclobutane_optfreq\cyclobutane_optfreq.out` |
| raw_601000672c4d | methylcyclopentane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -235.693610326553 | -235.51670625 | -235.55442030 |  |  |  | False | `methylcyclopentane_optfreq\methylcyclopentane_optfreq.out` |
| raw_8ba4c145fb89 | methylcyclopropane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -157.092712488969 | -156.97713515 | -157.00924504 |  |  |  | False | `methylcyclopropane_optfreq\methylcyclopropane_optfreq.out` |
| raw_934f5633b083 | methylcyclohexane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -274.986706842107 | -274.77956824 | -274.81821703 |  |  |  | False | `methylcyclohexane_optfreq\methylcyclohexane_optfreq.out` |
| raw_99bdeefbc2d7 | methylcycloheptane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -314.252772142799 | -314.01498741 | -314.05692134 |  |  |  | False | `methylcycloheptane_optfreq\methylcycloheptane_optfreq.out` |
| raw_c0c9bb631d6b | cyclopropane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -117.805748718010 | -117.71976040 | -117.74770206 |  |  |  | False | `cyclopropane_optfreq\cyclopropane_optfreq.out` |
| raw_de9c3728d7ee | cyclobutane_distorted_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -157.093924387406 | -156.97750620 | -157.00875126 |  |  |  | False | `cyclobutane_distorted_optfreq\cyclobutane_distorted_optfreq.out` |
| raw_e3a4e93f2c74 | cyclohexane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -235.691131679611 | -235.51319492 | -235.54940022 |  |  |  | False | `cyclohexane_optfreq\cyclohexane_optfreq.out` |
| raw_ea3f863db423 | cycloheptane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -274.974604806540 | -274.76661836 | -274.80524593 |  |  |  | False | `cycloheptane_optfreq\cycloheptane_optfreq.out` |
| raw_ecd862bfb5bb | cyclooctane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -314.248794498067 | -314.01064703 | -314.05190433 |  |  |  | False | `cyclooctane_optfreq\cyclooctane_optfreq.out` |
| raw_fc88b9d41e8d | cyclopentane_optfreq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -196.408004257189 | -196.26052391 | -196.29560537 |  |  |  | False | `cyclopentane_optfreq\cyclopentane_optfreq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `report.md:1`: # Reaction Energies and Ring Strain Energies
- `report.md:3`: ## 1. Reaction Energies (ΔH and ΔG)
- `report.md:5`: | Reaction | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `report.md:7`: | Cyclobutane → Methylcyclopropane | 0.23 | -0.31 |
- `report.md:8`: | Cyclopentane → Methylcyclobutane | 15.83 | 16.14 |
- `report.md:9`: | Cyclohexane → Methylcyclopentane | -2.20 | -3.15 |
- `report.md:10`: | Cycloheptane → Methylcyclohexane | -8.13 | -8.14 |
- `report.md:11`: | Cyclooctane → Methylcycloheptane | -2.72 | -3.15 |
- `report.md:13`: ## 2. Relative Ring Strain Energies (Cyclohexane as Reference)
- `report.md:16`: | Ring Size (n) | Ring Strain ΔH (kcal/mol) | Ring Strain ΔG (kcal/mol) |
- `report.md:24`: ## 3. Ring Strain Energies vs. Ring Size
- `report.md:26`: ![Relative Ring Strain Energies](ring_strain_plot.png)
