# Deterministic artifact evidence: UQE07

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 13. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 12/13 |
| SCF convergence marker | 13/13 |
| geometry optimization convergence | 12/13 |
| frequency block | 12/13 |
| final energy | 12/13 |
| enthalpy | 12/13 |
| Gibbs free energy | 12/13 |
| MO table | 12/13 |
| Mulliken charges | 12/13 |
| Loewdin charges | 12/13 |
| Hirshfeld charges | 12/13 |
| TDDFT excited states | 0/13 |
| fosc(P2) table | 0/13 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G(d)`: 13 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_048595409943 | methylcycloheptane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.252772142799 | -314.01498741 | -314.05692134 |  |  |  | False | `methylcycloheptane_OPT_FREQ\methylcycloheptane.out` |
| raw_2c0177c421b5 | cyclobutane_distorted_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.093924387447 | -156.97750620 | -157.00875126 |  |  |  | False | `cyclobutane_distorted_OPT_FREQ\cyclobutane_distorted.out` |
| raw_3cb9a4c14657 | cycloheptane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.974604805932 | -274.76661839 | -274.80524601 |  |  |  | False | `cycloheptane_OPT_FREQ\cycloheptane.out` |
| raw_4c47e99eaedf | cyclooctane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.248794496713 | -314.01064700 | -314.05190430 |  |  |  | False | `cyclooctane_OPT_FREQ\cyclooctane.out` |
| raw_4d40696f6f53 | cyclopropane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -117.805748718015 | -117.71976041 | -117.74770206 |  |  |  | False | `cyclopropane_OPT_FREQ\cyclopropane.out` |
| raw_94a678df77ec | methylcyclobutane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.381161830374 | -196.23529021 | -196.26988374 |  |  |  | False | `methylcyclobutane_OPT_FREQ\methylcyclobutane.out` |
| raw_9650a1f1c695 | cyclopentane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.408004257189 | -196.26052391 | -196.29560537 |  |  |  | False | `cyclopentane_OPT_FREQ\cyclopentane.out` |
| raw_a7a8ea5de405 | cyclohexane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.691131679857 | -235.51319491 | -235.54940022 |  |  |  | False | `cyclohexane_OPT_FREQ\cyclohexane.out` |
| raw_c6b616d10aec | methylcyclopropane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.092712488969 | -156.97713515 | -157.00924504 |  |  |  | False | `methylcyclopropane_OPT_FREQ\methylcyclopropane.out` |
| raw_cf8c4a180043 | methylcyclohexane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.986706842154 | -274.77956824 | -274.81821703 |  |  |  | False | `methylcyclohexane_OPT_FREQ\methylcyclohexane.out` |
| raw_e0ca14796794 | methylcyclopentane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.693610326414 | -235.51670625 | -235.55442040 |  |  |  | False | `methylcyclopentane_OPT_FREQ\methylcyclopentane.out` |
| raw_e5bd41a89bbe | cyclobutane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 1 | -157.092657128299 | -156.97718898 | -157.00737197 |  |  |  | False | `cyclobutane_OPT_FREQ\cyclobutane.out` |
| raw_f9cd6319e48c | cyclobutane_distorted_OPT_FREQ_backup | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `cyclobutane_distorted_OPT_FREQ_backup\cyclobutane_distorted.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `report.md:1`: # Ring Strain Energy of Cycloalkanes Report
- `report.md:4`: This report presents the results of calculations to determine the ring strain energies of cycloalkanes with ring sizes n=3 to n=8. The approach involves studying the reactions cyclo(CnH2n) → cyclo(Cn-1H2n−3)-CH3 for n=4 to n=8, using B3LYP/6-31G(d) as the computational method.
- `report.md:8`: 2. Frequency calculations were performed on all optimized structures to obtain enthalpy (H) and Gibbs free energy (G) values
- `report.md:9`: 3. The enthalpy and Gibbs free energy changes (ΔH and ΔG) for each reaction were calculated
- `report.md:10`: 4. Ring strain energies were determined by taking cyclohexane (n=6) as the reference point (zero strain)
- `report.md:13`: All calculations were performed at the B3LYP/6-31G(d) level of theory. Geometry optimizations were followed by frequency calculations to ensure that all structures were true minima (no imaginary frequencies) and to obtain thermodynamic data.
- `report.md:17`: ### Enthalpy and Gibbs Free Energy Values
- `report.md:18`: | Molecule | Enthalpy (Eh) | Gibbs Free Energy (Eh) |
- `report.md:20`: | Cyclopropane (n=3) | -117.71976041 | -117.74770206 |
- `report.md:21`: | Cyclobutane (n=4) | -156.97845041 | -157.00875126 |
- `report.md:22`: | Cyclopentane (n=5) | -196.26146812 | -196.29560537 |
- `report.md:23`: | Cyclohexane (n=6) | -235.51413912 | -235.54940022 |
- `report.md:24`: | Cycloheptane (n=7) | -274.76756260 | -274.80524601 |
- `report.md:25`: | Cyclooctane (n=8) | -314.01159121 | -314.05190430 |
- `report.md:26`: | Methylcyclopropane | -156.97807936 | -157.00924504 |
- `report.md:27`: | Methylcyclobutane | -196.23623442 | -196.26988374 |
- `report.md:28`: | Methylcyclopentane | -235.51765046 | -235.55442040 |
- `report.md:29`: | Methylcyclohexane | -274.78051245 | -274.81821703 |
- `report.md:30`: | Methylcycloheptane | -314.01593162 | -314.05692134 |
- `report.md:32`: ### Reaction Energies and Ring Strain
- `report.md:33`: | Ring size (n) | ΔH_rxn (kcal mol⁻¹) | ΔG_rxn (kcal mol⁻¹) | Ring strain ΔH (kcal mol⁻¹) | Ring strain ΔG (kcal mol⁻¹) |
- `report.md:43`: The results show that cyclohexane (n=6) has the lowest ring strain, as expected, which is why it was chosen as the reference point. Cyclopropane (n=3) has the highest ring strain, followed by cyclobutane (n=4), which is consistent with established chemical principles. The strain decreases as the ring size increases from n=3 to n=6, then increases again for n=7 and n=8, creating the well-known "Baeyer strain" pattern.
- `report.md:46`: The ring strain energies for cycloalkanes have been successfully calculated using DFT methods. The results follow the expected pattern, with cyclohexane exhibiting minimal strain and smaller rings showing significant strain due to angle deformation. The strain in larger rings (n>6) is attributed to transannular interactions rather than angle strain.
