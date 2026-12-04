# Deterministic artifact evidence: UQE07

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

- `! OPT FREQ`: 12 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_08039f92f1dd | cyclooctane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -314.248794502386 | -314.01064699 | -314.05190427 |  |  |  | False | `cyclooctane\cyclooctane_opt_freq_job\cyclooctane_opt_freq.out` |
| raw_0e5fc9374177 | cyclopropane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -117.805748718017 | -117.71976040 | -117.74770206 |  |  |  | False | `cyclopropane\cyclopropane_opt_freq_job\cyclopropane_opt_freq.out` |
| raw_4b6d954d495e | cyclohexane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -235.691131679863 | -235.51319491 | -235.54940023 |  |  |  | False | `cyclohexane\cyclohexane_opt_freq_job\cyclohexane_opt_freq.out` |
| raw_577c54063f65 | methylcyclohexane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -274.986706841271 | -274.77956822 | -274.81821701 |  |  |  | False | `methylcyclohexane\methylcyclohexane_opt_freq_job\methylcyclohexane_opt_freq.out` |
| raw_6867324076cc | methylcycloheptane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -314.252772142799 | -314.01498741 | -314.05692134 |  |  |  | False | `methylcycloheptane\methylcycloheptane_opt_freq_job\methylcycloheptane_opt_freq.out` |
| raw_7c4c095f5db1 | methylcyclopentane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -235.693610327189 | -235.51670624 | -235.55442008 |  |  |  | False | `methylcyclopentane\methylcyclopentane_opt_freq_job\methylcyclopentane_opt_freq.out` |
| raw_96077aa7dc25 | cyclobutane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 1 | -157.092657128276 | -156.97718898 | -157.00737197 |  |  |  | False | `cyclobutane\cyclobutane_opt_freq_job\cyclobutane_opt_freq.out` |
| raw_b079bc358e98 | methylcyclobutane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -196.381161831513 | -196.23529018 | -196.26988368 |  |  |  | False | `methylcyclobutane\methylcyclobutane_opt_freq_job\methylcyclobutane_opt_freq.out` |
| raw_ba4f23624c98 | methylcyclopropane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -157.092712488969 | -156.97713515 | -157.00924504 |  |  |  | False | `methylcyclopropane\methylcyclopropane_opt_freq_job\methylcyclopropane_opt_freq.out` |
| raw_bafce90d131b | cyclobutane_distorted_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -157.093924387855 | -156.97750623 | -157.00875132 |  |  |  | False | `cyclobutane\cyclobutane_distorted_opt_freq_job\cyclobutane_distorted_opt_freq.out` |
| raw_c8f6c2c9f105 | cycloheptane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -274.974604805917 | -274.76661838 | -274.80524600 |  |  |  | False | `cycloheptane\cycloheptane_opt_freq_job\cycloheptane_opt_freq.out` |
| raw_de33bd58ada4 | cyclopentane_opt_freq_job | `! OPT FREQ` | 0,1 | True | True | True | True | 0 | -196.408004257189 | -196.26052391 | -196.29560537 |  |  |  | False | `cyclopentane\cyclopentane_opt_freq_job\cyclopentane_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `report\report.md:1`: # Ring Strain Energy Analysis Report
- `report\report.md:4`: This report presents the calculated ring strain energies of cycloalkanes (C₃H₆ to C₈H₁₆) using computational chemistry methods. The analysis is based on the reactions:
- `report\report.md:13`: - Enthalpies (H) and Gibbs free energies (G) were obtained from these calculations
- `report\report.md:17`: | Molecule | Enthalpy (Hartree) | Gibbs Free Energy (Hartree) |
- `report\report.md:19`: | Cyclopropane | -117.71976040 | -117.74770206 |
- `report\report.md:20`: | Cyclobutane | -156.97750623 | -157.00875132 |
- `report\report.md:21`: | Cyclopentane | -196.26052391 | -196.29560537 |
- `report\report.md:22`: | Cyclohexane | -235.51319491 | -235.54940023 |
- `report\report.md:23`: | Cycloheptane | -274.76661838 | -274.80524600 |
- `report\report.md:24`: | Cyclooctane | -314.01064699 | -314.05190427 |
- `report\report.md:25`: | Methylcyclopropane | -156.97713515 | -157.00924504 |
- `report\report.md:26`: | Methylcyclobutane | -196.23529018 | -196.26988368 |
- `report\report.md:27`: | Methylcyclopentane | -235.51670624 | -235.55442008 |
- `report\report.md:28`: | Methylcyclohexane | -274.77956822 | -274.81821701 |
- `report\report.md:29`: | Methylcycloheptane | -314.01498741 | -314.05692134 |
- `report\report.md:33`: | n | Reaction | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `report\report.md:35`: | 4 | cyclobutane → methylcyclopropane | +0.23 | -0.31 |
- `report\report.md:36`: | 5 | cyclopentane → methylcyclobutane | +15.83 | +16.14 |
- `report\report.md:37`: | 6 | cyclohexane → methylcyclopentane | -2.20 | -3.15 |
- `report\report.md:38`: | 7 | cycloheptane → methylcyclohexane | -8.13 | -8.14 |
- `report\report.md:39`: | 8 | cyclooctane → methylcycloheptane | -2.72 | -3.15 |
- `report\report.md:41`: ## Ring Strain Energies
- `report\report.md:43`: ### Using cyclooctane (n=8) as reference (zero strain)
- `report\report.md:45`: | Ring Size | Ring Strain Enthalpy (kcal/mol) | Ring Strain Gibbs Energy (kcal/mol) |
- `report\report.md:54`: ### Using cyclohexane (n=6) as reference (zero strain)
- `report\report.md:56`: | Ring Size | Ring Strain Enthalpy (kcal/mol) | Ring Strain Gibbs Energy (kcal/mol) |
- `report\report.md:67`: The ring strain energies reflect the relative stability of different cycloalkane ring sizes. When using cyclohexane as the reference point (zero strain):
- `report\report.md:69`: 1. Cyclopropane (C₃H₆) shows the highest ring strain (~13.9 kcal/mol), which is expected due to its highly strained triangular structure.
- `report\report.md:70`: 2. Cyclobutane (C₄H₈) also exhibits significant strain (~13.6 kcal/mol) due to bond angle distortion.
- `report\report.md:71`: 3. Cyclopentane (C₅H₁₀) shows minimal negative strain (-2.2 kcal/mol), indicating slightly more stability than cyclohexane.
- `report\report.md:72`: 4. Cyclohexane (C₆H₁₂) is set as the reference with zero strain, as it can adopt a strain-free chair conformation.
- `report\report.md:75`: These computational results align with the established understanding that cyclohexane represents the most strain-free cycloalkane due to its ability to adopt the chair conformation that minimizes both angle strain and torsional strain.
