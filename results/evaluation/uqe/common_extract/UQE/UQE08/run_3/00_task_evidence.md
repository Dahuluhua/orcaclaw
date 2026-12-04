# Deterministic artifact evidence: UQE08

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 13. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 13/13 |
| SCF convergence marker | 13/13 |
| geometry optimization convergence | 13/13 |
| frequency block | 13/13 |
| final energy | 13/13 |
| enthalpy | 13/13 |
| Gibbs free energy | 13/13 |
| MO table | 13/13 |
| Mulliken charges | 13/13 |
| Loewdin charges | 13/13 |
| Hirshfeld charges | 13/13 |
| TDDFT excited states | 0/13 |
| fosc(P2) table | 0/13 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G(d)`: 13 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_3637c343b712 | methylcyclohexane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.976403968903 | -274.76906039 | -274.80836012 |  |  |  | False | `methylcyclohexane_OPT_FREQ\methylcyclohexane.out` |
| raw_63c43b3198aa | cyclohexane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.691131679646 | -235.51319492 | -235.54940025 |  |  |  | False | `cyclohexane_OPT_FREQ\cyclohexane.out` |
| raw_669903a1f12b | methylcyclopropane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.092712488969 | -156.97713515 | -157.00924504 |  |  |  | False | `methylcyclopropane_OPT_FREQ\methylcyclopropane.out` |
| raw_6b42e38ae5a8 | cyclooctane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.248794503255 | -314.01064700 | -314.05190426 |  |  |  | False | `cyclooctane_OPT_FREQ\cyclooctane.out` |
| raw_6b6d335963d9 | methylcycloheptane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.258632759905 | -314.02115681 | -314.06284948 |  |  |  | False | `methylcycloheptane_OPT_FREQ\methylcycloheptane.out` |
| raw_9af443643205 | cyclobutane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 1 | -157.092657128839 | -156.97718898 | -157.00737196 |  |  |  | False | `cyclobutane_OPT_FREQ\cyclobutane.out` |
| raw_9ec1041ad965 | cyclopropane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -117.805748717949 | -117.71976041 | -117.74770206 |  |  |  | False | `cyclopropane_OPT_FREQ\cyclopropane.out` |
| raw_ae2c6d31434b | cyclobutane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.093924387429 | -156.97750620 | -157.00875126 |  |  |  | False | `cyclobutane_OPT_FREQ\cyclobutane_distorted.out` |
| raw_b25c5d2aba06 | cycloheptane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.974604808322 | -274.76661838 | -274.80524599 |  |  |  | False | `cycloheptane_OPT_FREQ\cycloheptane.out` |
| raw_de4204de185f | methylcyclooctane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -353.532951697352 | -353.26531930 | -353.30943151 |  |  |  | False | `methylcyclooctane_OPT_FREQ\methylcyclooctane.out` |
| raw_f216a2a9d201 | methylcyclopentane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.693592784498 | -235.51668408 | -235.55421954 |  |  |  | False | `methylcyclopentane_OPT_FREQ\methylcyclopentane.out` |
| raw_f6d425c90548 | cyclopentane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.408004257189 | -196.26052391 | -196.29560537 |  |  |  | False | `cyclopentane_OPT_FREQ\cyclopentane.out` |
| raw_fa9ed1f70774 | methylcyclobutane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.381160344625 | -196.23529260 | -196.26989270 |  |  |  | False | `methylcyclobutane_OPT_FREQ\methylcyclobutane.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `report.md:1`: # Ring Strain Energies of Cycloalkanes
- `report.md:4`: This report presents the calculation of ring strain energies for cycloalkanes of sizes 3-8 using density functional theory. The calculations were performed at the B3LYP/6-31G(d) level of theory with frequency calculations to obtain accurate thermochemical data.
- `report.md:7`: The ring strain energies were calculated based on the isodesmic reaction:
- `report.md:10`: The enthalpy (ΔH) and Gibbs free energy (ΔG) changes for these reactions were calculated for n=4 to 8. Cyclohexane was chosen as the reference point for zero strain energy, and the relative strain energies of other cycloalkanes were determined accordingly.
- `report.md:17`: - Cyclopropane: H = -117.71976041 Eh, G = -117.74770206 Eh
- `report.md:18`: - Cyclobutane: H = -156.97750620 Eh, G = -157.00875126 Eh
- `report.md:19`: - Cyclopentane: H = -196.26052391 Eh, G = -196.29560537 Eh
- `report.md:20`: - Cyclohexane: H = -235.51319492 Eh, G = -235.54940025 Eh
- `report.md:21`: - Cycloheptane: H = -274.76661838 Eh, G = -274.80524599 Eh
- `report.md:22`: - Cyclooctane: H = -314.01064700 Eh, G = -314.05190426 Eh
- `report.md:25`: - Methylcyclopropane: H = -156.97713515 Eh, G = -157.00924504 Eh
- `report.md:26`: - Methylcyclobutane: H = -196.23529260 Eh, G = -196.26989270 Eh
- `report.md:27`: - Methylcyclopentane: H = -235.51668408 Eh, G = -235.55421954 Eh
- `report.md:28`: - Methylcyclohexane: H = -274.76906039 Eh, G = -274.80836012 Eh
- `report.md:29`: - Methylcycloheptane: H = -314.02115681 Eh, G = -314.06284948 Eh
- `report.md:30`: - Methylcyclooctane: H = -353.26531930 Eh, G = -353.30943151 Eh
- `report.md:35`: | n  | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `report.md:43`: ### Relative Ring Strain Energies
- `report.md:44`: Setting cyclohexane (n=6) as the zero strain reference:
- `report.md:56`: The results show that cyclopropane and cyclobutane have the highest ring strain energies, consistent with their small ring sizes and high bond angle distortions. Cyclopentane appears to be slightly more stable than cyclohexane in this model, while cycloheptane has a small strain and cyclooctane shows moderate strain. These results align with the known trend that cyclohexane is particularly stable due to its ability to adopt a strain-free chair conformation.
- `report.md:58`: The pattern of ring strain energies follows a non-monotonic trend:
