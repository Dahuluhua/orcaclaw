# Deterministic artifact evidence: UQE02

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 22. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 22/22 |
| SCF convergence marker | 22/22 |
| geometry optimization convergence | 22/22 |
| frequency block | 22/22 |
| final energy | 22/22 |
| enthalpy | 22/22 |
| Gibbs free energy | 22/22 |
| MO table | 22/22 |
| Mulliken charges | 22/22 |
| Loewdin charges | 22/22 |
| Hirshfeld charges | 22/22 |
| TDDFT excited states | 0/22 |
| fosc(P2) table | 0/22 |

## Input methods observed

- `! HF def2-SVP OPT FREQ`: 22 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_1386db2afa4b | aspirin_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -644.470593024050 | -644.28922096 | -644.33801566 |  |  |  | False | `aspirin_HF_OPT_FREQ\aspirin_HF_OPT_FREQ.out` |
| raw_1a1ec953b6be | L-histidine_non_zwitterion_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -545.123813495665 | -544.93914108 | -544.98475481 |  |  |  | False | `L-histidine_non_zwitterion_HF_OPT_FREQ\L_histidine_non_zwitterion_HF_OPT_FREQ.out` |
| raw_2c23ff58024c | L-phenylalanine_zwitterion_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -551.007392801339 | -550.79189368 | -550.83896785 |  |  |  | False | `L-phenylalanine_zwitterion_HF_OPT_FREQ\L_phenylalanine_zwitterion_HF_OPT_FREQ.out` |
| raw_31011248fdc0 | 2-chloronitrobenzene_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -892.594907507518 | -892.48528529 | -892.52673411 |  |  |  | False | `2-chloronitrobenzene_HF_OPT_FREQ\2_chloronitrobenzene_HF_OPT_FREQ.out` |
| raw_325e931f2f19 | 2_2-biphenol_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -609.512788467730 | -609.29799050 | -609.34492166 |  |  |  | False | `2_2-biphenol_HF_OPT_FREQ\2_2_biphenol_HF_OPT_FREQ.out` |
| raw_408f24d3810d | diisopropylamide_anion_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | -1,1 | True | True | True | True | 0 | -289.513692458459 | -289.30441277 | -289.34669711 |  |  |  | False | `diisopropylamide_anion_HF_OPT_FREQ\diisopropylamide_anion_HF_OPT_FREQ.out` |
| raw_42005048beea | creatinine_imine_tautomer_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -467.132047185757 | -467.01254271 | -467.05326535 |  |  |  | False | `creatinine_imine_tautomer_HF_OPT_FREQ\creatinine_imine_tautomer_HF_OPT_FREQ.out` |
| raw_5fcaa006736a | caffeine_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -675.836934911833 | -675.62126917 | -675.67084168 |  |  |  | False | `caffeine_HF_OPT_FREQ\caffeine_HF_OPT_FREQ.out` |
| raw_6b718a49de8e | D-glucose_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -682.821059951580 | -682.59442061 | -682.64419762 |  |  |  | False | `D-glucose_HF_OPT_FREQ\D_glucose_HF_OPT_FREQ.out` |
| raw_863f0abe52ce | theobromine_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -636.837819947331 | -636.65232124 | -636.70029833 |  |  |  | False | `theobromine_HF_OPT_FREQ\theobromine_HF_OPT_FREQ_distorted.out` |
| raw_9d254a0c2e78 | diisopropylammonium_cation_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 1,1 | True | True | True | True | 0 | -290.570632861456 | -290.32611164 | -290.36885006 |  |  |  | False | `diisopropylammonium_cation_HF_OPT_FREQ\diisopropylammonium_cation_HF_OPT_FREQ.out` |
| raw_ae920beb9599 | cis-1_2-cyclohexanediol_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -383.639972864830 | -383.43950170 | -383.47898392 |  |  |  | False | `cis-1_2-cyclohexanediol_HF_OPT_FREQ\cis_1_2_cyclohexanediol_HF_OPT_FREQ.out` |
| raw_b56ab1e6e130 | R-3-hydroxycyclopentan-1-one_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -343.458803448588 | -343.31701108 | -343.35464398 |  |  |  | False | `R-3-hydroxycyclopentan-1-one_HF_OPT_FREQ\R_3_hydroxycyclopentan_1_one_HF_OPT_FREQ.out` |
| raw_b6ee81e5dd59 | creatinine_amine_tautomer_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -393.479033064136 | -393.34136877 | -393.38159123 |  |  |  | False | `creatinine_amine_tautomer_HF_OPT_FREQ\creatinine_amine_tautomer_HF_OPT_FREQ.out` |
| raw_c8d2663c18d0 | triazaadamantane_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -435.638854670169 | -435.40741266 | -435.44435962 |  |  |  | False | `triazaadamantane_HF_OPT_FREQ\triazaadamantane_HF_OPT_FREQ.out` |
| raw_dd2f2b0fbeb7 | limonene_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -387.695253018969 | -387.43397399 | -387.47980306 |  |  |  | False | `limonene_HF_OPT_FREQ\limonene_HF_OPT_FREQ.out` |
| raw_dd9ef0f5a210 | R-3-hydroxycyclopentan-1-one_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -343.458803769427 | -343.31701533 | -343.35464657 |  |  |  | False | `R-3-hydroxycyclopentan-1-one_HF_OPT_FREQ\R_3_hydroxycyclopentan_1_one_HF_OPT_FREQ_distorted.out` |
| raw_de91f7c91cff | theobromine_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -636.837819829033 | -636.65232313 | -636.70029364 |  |  |  | False | `theobromine_HF_OPT_FREQ\theobromine_HF_OPT_FREQ.out` |
| raw_e18e46cfe785 | 3-methylbutanoate_anion_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | -1,1 | True | True | True | True | 0 | -344.079209627226 | -343.92841943 | -343.96862000 |  |  |  | False | `3-methylbutanoate_anion_HF_OPT_FREQ\3_methylbutanoate_anion_HF_OPT_FREQ.out` |
| raw_e590c2f2f961 | acetaminophen_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 1 | -511.997510200300 | -511.81711061 | -511.86144421 |  |  |  | False | `acetaminophen_HF_OPT_FREQ\acetaminophen_HF_OPT_FREQ.out` |
| raw_f763e86089db | S-2-ethyl-2-fluoropentan-1-ol_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -447.776320384605 | -447.53578607 | -447.58291589 |  |  |  | False | `S-2-ethyl-2-fluoropentan-1-ol_HF_OPT_FREQ\S_2_ethyl_2_fluoropentan_1_ol_HF_OPT_FREQ.out` |
| raw_fb97cf8ae326 | methyl_salicylate_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -531.802106707520 | -531.63293284 | -531.67819669 |  |  |  | False | `methyl_salicylate_HF_OPT_FREQ\methyl_salicylate_HF_OPT_FREQ.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `reports\creatinine_amine_tautomer_report.md:47`: - **LUMO (30th orbital):** 0.141131 Eh (3.8404 eV)
- `reports\creatinine_amine_tautomer_report.md:48`: - **HOMO-LUMO Gap:** 0.496579 Eh (13.5126 eV)
- `reports\creatinine_amine_tautomer_report.md:50`: ## Atomic Charge Analysis
- `reports\creatinine_amine_tautomer_report.md:52`: ### Mulliken Charges
- `reports\creatinine_amine_tautomer_report.md:53`: Most significant charges:
- `reports\creatinine_amine_tautomer_report.md:59`: ### Löwdin Charges
- `reports\creatinine_amine_tautomer_report.md:60`: Most significant charges:
- `reports\creatinine_amine_tautomer_report.md:66`: ### Hirshfeld Analysis
- `reports\creatinine_amine_tautomer_report.md:67`: Most significant charges:
- `reports\creatinine_imine_tautomer_report.md:1`: # Creatinine Imine Tautomer - Computational Analysis Report
- `reports\creatinine_imine_tautomer_report.md:44`: ### HOMO-LUMO Properties
- `reports\creatinine_imine_tautomer_report.md:45`: - **HOMO (32nd orbital):** -0.403235 Eh (-10.9726 eV)
- `reports\creatinine_imine_tautomer_report.md:46`: - **LUMO (33rd orbital):** 0.079784 Eh (2.1710 eV)
- `reports\creatinine_imine_tautomer_report.md:47`: - **HOMO-LUMO Gap:** 0.483019 Eh (13.1436 eV)
- `reports\creatinine_imine_tautomer_report.md:49`: ## Atomic Charge Analysis
- `reports\creatinine_imine_tautomer_report.md:51`: ### Mulliken Charges
- `reports\creatinine_imine_tautomer_report.md:52`: Most significant charges:
- `reports\creatinine_imine_tautomer_report.md:57`: ### Löwdin Charges
- `reports\creatinine_imine_tautomer_report.md:58`: Most significant charges:
- `reports\creatinine_imine_tautomer_report.md:63`: ### Hirshfeld Analysis
- `reports\creatinine_imine_tautomer_report.md:64`: Most significant charges:
- `reports\D-glucose_report.md:1`: # D-Glucose - Computational Analysis Report
- `reports\D-glucose_report.md:54`: ### HOMO-LUMO Properties
- `reports\D-glucose_report.md:55`: - **HOMO (47th orbital):** -0.420445 Eh (-11.4409 eV)
- `reports\D-glucose_report.md:56`: - **LUMO (48th orbital):** 0.146906 Eh (3.9975 eV)
- `reports\D-glucose_report.md:57`: - **HOMO-LUMO Gap:** 0.567351 Eh (15.4384 eV)
- `reports\D-glucose_report.md:59`: ## Atomic Charge Analysis
- `reports\D-glucose_report.md:61`: ### Mulliken Charges
- `reports\D-glucose_report.md:62`: Most significant charges:
- `reports\D-glucose_report.md:67`: ### Löwdin Charges
- `reports\D-glucose_report.md:68`: Most significant charges:
- `reports\D-glucose_report.md:73`: ### Hirshfeld Analysis
- `reports\D-glucose_report.md:74`: Most significant charges:
- `reports\D-glucose_report.md:80`: D-glucose is a monosaccharide with the formula C₆H₁₂O₆. The optimized structure shows a pyranose ring (six-membered ring containing oxygen) in the chair conformation. The hydroxyl groups are positioned to maximize hydrogen bonding opportunities, which is characteristic of carbohydrates. The relatively large HOMO-LUMO gap (15.4 eV) indicates high stability, which is expected for this biologically important molecule.
- `reports\diisopropylamide_anion_report.md:1`: # Diisopropylamide Anion - Computational Analysis Report
- `reports\diisopropylamide_anion_report.md:51`: ### HOMO-LUMO Properties
- `reports\diisopropylamide_anion_report.md:52`: - **HOMO (28th orbital):** -0.054798 Eh (-1.4911 eV)
- `reports\diisopropylamide_anion_report.md:53`: - **LUMO (29th orbital):** 0.327858 Eh (8.9215 eV)
- `reports\diisopropylamide_anion_report.md:54`: - **HOMO-LUMO Gap:** 0.382656 Eh (10.4126 eV)
- `reports\diisopropylamide_anion_report.md:56`: ## Atomic Charge Analysis
- `reports\diisopropylamide_anion_report.md:58`: ### Mulliken Charges
- `reports\diisopropylamide_anion_report.md:59`: Most significant charges:
- `reports\diisopropylamide_anion_report.md:64`: ### Löwdin Charges
- `reports\diisopropylamide_anion_report.md:65`: Most significant charges:
- `reports\diisopropylamide_anion_report.md:70`: ### Hirshfeld Analysis
- `reports\diisopropylamide_anion_report.md:71`: Most significant charges:
- `reports\diisopropylamide_anion_report.md:77`: Diisopropylamide anion consists of a negatively charged nitrogen atom bonded to two isopropyl groups. The optimized structure shows the nitrogen atom with a slightly pyramidal geometry due to its negative charge, which is characteristic of amide anions. The relatively low dipole moment (1.63 D) reflects the symmetrical distribution of the two isopropyl groups around the central nitrogen atom. The high electron density on the nitrogen atom is evidenced by the strongly negative charge in all three charge analysis methods.
- `reports\diisopropylammonium_cation_report.md:1`: # Diisopropylammonium Cation - Computational Analysis Report
- `reports\diisopropylammonium_cation_report.md:53`: ### HOMO-LUMO Properties
- `reports\diisopropylammonium_cation_report.md:54`: - **HOMO (28th orbital):** -0.655960 Eh (-17.8496 eV)
- `reports\diisopropylammonium_cation_report.md:55`: - **LUMO (29th orbital):** -0.016396 Eh (-0.4462 eV)
- `reports\diisopropylammonium_cation_report.md:56`: - **HOMO-LUMO Gap:** 0.639564 Eh (17.4034 eV)
- `reports\diisopropylammonium_cation_report.md:58`: ## Atomic Charge Analysis
- `reports\diisopropylammonium_cation_report.md:60`: ### Mulliken Charges
- `reports\diisopropylammonium_cation_report.md:61`: Most significant charges:
- `reports\diisopropylammonium_cation_report.md:66`: ### Löwdin Charges
- `reports\diisopropylammonium_cation_report.md:67`: Most significant charges:
- `reports\diisopropylammonium_cation_report.md:72`: ### Hirshfeld Analysis
- `reports\diisopropylammonium_cation_report.md:73`: Most significant charges:
- `reports\diisopropylammonium_cation_report.md:79`: Diisopropylammonium cation consists of a positively charged nitrogen atom bonded to two isopropyl groups and two hydrogen atoms. The optimized structure shows a tetrahedral geometry around the nitrogen atom, which is typical for quaternary ammonium cations. The relatively low dipole moment (1.39 D) reflects the somewhat symmetrical distribution of the two isopropyl groups around the central nitrogen atom. In contrast to the diisopropylamide anion, the nitrogen atom in this cation carries a positive charge according to the Löwdin and Hirshfeld analyses, although the Mulliken analysis still assigns it a negative charge (a known limitation of Mulliken analysis for charged species).
- `reports\L-histidine_non_zwitterion_report.md:1`: # L-Histidine Non-Zwitterion - Computational Analysis Report
- `reports\L-histidine_non_zwitterion_report.md:50`: ### HOMO-LUMO Properties
- `reports\L-histidine_non_zwitterion_report.md:51`: - **HOMO (40th orbital):** -0.328964 Eh (-8.9516 eV)
- `reports\L-histidine_non_zwitterion_report.md:52`: - **LUMO (41st orbital):** 0.142346 Eh (3.8734 eV)
- `reports\L-histidine_non_zwitterion_report.md:53`: - **HOMO-LUMO Gap:** 0.47131 Eh (12.825 eV)
- `reports\L-histidine_non_zwitterion_report.md:55`: ## Atomic Charge Analysis
- `reports\L-histidine_non_zwitterion_report.md:57`: ### Mulliken Charges
- `reports\L-histidine_non_zwitterion_report.md:58`: Most significant charges:
- `reports\L-histidine_non_zwitterion_report.md:63`: ### Löwdin Charges
- `reports\L-histidine_non_zwitterion_report.md:64`: Most significant charges:
- `reports\L-histidine_non_zwitterion_report.md:69`: ### Hirshfeld Analysis
- `reports\L-histidine_non_zwitterion_report.md:70`: Most significant charges:
- `reports\L-phenylalanine_zwitterion_report.md:1`: # L-Phenylalanine Zwitterion - Computational Analysis Report
- `reports\L-phenylalanine_zwitterion_report.md:53`: ### HOMO-LUMO Properties
- `reports\L-phenylalanine_zwitterion_report.md:54`: - **HOMO (43rd orbital):** -0.3458 Eh (-9.4055 eV)
- `reports\L-phenylalanine_zwitterion_report.md:55`: - **LUMO (44th orbital):** 0.1136 Eh (3.0862 eV)
- `reports\L-phenylalanine_zwitterion_report.md:56`: - **HOMO-LUMO Gap:** 0.4594 Eh (12.49 eV)
- `reports\L-phenylalanine_zwitterion_report.md:58`: ## Atomic Charge Analysis
- `reports\L-phenylalanine_zwitterion_report.md:60`: ### Mulliken Charges
- `reports\L-phenylalanine_zwitterion_report.md:61`: Most significant charges:
- `reports\L-phenylalanine_zwitterion_report.md:66`: ### Löwdin Charges
- `reports\L-phenylalanine_zwitterion_report.md:67`: Most significant charges:
- `reports\L-phenylalanine_zwitterion_report.md:71`: ### Hirshfeld Analysis
- `reports\L-phenylalanine_zwitterion_report.md:72`: Most significant charges:
- `reports\L-phenylalanine_zwitterion_report.md:78`: L-phenylalanine zwitterion is an amino acid with a phenyl side chain. In the zwitterionic form, the amino group is protonated (NH₃⁺) and the carboxyl group is deprotonated (COO⁻). The optimized structure shows the characteristic intramolecular interaction between the positively charged amino group and the negatively charged carboxylate group. The relatively large dipole moment (5.62 D) reflects the charge separation in the zwitterionic structure. The phenyl ring maintains its planar geometry and is positioned to minimize steric interactions with the rest of the molecule.
- `reports\limonene_report.md:1`: # Limonene - Computational Analysis Report
- `reports\limonene_report.md:56`: ### HOMO-LUMO Properties
- `reports\limonene_report.md:57`: - **HOMO (37th orbital):** -0.334910 Eh (-9.1134 eV)
- `reports\limonene_report.md:58`: - **LUMO (38th orbital):** 0.169279 Eh (4.6063 eV)
- `reports\limonene_report.md:59`: - **HOMO-LUMO Gap:** 0.504189 Eh (13.7197 eV)
- `reports\limonene_report.md:61`: ## Atomic Charge Analysis
- `reports\limonene_report.md:63`: ### Mulliken Charges
- `reports\limonene_report.md:64`: Most significant charges:
- `reports\limonene_report.md:69`: ### Löwdin Charges
- `reports\limonene_report.md:70`: Most significant charges:
- `reports\limonene_report.md:74`: ### Hirshfeld Analysis
- `reports\limonene_report.md:75`: Most significant charges:
- `reports\methyl_salicylate_report.md:1`: # Methyl Salicylate - Computational Analysis Report
- `reports\methyl_salicylate_report.md:49`: ### HOMO-LUMO Properties
- `reports\methyl_salicylate_report.md:50`: - **HOMO (39th orbital):** -0.32606 Eh (-8.87 eV)
- `reports\methyl_salicylate_report.md:51`: - **LUMO (40th orbital):** 0.09400 Eh (2.56 eV)
- `reports\methyl_salicylate_report.md:52`: - **HOMO-LUMO Gap:** 0.42006 Eh (11.43 eV)
- `reports\methyl_salicylate_report.md:54`: ## Atomic Charge Analysis
- `reports\methyl_salicylate_report.md:56`: ### Mulliken Charges
- `reports\methyl_salicylate_report.md:57`: Most significant charges:
- `reports\methyl_salicylate_report.md:62`: ### Löwdin Charges
- `reports\methyl_salicylate_report.md:63`: Most significant charges:
- `reports\methyl_salicylate_report.md:68`: ### Hirshfeld Analysis
- `reports\methyl_salicylate_report.md:69`: Most significant charges:
- `reports\R-3-hydroxycyclopentan-1-one_report.md:1`: # R-3-Hydroxycyclopentan-1-one - Computational Analysis Report
- `reports\R-3-hydroxycyclopentan-1-one_report.md:45`: ### HOMO-LUMO Properties
- `reports\R-3-hydroxycyclopentan-1-one_report.md:46`: - **HOMO (26th orbital):** -0.402219 Eh (-10.9449 eV)
- `reports\R-3-hydroxycyclopentan-1-one_report.md:47`: - **LUMO (27th orbital):** 0.134244 Eh (3.6530 eV)
- `reports\R-3-hydroxycyclopentan-1-one_report.md:48`: - **HOMO-LUMO Gap:** 0.536463 Eh (14.6 eV)
- `reports\R-3-hydroxycyclopentan-1-one_report.md:50`: ## Atomic Charge Analysis
- `reports\R-3-hydroxycyclopentan-1-one_report.md:52`: ### Mulliken Charges
- `reports\R-3-hydroxycyclopentan-1-one_report.md:53`: Most significant charges:
- `reports\R-3-hydroxycyclopentan-1-one_report.md:58`: ### Löwdin Charges
- `reports\R-3-hydroxycyclopentan-1-one_report.md:59`: Most significant charges:
- `reports\R-3-hydroxycyclopentan-1-one_report.md:64`: ### Hirshfeld Analysis
- `reports\R-3-hydroxycyclopentan-1-one_report.md:65`: Most significant charges:
- `reports\R-3-hydroxycyclopentan-1-one_report.md:71`: R-3-hydroxycyclopentan-1-one is a cyclic ketone with a hydroxyl group at the 3-position. The optimized structure shows the five-membered ring in an envelope conformation, which is typical for cyclopentane derivatives. The carbonyl and hydroxyl groups are positioned to minimize steric interactions. The hydroxyl group adopts a position that allows for potential intramolecular hydrogen bonding with the carbonyl oxygen, which contributes to the overall stability of the molecule. The large HOMO-LUMO gap (14.6 eV) indicates high stability.
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:1`: # S-2-Ethyl-2-fluoropentan-1-ol - Computational Analysis Report
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:54`: ### HOMO-LUMO Properties
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:55`: - **HOMO (36th orbital):** -0.42880 Eh (-11.67 eV)
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:56`: - **LUMO (37th orbital):** 0.15866 Eh (4.32 eV)
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:57`: - **HOMO-LUMO Gap:** 0.58746 Eh (15.99 eV)
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:59`: ## Atomic Charge Analysis
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:61`: ### Mulliken Charges
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:62`: Most significant charges:
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:68`: ### Löwdin Charges
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:69`: Most significant charges:
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:75`: ### Hirshfeld Analysis
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:76`: Most significant charges:
- `reports\S-2-ethyl-2-fluoropentan-1-ol_report.md:83`: S-2-ethyl-2-fluoropentan-1-ol is a chiral alcohol with a fluorine substituent at a stereogenic center. The optimized structure shows the characteristic tetrahedral geometry around the fluorinated carbon atom. The hydroxyl group is positioned to potentially form intramolecular hydrogen bonding with the fluorine atom, which contributes to the overall dipole moment (3.40 D). The large HOMO-LUMO gap (15.99 eV) indicates high stability, which is typical for saturated alcohols.
- `reports\theobromine_report.md:1`: # Theobromine - Computational Analysis Report
- `reports\theobromine_report.md:51`: ### HOMO-LUMO Properties
- `reports\theobromine_report.md:52`: - **HOMO (46th orbital):** -0.324446 Eh (-8.8286 eV)
- `reports\theobromine_report.md:53`: - **LUMO (47th orbital):** 0.110443 Eh (3.0053 eV)
- `reports\theobromine_report.md:54`: - **HOMO-LUMO Gap:** 0.434889 Eh (11.8339 eV)
- `reports\theobromine_report.md:56`: ## Atomic Charge Analysis
- `reports\theobromine_report.md:58`: ### Mulliken Charges
- `reports\theobromine_report.md:59`: Most significant charges:
- `reports\theobromine_report.md:65`: ### Löwdin Charges
- `reports\theobromine_report.md:66`: Most significant charges:
- `reports\theobromine_report.md:71`: ### Hirshfeld Analysis
- `reports\theobromine_report.md:72`: Most significant charges:
- `reports\triazaadamantane_report.md:1`: # Triazaadamantane - Computational Analysis Report
- `reports\triazaadamantane_report.md:53`: ### HOMO-LUMO Properties
- `reports\triazaadamantane_report.md:54`: - **HOMO (35th orbital):** -0.411166 Eh (-11.1884 eV)
- `reports\triazaadamantane_report.md:55`: - **LUMO (38th orbital):** 0.165815 Eh (4.5120 eV)
- `reports\triazaadamantane_report.md:56`: - **HOMO-LUMO Gap:** 0.576981 Eh (15.7003 eV)
- `reports\triazaadamantane_report.md:58`: ## Atomic Charge Analysis
- `reports\triazaadamantane_report.md:60`: ### Mulliken Charges
- `reports\triazaadamantane_report.md:61`: Most significant charges:
- `reports\triazaadamantane_report.md:66`: ### Löwdin Charges
- `reports\triazaadamantane_report.md:67`: Most significant charges:
- `reports\triazaadamantane_report.md:71`: ### Hirshfeld Analysis
- `reports\triazaadamantane_report.md:72`: Most significant charges:
- `reports\triazaadamantane_report.md:77`: Triazaadamantane is a nitrogen-substituted adamantane derivative with a cage-like structure. The optimized geometry shows the characteristic rigid adamantane framework with three nitrogen atoms replacing carbon at bridgehead positions. The symmetrical distribution of nitrogen atoms results in a relatively low dipole moment. The large HOMO-LUMO gap (15.7 eV) indicates high stability and low reactivity, which is typical for cage structures with high symmetry.
