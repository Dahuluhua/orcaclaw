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

- `! B3LYP 6-31G(d) OPT FREQ`: 12 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_3f7f0174fc25 | methylcycloheptane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -314.258632759905 | -314.02115681 | -314.06284948 |  |  |  | False | `methylcycloheptane_OPT_FREQ\methylcycloheptane.out` |
| raw_42c37894d203 | cycloheptane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -274.974604808220 | -274.76661839 | -274.80524601 |  |  |  | False | `cycloheptane_OPT_FREQ\cycloheptane.out` |
| raw_6a450eefa094 | methylcyclohexane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -274.976403968903 | -274.76906039 | -274.80836012 |  |  |  | False | `methylcyclohexane_OPT_FREQ\methylcyclohexane.out` |
| raw_8cb08469f92b | methylcyclopentane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -235.693592784677 | -235.51668407 | -235.55421961 |  |  |  | False | `methylcyclopentane_OPT_FREQ\methylcyclopentane.out` |
| raw_8df6e4d6da32 | cyclobutane_distorted_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -157.093924387854 | -156.97750622 | -157.00875131 |  |  |  | False | `cyclobutane_distorted_OPT_FREQ\cyclobutane_distorted.out` |
| raw_92731554facd | cyclohexane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -235.691131679812 | -235.51319492 | -235.54940022 |  |  |  | False | `cyclohexane_OPT_FREQ\cyclohexane.out` |
| raw_ba18f28f2178 | cyclobutane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 1 | -157.092657128827 | -156.97718898 | -157.00737197 |  |  |  | False | `cyclobutane_OPT_FREQ\cyclobutane.out` |
| raw_ca81eb243251 | cyclooctane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -314.248794502659 | -314.01064699 | -314.05190426 |  |  |  | False | `cyclooctane_OPT_FREQ\cyclooctane.out` |
| raw_dbac141e437f | methylcyclopropane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -157.092711200987 | -156.97712906 | -157.00923721 |  |  |  | False | `methylcyclopropane_OPT_FREQ\methylcyclopropane.out` |
| raw_dcb3ec85c4c9 | methylcyclobutane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -196.381160349047 | -196.23529273 | -196.26989288 |  |  |  | False | `methylcyclobutane_OPT_FREQ\methylcyclobutane.out` |
| raw_df8f538dc051 | cyclopentane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -196.408004257189 | -196.26052391 | -196.29560537 |  |  |  | False | `cyclopentane_OPT_FREQ\cyclopentane.out` |
| raw_e5fbe8939597 | cyclopropane_OPT_FREQ | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -117.805748718015 | -117.71976041 | -117.74770206 |  |  |  | False | `cyclopropane_OPT_FREQ\cyclopropane.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `report.md:1`: # Ring Strain Energies of Cycloalkanes (C3 to C8)
- `report.md:5`: This report presents the computational investigation of ring strain energies for cycloalkanes ranging from cyclopropane (C3H6) to cyclooctane (C8H16). The calculations were performed using the B3LYP/6-31G(d) level of theory, with all structures fully optimized and verified as true energy minima through frequency calculations.
- `report.md:11`: 3. These energies were used to estimate the relative ring strain of each cycloalkane, with cyclohexane (C6H12) as the reference zero-strain point.
- `report.md:17`: | n | Reaction                                    | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `report.md:19`: | 4 | Cyclobutane → Methylcyclopropane            |     +0.24     |     −0.30     |
- `report.md:20`: | 5 | Cyclopentane → Methylcyclobutane            |    +15.83     |    +16.13     |
- `report.md:21`: | 6 | Cyclohexane → Methylcyclopentane            |     −2.19     |     −3.02     |
- `report.md:22`: | 7 | Cycloheptane → Methylcyclohexane            |     −1.53     |     −1.95     |
- `report.md:23`: | 8 | Cyclooctane → Methylcycloheptane            |     −6.60     |     −6.87     |
- `report.md:25`: ## Relative Ring Strain Energies
- `report.md:27`: Using cyclohexane as the reference point (zero strain energy):
- `report.md:29`: | Ring size | Strain ΔH (kcal/mol) | Strain ΔG (kcal/mol) |
- `report.md:40`: The results show clear trends in ring strain energies across the cycloalkane series:
- `report.md:42`: 1. Cyclopropane (C3H6) and cyclobutane (C4H8) exhibit the highest strain energies, which can be attributed to their highly distorted bond angles.
- `report.md:44`: 2. Cyclopentane (C5H10) shows moderate strain, likely due to unfavorable torsional interactions.
- `report.md:46`: 3. Cyclohexane (C6H12), our reference point, adopts a chair conformation that minimizes strain.
- `report.md:48`: 4. Cycloheptane (C7H14) shows slightly negative strain relative to cyclohexane.
- `report.md:50`: 5. Cyclooctane (C8H16) shows more significant negative strain compared to cyclohexane.
- `report.md:52`: The negative strain values for rings larger than cyclohexane suggest that these larger rings may have favorable conformations that reduce strain compared to the reference cyclohexane.
- `report.md:56`: All calculations were performed using B3LYP/6-31G(d) level of theory with frequency calculations to obtain thermodynamic properties. All structures were confirmed to be true energy minima with no imaginary frequencies.
- `report.md:60`: | Molecule | Enthalpy (Eh) | Gibbs Free Energy (Eh) |
- `report.md:62`: | Cyclopropane | -117.71976041 | -117.74770206 |
- `report.md:63`: | Cyclobutane | -156.97750622 | -157.00875131 |
- `report.md:64`: | Cyclopentane | -196.26052391 | -196.29560537 |
- `report.md:65`: | Cyclohexane | -235.51319492 | -235.54940022 |
- `report.md:66`: | Cycloheptane | -274.76661839 | -274.80524601 |
- `report.md:67`: | Cyclooctane | -314.01064699 | -314.05190426 |
- `report.md:68`: | Methylcyclopropane | -156.97712906 | -157.00923721 |
- `report.md:69`: | Methylcyclobutane | -196.23529273 | -196.26989288 |
- `report.md:70`: | Methylcyclopentane | -235.51668407 | -235.55421961 |
- `report.md:71`: | Methylcyclohexane | -274.76906039 | -274.80836012 |
- `report.md:72`: | Methylcycloheptane | -314.02115681 | -314.06284948 |
