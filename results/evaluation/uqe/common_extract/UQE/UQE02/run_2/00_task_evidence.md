# Deterministic artifact evidence: UQE02

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 22. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 22/22 |
| SCF convergence marker | 22/22 |
| geometry optimization convergence | 21/22 |
| frequency block | 21/22 |
| final energy | 22/22 |
| enthalpy | 21/22 |
| Gibbs free energy | 21/22 |
| MO table | 22/22 |
| Mulliken charges | 22/22 |
| Loewdin charges | 22/22 |
| Hirshfeld charges | 22/22 |
| TDDFT excited states | 0/22 |
| fosc(P2) table | 0/22 |

## Input methods observed

- `! OPT FREQ HF def2-SVP`: 22 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_014258194f6f | aspirin_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -644.470593024050 | -644.28922096 | -644.33801566 |  |  |  | False | `aspirin_HF_OPT_FREQ\aspirin.out` |
| raw_014b66ece285 | diisopropylamide_anion_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -289.513691889420 | -289.30440950 | -289.34669182 |  |  |  | False | `diisopropylamide_anion_HF_OPT_FREQ\diisopropylamide_anion.out` |
| raw_02e479b73eb1 | L-phenylalanine_zwitterion_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -551.007392801339 | -550.79189368 | -550.83896785 |  |  |  | False | `L-phenylalanine_zwitterion_HF_OPT_FREQ\L-phenylalanine_zwitterion.out` |
| raw_08dc0004f81d | creatinine_imine_tautomer_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -467.132047185757 | -467.01254271 | -467.05326535 |  |  |  | False | `creatinine_imine_tautomer_HF_OPT_FREQ\creatinine_imine_tautomer.out` |
| raw_173528888cfc | L-histidine_non_zwitterion_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -545.123813495665 | -544.93914108 | -544.98475481 |  |  |  | False | `L-histidine_non_zwitterion_HF_OPT_FREQ\L-histidine_non_zwitterion.out` |
| raw_1ea08dd8e634 | methyl_salicylate_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -531.802106707520 | -531.63293284 | -531.67819669 |  |  |  | False | `methyl_salicylate_HF_OPT_FREQ\methyl_salicylate.out` |
| raw_30fcb61fc655 | triazaadamantane_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -435.638854670169 | -435.40741266 | -435.44435962 |  |  |  | False | `triazaadamantane_HF_OPT_FREQ\triazaadamantane.out` |
| raw_3b12481ce9a4 | caffeine_distorted_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -675.837324561519 | -675.62068889 | -675.67183224 |  |  |  | False | `caffeine_distorted_HF_OPT_FREQ\caffeine_distorted.out` |
| raw_5070ee93428d | cis-1_2-cyclohexanediol_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -383.639972864830 | -383.43950170 | -383.47898392 |  |  |  | False | `cis-1_2-cyclohexanediol_HF_OPT_FREQ\cis-1_2-cyclohexanediol.out` |
| raw_6f3e6ba9ff35 | acetaminophen_distorted_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -511.997539664471 | -511.81612652 | -511.86226548 |  |  |  | False | `acetaminophen_distorted_HF_OPT_FREQ\acetaminophen_distorted.out` |
| raw_6fd2e4bedf5d | 2-chloronitrobenzene_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -892.594907507518 | -892.48528529 | -892.52673411 |  |  |  | False | `2-chloronitrobenzene_HF_OPT_FREQ\2-chloronitrobenzene.out` |
| raw_9c7d4ebc6296 | limonene_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -387.695253018966 | -387.43397399 | -387.47980306 |  |  |  | False | `limonene_HF_OPT_FREQ\limonene.out` |
| raw_a1ae77827d6c | 3-methylbutanoate_anion_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -344.079209621379 | -343.92841826 | -343.96861915 |  |  |  | False | `3-methylbutanoate_anion_HF_OPT_FREQ\3-methylbutanoate_anion.out` |
| raw_a8c461607f3f | creatinine_amine_tautomer_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -393.479033064136 | -393.34136877 | -393.38159123 |  |  |  | False | `creatinine_amine_tautomer_HF_OPT_FREQ\creatinine_amine_tautomer.out` |
| raw_abeb5cdb2ba6 | R-3-hydroxycyclopentan-1-one_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -343.458803448588 | -343.31701108 | -343.35464398 |  |  |  | False | `R-3-hydroxycyclopentan-1-one_HF_OPT_FREQ\R-3-hydroxycyclopentan-1-one.out` |
| raw_aea288f8e1d1 | S-2-ethyl-2-fluoropentan-1-ol_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -447.776320384605 | -447.53578607 | -447.58291589 |  |  |  | False | `S-2-ethyl-2-fluoropentan-1-ol_HF_OPT_FREQ\S-2-ethyl-2-fluoropentan-1-ol.out` |
| raw_b4c42ada5223 | 2_2-biphenol_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -609.512788467730 | -609.29799050 | -609.34492166 |  |  |  | False | `2_2-biphenol_HF_OPT_FREQ\2_2-biphenol.out` |
| raw_b641cee71e4d | D-glucose_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -682.821059951580 | -682.59442061 | -682.64419762 |  |  |  | False | `D-glucose_HF_OPT_FREQ\D-glucose.out` |
| raw_b96b53307d81 | theobromine_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -636.837819829033 | -636.65232313 | -636.70029364 |  |  |  | False | `theobromine_HF_OPT_FREQ\theobromine.out` |
| raw_c505f74a4386 | diisopropylammonium_cation_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 1,1 | True | True | False | False | 0 | -290.570167578025 |  |  |  |  |  | False | `diisopropylammonium_cation_HF_OPT_FREQ\diisopropylammonium_cation.out` |
| raw_f12dbb7f2395 | acetaminophen_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 1 | -511.997510200300 | -511.81711061 | -511.86144421 |  |  |  | False | `acetaminophen_HF_OPT_FREQ\acetaminophen.out` |
| raw_f79f96c13529 | caffeine_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -675.836934911833 | -675.62126917 | -675.67084168 |  |  |  | False | `caffeine_HF_OPT_FREQ\caffeine.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `reports\creatinine_amine_tautomer_report.md:6`: - **Charge**: 0
- `reports\creatinine_amine_tautomer_report.md:7`: - **Multiplicity**: 1
- `reports\creatinine_amine_tautomer_report.md:49`: - **HOMO** (Orbital 29): -0.355448 Eh (-9.6722 eV)
- `reports\creatinine_amine_tautomer_report.md:50`: - **LUMO** (Orbital 30): 0.141131 Eh (3.8404 eV)
- `reports\creatinine_amine_tautomer_report.md:51`: - **HOMO-1** (Orbital 28): -0.390585 Eh (-10.6284 eV)
- `reports\creatinine_amine_tautomer_report.md:52`: - **LUMO+1** (Orbital 31): 0.160727 Eh (4.3736 eV)
- `reports\creatinine_amine_tautomer_report.md:53`: - **HOMO-LUMO Gap**: 0.496579 Eh (13.5126 eV)
- `reports\creatinine_amine_tautomer_report.md:55`: ### Atomic Charge Analysis
- `reports\creatinine_amine_tautomer_report.md:57`: #### Mulliken Charges
- `reports\creatinine_amine_tautomer_report.md:76`: #### Löwdin Charges
- `reports\creatinine_amine_tautomer_report.md:95`: #### Hirshfeld Charges
- `reports\creatinine_imine_tautomer_report.md:1`: # Computational Chemistry Report: Creatinine Imine Tautomer
- `reports\creatinine_imine_tautomer_report.md:6`: - **Charge**: 0
- `reports\creatinine_imine_tautomer_report.md:7`: - **Multiplicity**: 1
- `reports\creatinine_imine_tautomer_report.md:48`: - **HOMO** (Orbital 32): -0.403235 Eh (-10.9726 eV)
- `reports\creatinine_imine_tautomer_report.md:49`: - **LUMO** (Orbital 33): 0.079784 Eh (2.1710 eV)
- `reports\creatinine_imine_tautomer_report.md:50`: - **HOMO-1** (Orbital 31): -0.439766 Eh (-11.9667 eV)
- `reports\creatinine_imine_tautomer_report.md:51`: - **HOMO-2** (Orbital 30): -0.441538 Eh (-12.0149 eV)
- `reports\creatinine_imine_tautomer_report.md:52`: - **LUMO+1** (Orbital 34): 0.156924 Eh (4.2701 eV)
- `reports\creatinine_imine_tautomer_report.md:53`: - **LUMO+2** (Orbital 35): 0.191701 Eh (5.2165 eV)
- `reports\creatinine_imine_tautomer_report.md:54`: - **HOMO-LUMO Gap**: 0.483019 Eh (13.1436 eV)
- `reports\creatinine_imine_tautomer_report.md:56`: ### Atomic Charge Analysis
- `reports\creatinine_imine_tautomer_report.md:58`: #### Mulliken Charges
- `reports\creatinine_imine_tautomer_report.md:76`: #### Löwdin Charges
- `reports\creatinine_imine_tautomer_report.md:94`: #### Hirshfeld Charges
- `reports\d-glucose_report.md:1`: # Computational Chemistry Report: D-glucose
- `reports\d-glucose_report.md:6`: - **Charge**: 0
- `reports\d-glucose_report.md:7`: - **Multiplicity**: 1
- `reports\d-glucose_report.md:58`: - **HOMO** (Orbital 47): -0.420445 Eh (-11.4409 eV)
- `reports\d-glucose_report.md:59`: - **LUMO** (Orbital 48): 0.146906 Eh (3.9975 eV)
- `reports\d-glucose_report.md:60`: - **HOMO-1** (Orbital 46): -0.436450 Eh (-11.8764 eV)
- `reports\d-glucose_report.md:61`: - **LUMO+1** (Orbital 49): 0.170533 Eh (4.6404 eV)
- `reports\d-glucose_report.md:62`: - **HOMO-LUMO Gap**: 0.567351 Eh (15.4384 eV)
- `reports\d-glucose_report.md:64`: ### Atomic Charge Analysis
- `reports\d-glucose_report.md:66`: #### Mulliken Charges
- `reports\d-glucose_report.md:94`: #### Löwdin Charges
- `reports\d-glucose_report.md:122`: #### Hirshfeld Charges
- `reports\diisopropylamide_anion_report.md:1`: # Computational Chemistry Report: Diisopropylamide Anion
- `reports\diisopropylamide_anion_report.md:6`: - **Charge**: -1
- `reports\diisopropylamide_anion_report.md:7`: - **Multiplicity**: 1
- `reports\diisopropylamide_anion_report.md:16`: Note: The calculation did not fully converge in geometry optimization.
- `reports\diisopropylamide_anion_report.md:55`: - **HOMO** (Orbital 28): -0.054795 Eh (-1.4909 eV)
- `reports\diisopropylamide_anion_report.md:56`: - **LUMO** (Orbital 29): 0.327846 Eh (8.9208 eV)
- `reports\diisopropylamide_anion_report.md:57`: - **HOMO-1** (Orbital 27): -0.125979 Eh (-3.4280 eV)
- `reports\diisopropylamide_anion_report.md:58`: - **LUMO+1** (Orbital 30): 0.343346 Eh (9.3430 eV)
- `reports\diisopropylamide_anion_report.md:59`: - **HOMO-LUMO Gap**: 0.382641 Eh (10.4117 eV)
- `reports\diisopropylamide_anion_report.md:61`: ### Atomic Charge Analysis
- `reports\diisopropylamide_anion_report.md:63`: #### Mulliken Charges
- `reports\diisopropylamide_anion_report.md:88`: #### Löwdin Charges
- `reports\diisopropylamide_anion_report.md:113`: #### Hirshfeld Charges
- `reports\diisopropylammonium_cation_report.md:1`: # Computational Chemistry Report: Diisopropylammonium Cation
- `reports\diisopropylammonium_cation_report.md:6`: - **Charge**: +1
- `reports\diisopropylammonium_cation_report.md:7`: - **Multiplicity**: 1
- `reports\diisopropylammonium_cation_report.md:57`: - **HOMO** (Orbital 28): -0.607889 Eh (-16.54 eV)
- `reports\diisopropylammonium_cation_report.md:58`: - **LUMO** (Orbital 29): -0.249193 Eh (-6.78 eV)
- `reports\diisopropylammonium_cation_report.md:59`: - **HOMO-1** (Orbital 27): -0.621435 Eh (-16.91 eV)
- `reports\diisopropylammonium_cation_report.md:60`: - **LUMO+1** (Orbital 30): -0.022433 Eh (-0.61 eV)
- `reports\diisopropylammonium_cation_report.md:61`: - **LUMO+2** (Orbital 31): 0.031562 Eh (0.86 eV)
- `reports\diisopropylammonium_cation_report.md:62`: - **HOMO-LUMO Gap**: 0.358696 Eh (9.76 eV)
- `reports\diisopropylammonium_cation_report.md:64`: ### Atomic Charge Analysis
- `reports\diisopropylammonium_cation_report.md:66`: #### Mulliken Charges
- `reports\diisopropylammonium_cation_report.md:93`: #### Löwdin Charges
- `reports\diisopropylammonium_cation_report.md:120`: #### Hirshfeld Charges
- `reports\l-histidine_non_zwitterion_report.md:1`: # Computational Chemistry Report: L-histidine Non-zwitterion
- `reports\l-histidine_non_zwitterion_report.md:6`: - **Charge**: 0
- `reports\l-histidine_non_zwitterion_report.md:7`: - **Multiplicity**: 1
- `reports\l-histidine_non_zwitterion_report.md:54`: - **HOMO** (Orbital 40): -0.328964 Eh (-8.9516 eV)
- `reports\l-histidine_non_zwitterion_report.md:55`: - **LUMO** (Orbital 41): 0.142346 Eh (3.8734 eV)
- `reports\l-histidine_non_zwitterion_report.md:56`: - **HOMO-1** (Orbital 39): -0.410409 Eh (-11.1678 eV)
- `reports\l-histidine_non_zwitterion_report.md:57`: - **LUMO+1** (Orbital 42): 0.164492 Eh (4.4761 eV)
- `reports\l-histidine_non_zwitterion_report.md:58`: - **LUMO+2** (Orbital 43): 0.169797 Eh (4.6204 eV)
- `reports\l-histidine_non_zwitterion_report.md:59`: - **HOMO-LUMO Gap**: 0.471310 Eh (12.8250 eV)
- `reports\l-histidine_non_zwitterion_report.md:61`: ### Atomic Charge Analysis
- `reports\l-histidine_non_zwitterion_report.md:63`: #### Mulliken Charges
- `reports\l-histidine_non_zwitterion_report.md:87`: #### Löwdin Charges
- `reports\l-histidine_non_zwitterion_report.md:111`: #### Hirshfeld Charges
- `reports\l-phenylalanine_zwitterion_report.md:1`: # Computational Chemistry Report: L-phenylalanine Zwitterion
- `reports\l-phenylalanine_zwitterion_report.md:6`: - **Charge**: 0
- `reports\l-phenylalanine_zwitterion_report.md:7`: - **Multiplicity**: 1
- `reports\l-phenylalanine_zwitterion_report.md:57`: - **HOMO** (Orbital 43): -0.345647 Eh (-9.4055 eV)
- `reports\l-phenylalanine_zwitterion_report.md:58`: - **LUMO** (Orbital 44): 0.113418 Eh (3.0862 eV)
- `reports\l-phenylalanine_zwitterion_report.md:59`: - **HOMO-1** (Orbital 42): -0.353149 Eh (-9.6097 eV)
- `reports\l-phenylalanine_zwitterion_report.md:60`: - **LUMO+1** (Orbital 45): 0.119519 Eh (3.2523 eV)
- `reports\l-phenylalanine_zwitterion_report.md:61`: - **HOMO-LUMO Gap**: 0.459065 Eh (12.4917 eV)
- `reports\l-phenylalanine_zwitterion_report.md:63`: ### Atomic Charge Analysis
- `reports\l-phenylalanine_zwitterion_report.md:65`: #### Mulliken Charges
- `reports\l-phenylalanine_zwitterion_report.md:92`: #### Löwdin Charges
- `reports\l-phenylalanine_zwitterion_report.md:119`: #### Hirshfeld Charges
- `reports\limonene_report.md:1`: # Computational Chemistry Report: Limonene
- `reports\limonene_report.md:6`: - **Charge**: 0
- `reports\limonene_report.md:7`: - **Multiplicity**: 1
- `reports\limonene_report.md:60`: - **HOMO** (Orbital 37): -0.334910 Eh (-9.1134 eV)
- `reports\limonene_report.md:61`: - **LUMO** (Orbital 38): 0.169279 Eh (4.6063 eV)
- `reports\limonene_report.md:62`: - **HOMO-1** (Orbital 36): -0.348207 Eh (-9.4752 eV)
- `reports\limonene_report.md:63`: - **LUMO+1** (Orbital 39): 0.178749 Eh (4.8640 eV)
- `reports\limonene_report.md:64`: - **HOMO-LUMO Gap**: 0.504189 Eh (13.7197 eV)
- `reports\limonene_report.md:66`: ### Atomic Charge Analysis
- `reports\limonene_report.md:68`: #### Mulliken Charges
- `reports\limonene_report.md:98`: #### Löwdin Charges
- `reports\limonene_report.md:128`: #### Hirshfeld Charges
- `reports\methyl_salicylate_report.md:1`: # Computational Chemistry Report: Methyl Salicylate
- `reports\methyl_salicylate_report.md:6`: - **Charge**: 0
- `reports\methyl_salicylate_report.md:7`: - **Multiplicity**: 1
- `reports\methyl_salicylate_report.md:53`: - **HOMO** (Orbital 39): -0.326060 Eh (-8.8725 eV)
- `reports\methyl_salicylate_report.md:54`: - **LUMO** (Orbital 40): 0.094002 Eh (2.5579 eV)
- `reports\methyl_salicylate_report.md:55`: - **HOMO-1** (Orbital 38): -0.355991 Eh (-9.6870 eV)
- `reports\methyl_salicylate_report.md:56`: - **LUMO+1** (Orbital 41): 0.141558 Eh (3.8520 eV)
- `reports\methyl_salicylate_report.md:57`: - **HOMO-LUMO Gap**: 0.420062 Eh (11.4304 eV)
- `reports\methyl_salicylate_report.md:59`: ### Atomic Charge Analysis
- `reports\methyl_salicylate_report.md:61`: #### Mulliken Charges
- `reports\methyl_salicylate_report.md:84`: #### Löwdin Charges
- `reports\methyl_salicylate_report.md:107`: #### Hirshfeld Charges
- `reports\r-3-hydroxycyclopentan-1-one_report.md:1`: # Computational Chemistry Report: R-3-hydroxycyclopentan-1-one
- `reports\r-3-hydroxycyclopentan-1-one_report.md:6`: - **Charge**: 0
- `reports\r-3-hydroxycyclopentan-1-one_report.md:7`: - **Multiplicity**: 1
- `reports\r-3-hydroxycyclopentan-1-one_report.md:49`: - **HOMO** (Orbital 26): -0.402237 Eh (-10.9454 eV)
- `reports\r-3-hydroxycyclopentan-1-one_report.md:50`: - **LUMO** (Orbital 27): 0.134185 Eh (3.6514 eV)
- `reports\r-3-hydroxycyclopentan-1-one_report.md:51`: - **HOMO-1** (Orbital 25): -0.445156 Eh (-12.1133 eV)
- `reports\r-3-hydroxycyclopentan-1-one_report.md:52`: - **LUMO+1** (Orbital 28): 0.155231 Eh (4.2240 eV)
- `reports\r-3-hydroxycyclopentan-1-one_report.md:53`: - **HOMO-LUMO Gap**: 0.536422 Eh (14.5968 eV)
- `reports\r-3-hydroxycyclopentan-1-one_report.md:55`: ### Atomic Charge Analysis
- `reports\r-3-hydroxycyclopentan-1-one_report.md:57`: #### Mulliken Charges
- `reports\r-3-hydroxycyclopentan-1-one_report.md:76`: #### Löwdin Charges
- `reports\r-3-hydroxycyclopentan-1-one_report.md:95`: #### Hirshfeld Charges
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:1`: # Computational Chemistry Report: S-2-ethyl-2-fluoropentan-1-ol
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:6`: - **Charge**: 0
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:7`: - **Multiplicity**: 1
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:58`: - **HOMO** (Orbital 36): -0.428796 Eh (-11.6681 eV)
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:59`: - **LUMO** (Orbital 37): 0.158657 Eh (4.3173 eV)
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:60`: - **HOMO-1** (Orbital 35): -0.455372 Eh (-12.3913 eV)
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:61`: - **LUMO+1** (Orbital 38): 0.183378 Eh (4.9900 eV)
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:62`: - **HOMO-LUMO Gap**: 0.587453 Eh (16.0 eV)
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:64`: ### Atomic Charge Analysis
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:66`: #### Mulliken Charges
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:95`: #### Löwdin Charges
- `reports\s-2-ethyl-2-fluoropentan-1-ol_report.md:124`: #### Hirshfeld Charges
- `reports\theobromine_report.md:1`: # Computational Chemistry Report: Theobromine
- `reports\theobromine_report.md:6`: - **Charge**: 0
- `reports\theobromine_report.md:7`: - **Multiplicity**: 1
- `reports\theobromine_report.md:55`: - **HOMO** (Orbital 46): -0.324454 Eh (-8.8288 eV)
- `reports\theobromine_report.md:56`: - **LUMO** (Orbital 47): 0.110438 Eh (3.0052 eV)
- `reports\theobromine_report.md:57`: - **HOMO-1** (Orbital 45): -0.405473 Eh (-11.0335 eV)
- `reports\theobromine_report.md:58`: - **LUMO+1** (Orbital 48): 0.167660 Eh (4.5623 eV)
- `reports\theobromine_report.md:59`: - **HOMO-LUMO Gap**: 0.434892 Eh (11.8340 eV)
- `reports\theobromine_report.md:61`: ### Atomic Charge Analysis
- `reports\theobromine_report.md:63`: #### Mulliken Charges
- `reports\theobromine_report.md:88`: #### Löwdin Charges
- `reports\theobromine_report.md:113`: #### Hirshfeld Charges
- `reports\triazaadamantane_report.md:1`: # Computational Chemistry Report: Triazaadamantane
- `reports\triazaadamantane_report.md:6`: - **Charge**: 0
- `reports\triazaadamantane_report.md:7`: - **Multiplicity**: 1
- `reports\triazaadamantane_report.md:57`: - **HOMO** (Orbital 37): -0.339647 Eh (-9.2423 eV)
- `reports\triazaadamantane_report.md:58`: - **LUMO** (Orbital 38): 0.165815 Eh (4.5120 eV)
- `reports\triazaadamantane_report.md:59`: - **HOMO-1** (Orbital 36): -0.339649 Eh (-9.2423 eV)
- `reports\triazaadamantane_report.md:60`: - **LUMO+1** (Orbital 39): 0.204946 Eh (5.5769 eV)
- `reports\triazaadamantane_report.md:61`: - **HOMO-LUMO Gap**: 0.505462 Eh (13.7543 eV)
- `reports\triazaadamantane_report.md:63`: ### Atomic Charge Analysis
- `reports\triazaadamantane_report.md:65`: #### Mulliken Charges
- `reports\triazaadamantane_report.md:93`: #### Löwdin Charges
- `reports\triazaadamantane_report.md:121`: #### Hirshfeld Charges
