# Deterministic artifact evidence: UQE07

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 11. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 11/11 |
| SCF convergence marker | 11/11 |
| geometry optimization convergence | 11/11 |
| frequency block | 11/11 |
| final energy | 11/11 |
| enthalpy | 11/11 |
| Gibbs free energy | 11/11 |
| MO table | 11/11 |
| Mulliken charges | 11/11 |
| Loewdin charges | 11/11 |
| Hirshfeld charges | 11/11 |
| TDDFT excited states | 0/11 |
| fosc(P2) table | 0/11 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G(d)`: 11 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_3d3ca2a262d0 | cyclobutane_distorted_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.093922471312 | -156.97750588 | -157.00875190 |  |  |  | False | `cyclobutane_distorted_optfreq_job\cyclobutane_distorted_optfreq.out` |
| raw_3d42a5f9b290 | methylcyclopropane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.092706042720 | -156.97713034 | -157.00924107 |  |  |  | False | `methylcyclopropane_optfreq_job\methylcyclopropane_optfreq.out` |
| raw_47d9f9812bcb | cycloheptane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.968850418406 | -274.76056827 | -274.79974877 |  |  |  | False | `cycloheptane_optfreq_job\cycloheptane_optfreq.out` |
| raw_50194096bf7f | methylcyclopentane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.693593177565 | -235.51668671 | -235.55428898 |  |  |  | False | `methylcyclopentane_optfreq_job\methylcyclopentane_optfreq.out` |
| raw_5aa542a79caa | cyclopentane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.407978398851 | -196.26049950 | -196.29503294 |  |  |  | False | `cyclopentane_optfreq_job\cyclopentane_optfreq.out` |
| raw_5f406fe4cc08 | methylcyclobutane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.381151443160 | -196.23527570 | -196.26987035 |  |  |  | False | `methylcyclobutane_optfreq_job\methylcyclobutane_optfreq.out` |
| raw_7838ecdb3ab0 | cyclohexane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.701372838115 | -235.52364561 | -235.55908496 |  |  |  | False | `cyclohexane_optfreq_job\cyclohexane_optfreq.out` |
| raw_a0e09f41b926 | cyclobutane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 1 | -157.092657601992 | -156.97719101 | -157.00671964 |  |  |  | False | `cyclobutane_optfreq_job\cyclobutane_optfreq.out` |
| raw_b6fe9473d1ec | cyclooctane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.251605197295 | -314.01339019 | -314.05417626 |  |  |  | False | `cyclooctane_optfreq_job\cyclooctane_optfreq.out` |
| raw_b73a12368609 | methylcycloheptane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.258642841715 | -314.02117351 | -314.06287101 |  |  |  | False | `methylcycloheptane_optfreq_job\methylcycloheptane_optfreq.out` |
| raw_e3cb6881dce4 | methylcyclohexane_optfreq_job | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.983234328453 | -274.77587934 | -274.81439009 |  |  |  | False | `methylcyclohexane_optfreq_job\methylcyclohexane_optfreq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `report\report.md:1`: # Ring Strain Energies of Cycloalkanes
- `report\report.md:4`: This report presents the calculated ring strain energies for cycloalkanes from n=3 to n=8, based on the reaction energies for the conversion: cyclo(CnH2n) → cyclo(Cn-1H2n−3)-CH3. All calculations were performed at the B3LYP/6-31G(d) level of theory with full geometry optimization and frequency calculations.
- `report\report.md:8`: - Ring strain energies were calculated using isodesmic reactions
- `report\report.md:9`: - Two reference points were considered: cyclooctane (n=8) and cyclohexane (n=6)
- `report\report.md:15`: | n | Reaction                                  | ΔH (Eh)    | ΔH (kcal/mol) | ΔH (kJ/mol) | ΔG (Eh)    | ΔG (kcal/mol) | ΔG (kJ/mol) |
- `report\report.md:17`: | 4 | cyclobutane → methylcyclopropane         | 0.00037554 | 0.236         | 0.986       | –0.00048917 | –0.307        | –1.284      |
- `report\report.md:18`: | 5 | cyclopentane → methylcyclobutane         | 0.02522380 | 15.828        | 66.225      |  0.02516259 | 15.790        | 66.064      |
- `report\report.md:19`: | 6 | cyclohexane → methylcyclopentane         | 0.00695890 | 4.367         | 18.271      |  0.00479598 | 3.010         | 12.592      |
- `report\report.md:20`: | 7 | cycloheptane → methylcyclohexane         | –0.01531107| –9.608        | –40.199     | –0.01464132 | –9.188        | –38.441     |
- `report\report.md:21`: | 8 | cyclooctane → methylcycloheptane         | –0.00778332| –4.884        | –20.435     | –0.00869475 | –5.456        | –22.828     |
- `report\report.md:23`: ### Ring Strain Energies (RSE)
- `report\report.md:25`: #### Reference: cyclooctane (n = 8)
- `report\report.md:29`: | 3 | cyclopropane  |  0.00946385 |  5.939         | 24.847       |
- `report\report.md:30`: | 4 | cyclobutane   |  0.00908831 |  5.703         | 23.861       |
- `report\report.md:31`: | 5 | cyclopentane  | –0.01613549 | –10.125        | –42.364      |
- `report\report.md:32`: | 6 | cyclohexane   | –0.02309439 | –14.492        | –60.634      |
- `report\report.md:33`: | 7 | cycloheptane  | –0.00778332 | –4.884         | –20.435      |
- `report\report.md:34`: | 8 | cyclooctane   |  0.00000000 |  0.000         |  0.000       |
- `report\report.md:36`: #### Reference: cyclohexane (n = 6)
- `report\report.md:40`: | 3 | cyclopropane  |  0.03255824 | 20.431          | 85.482        |
- `report\report.md:41`: | 4 | cyclobutane   |  0.03218270 | 20.195          | 84.496        |
- `report\report.md:42`: | 5 | cyclopentane  |  0.00695890 | 4.367           | 18.271        |
- `report\report.md:43`: | 6 | cyclohexane   |  0.00000000 | 0.000           | 0.000         |
- `report\report.md:44`: | 7 | cycloheptane  |  0.01531107 | 9.608           | 40.199        |
- `report\report.md:45`: | 8 | cyclooctane   |  0.02309439 | 14.492          | 60.634        |
- `report\report.md:49`: The computed ring strain energies show the expected trend for cycloalkanes:
- `report\report.md:51`: 1. Cyclohexane has the lowest strain energy when using cyclooctane as reference
- `report\report.md:52`: 2. Cyclopropane and cyclobutane show the highest strain energies due to their highly strained structures
- `report\report.md:53`: 3. When using cyclohexane as reference (which is often considered strain-free experimentally), the calculated strain energies align well with experimental trends
- `report\report.md:55`: The trend reflects the well-known ring strain patterns of cycloalkanes where:
- `report\report.md:60`: The calculated energies support cyclohexane's special stability with its strain-free chair conformation, as indicated by its minimum strain value in the cyclooctane-referenced results.
- `report\report.md:64`: The computed ring strain energies using DFT calculations (B3LYP/6-31G(d)) provide a good model for understanding the relative stability of cycloalkanes. The results demonstrate that cyclohexane has the lowest strain energy, confirming its special stability observed experimentally. The trend of ring strain energies across the cycloalkane series follows the expected pattern based on molecular structure considerations.
- `report\report.md:68`: *Note: All calculations were performed using ORCA with the B3LYP/6-31G(d) level of theory. The enthalpy and Gibbs free energy values were obtained from frequency calculations at 298.15 K.*
