# Deterministic artifact evidence: UQE04

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 18. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 18/18 |
| SCF convergence marker | 18/18 |
| geometry optimization convergence | 16/18 |
| frequency block | 16/18 |
| final energy | 18/18 |
| enthalpy | 16/18 |
| Gibbs free energy | 16/18 |
| MO table | 18/18 |
| Mulliken charges | 16/18 |
| Loewdin charges | 16/18 |
| Hirshfeld charges | 16/18 |
| TDDFT excited states | 0/18 |
| fosc(P2) table | 0/18 |

## Input methods observed

- `!OPT FREQ`: 16 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_09fbb197cc0c | sulfur_tetrafluoride_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -794.691036631600 | -794.67226778 | -794.70511723 |  |  |  | False | `sulfur_tetrafluoride_opt_freq\sulfur_tetrafluoride_xtb.out` |
| raw_1a84cbc4d844 | sulfur_hexafluoride_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -993.377705762796 | -993.34711305 | -993.37935429 |  |  |  | False | `sulfur_hexafluoride_opt_freq\sulfur_hexafluoride_xtb.out` |
| raw_23518a4d87e1 | xenon_tetrafluoride_opt_freq | `` | , | True | True | False | False | 0 | -328.298393674838 |  |  |  |  |  | False | `xenon_tetrafluoride_opt_freq\xenon_tetrafluoride_xtb_atom54.out` |
| raw_342a3aaff74a | cyclohexyldimethylphosphine_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -653.261169066639 | -652.99926939 | -653.04539173 |  |  |  | False | `cyclohexyldimethylphosphine_opt_freq\cyclohexyldimethylphosphine_xtb.out` |
| raw_46e24549c5a5 | xenon_tetrafluoride_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -725.324023381651 | -725.30868490 | -725.34551986 |  |  |  | False | `xenon_tetrafluoride_opt_freq\xenon_tetrafluoride_xtb.out` |
| raw_4cddbca2d69f | nitrogen_trifluoride_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -352.248472079847 | -352.23124409 | -352.26032016 |  |  |  | False | `nitrogen_trifluoride_opt_freq\nitrogen_trifluoride_xtb.out` |
| raw_69f1a6ae0729 | t-butylisothiocyanate_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -646.253049555295 | -646.10279012 | -646.14428001 |  |  |  | False | `t-butylisothiocyanate_opt_freq\t-butylisothiocyanate_xtb.out` |
| raw_74b98eefaee9 | hexafluorophosphate_opt_freq | `!OPT FREQ` | -1,1 | True | True | True | True | 0 | -937.028371226691 | -937.00012568 | -937.03334663 |  |  |  | False | `hexafluorophosphate_opt_freq\hexafluorophosphate.out` |
| raw_78587778da0b | tetrafluoroborate_opt_freq | `!OPT FREQ` | -1,1 | True | True | True | True | 0 | -422.394976057178 | -422.37433759 | -422.40459710 |  |  |  | False | `tetrafluoroborate_opt_freq\tetrafluoroborate.out` |
| raw_85cbf07940fc | trifluoromethane_sulfonate_opt_freq | `!OPT FREQ` | -1,1 | True | True | True | True | 0 | -957.696333057539 | -957.65769681 | -957.69665746 |  |  |  | False | `trifluoromethane_sulfonate_opt_freq\trifluoromethane_sulfonate.out` |
| raw_8eae4f77988b | chlorine_trifluoride_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -757.093698869430 | -757.08072857 | -757.11225987 |  |  |  | False | `chlorine_trifluoride_opt_freq\chlorine_trifluoride_xtb.out` |
| raw_9eb4a24eb64f | perchlorate_opt_freq | `!OPT FREQ` | -1,1 | True | True | True | True | 0 | -758.174890653334 | -758.15285003 | -758.18247636 |  |  |  | False | `perchlorate_opt_freq\perchlorate.out` |
| raw_b616c19ddaaa | dicyanoaurate_opt_freq | `` | , | True | True | False | False | 0 | -134.784322034068 |  |  |  |  |  | False | `dicyanoaurate_opt_freq\dicyanoaurate_atom79.out` |
| raw_bea1805af506 | fluorophosphoric_acid_singly_deprotonated_form_opt_freq | `!OPT FREQ` | -1,1 | True | True | True | True | 0 | -665.130981706402 | -665.09703501 | -665.13071966 |  |  |  | False | `fluorophosphoric_acid_singly_deprotonated_form_opt_freq\fluorophosphoric_acid_singly_deprotonated_form.out` |
| raw_c8156b71312d | permanganic_acid_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -1448.861018303493 | -1448.82878258 | -1448.86351242 |  |  |  | False | `permanganic_acid_opt_freq\permanganic_acid_xtb.out` |
| raw_de5635603fed | chromium_hexacarbonyl_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -1718.971196833927 | -1718.90304045 | -1718.95645717 |  |  |  | False | `chromium_hexacarbonyl_opt_freq\chromium_hexacarbonyl_xtb.out` |
| raw_ef0d719c12c0 | chromic_acid_opt_freq | `!OPT FREQ` | 0,1 | True | True | True | True | 0 | -1343.258210590147 | -1343.21358070 | -1343.24933862 |  |  |  | False | `chromic_acid_opt_freq\chromic_acid_xtb.out` |
| raw_ffc7478572aa | dicyanoaurate_opt_freq | `!OPT FREQ` | -1,1 | True | True | True | True | 0 | -319.375728800591 | -319.35203771 | -319.38743387 |  |  |  | False | `dicyanoaurate_opt_freq\dicyanoaurate.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `fluorophosphoric_acid_singly_deprotonated_form_opt_freq\optimization_report.txt:88`: Index Element       Charge
- `fluorophosphoric_acid_singly_deprotonated_form_opt_freq\optimization_report.txt:98`: Optimization did not converge for: slurm-226549.out
- `reports\chlorine_trifluoride_report.md:7`: - Charge: 0
- `reports\chlorine_trifluoride_report.md:8`: - Multiplicity: 1
- `reports\chlorine_trifluoride_report.md:27`: - HOMO Energy: -0.536689 Eh
- `reports\chlorine_trifluoride_report.md:28`: - LUMO Energy: 0.046346 Eh
- `reports\chlorine_trifluoride_report.md:29`: - HOMO-LUMO Gap: 0.583035 Eh
- `reports\chlorine_trifluoride_report.md:31`: ## Atomic Charge Analysis
- `reports\chlorine_trifluoride_report.md:32`: ### Mulliken Charges
- `reports\chlorine_trifluoride_report.md:37`: ### Löwdin Charges
- `reports\chlorine_trifluoride_report.md:42`: ### Hirshfeld Charges
- `reports\chromic_acid_report.md:7`: - Charge: 0
- `reports\chromic_acid_report.md:8`: - Multiplicity: 1
- `reports\chromic_acid_report.md:31`: - HOMO Energy: -0.505029 Eh
- `reports\chromic_acid_report.md:32`: - LUMO Energy: 0.016221 Eh
- `reports\chromic_acid_report.md:33`: - HOMO-LUMO Gap: 0.521250 Eh
- `reports\chromic_acid_report.md:35`: ## Atomic Charge Analysis
- `reports\chromic_acid_report.md:36`: ### Mulliken Charges
- `reports\chromic_acid_report.md:45`: ### Löwdin Charges
- `reports\chromic_acid_report.md:54`: ### Hirshfeld Charges
- `reports\chromium_hexacarbonyl_report.md:7`: - Charge: 0
- `reports\chromium_hexacarbonyl_report.md:8`: - Multiplicity: 1
- `reports\chromium_hexacarbonyl_report.md:36`: - HOMO Energy: -0.321543 Eh
- `reports\chromium_hexacarbonyl_report.md:37`: - LUMO Energy: 0.075096 Eh
- `reports\chromium_hexacarbonyl_report.md:38`: - HOMO-LUMO Gap: 0.396639 Eh
- `reports\chromium_hexacarbonyl_report.md:40`: ## Atomic Charge Analysis
- `reports\chromium_hexacarbonyl_report.md:41`: ### Mulliken Charges
- `reports\chromium_hexacarbonyl_report.md:46`: ### Löwdin Charges
- `reports\chromium_hexacarbonyl_report.md:51`: ### Hirshfeld Charges
- `reports\cyclohexyldimethylphosphine_report.md:7`: - Charge: 0
- `reports\cyclohexyldimethylphosphine_report.md:8`: - Multiplicity: 1
- `reports\cyclohexyldimethylphosphine_report.md:49`: - HOMO Energy: -0.318302 Eh
- `reports\cyclohexyldimethylphosphine_report.md:50`: - LUMO Energy: 0.168969 Eh
- `reports\cyclohexyldimethylphosphine_report.md:51`: - HOMO-LUMO Gap: 0.487271 Eh
- `reports\cyclohexyldimethylphosphine_report.md:53`: ## Atomic Charge Analysis
- `reports\cyclohexyldimethylphosphine_report.md:54`: ### Mulliken Charges
- `reports\cyclohexyldimethylphosphine_report.md:61`: ### Löwdin Charges
- `reports\cyclohexyldimethylphosphine_report.md:68`: ### Hirshfeld Charges
- `reports\dicyanoaurate_report.md:7`: - Charge: -1
- `reports\dicyanoaurate_report.md:8`: - Multiplicity: 1
- `reports\dicyanoaurate_report.md:28`: - HOMO Energy: -0.238058 Eh
- `reports\dicyanoaurate_report.md:29`: - LUMO Energy: 0.220233 Eh
- `reports\dicyanoaurate_report.md:30`: - HOMO-LUMO Gap: 0.458291 Eh
- `reports\dicyanoaurate_report.md:32`: ## Atomic Charge Analysis
- `reports\dicyanoaurate_report.md:33`: ### Mulliken Charges
- `reports\dicyanoaurate_report.md:38`: ### Löwdin Charges
- `reports\dicyanoaurate_report.md:43`: ### Hirshfeld Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:7`: - Charge: -1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:8`: - Multiplicity: 1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:30`: - HOMO Energy: -0.232311 Eh
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:31`: - LUMO Energy: 0.354239 Eh
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:32`: - HOMO-LUMO Gap: 0.586550 Eh
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:34`: ## Atomic Charge Analysis
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:35`: ### Mulliken Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:43`: ### Löwdin Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:51`: ### Hirshfeld Charges
- `reports\hexafluorophosphate_report.md:7`: - Charge: -1
- `reports\hexafluorophosphate_report.md:8`: - Multiplicity: 1
- `reports\hexafluorophosphate_report.md:30`: - HOMO Energy: -0.406531 Eh (-11.0623 eV)
- `reports\hexafluorophosphate_report.md:31`: - LUMO Energy: 0.518701 Eh (14.1146 eV)
- `reports\hexafluorophosphate_report.md:32`: - HOMO-LUMO Gap: 0.925232 Eh (25.1769 eV)
- `reports\hexafluorophosphate_report.md:34`: ## Atomic Charge Analysis
- `reports\hexafluorophosphate_report.md:35`: ### Mulliken Charges
- `reports\hexafluorophosphate_report.md:39`: ### Löwdin Charges
- `reports\hexafluorophosphate_report.md:43`: ### Hirshfeld Charges
- `reports\nitrogen_trifluoride_report.md:7`: - Charge: 0
- `reports\nitrogen_trifluoride_report.md:8`: - Multiplicity: 1
- `reports\nitrogen_trifluoride_report.md:27`: - HOMO Energy: -0.539314 Eh (-14.6755 eV)
- `reports\nitrogen_trifluoride_report.md:28`: - LUMO Energy: 0.303431 Eh (8.2568 eV)
- `reports\nitrogen_trifluoride_report.md:29`: - HOMO-LUMO Gap: 0.842745 Eh (22.9323 eV)
- `reports\nitrogen_trifluoride_report.md:31`: ## Atomic Charge Analysis
- `reports\nitrogen_trifluoride_report.md:32`: ### Mulliken Charges
- `reports\nitrogen_trifluoride_report.md:36`: ### Löwdin Charges
- `reports\nitrogen_trifluoride_report.md:40`: ### Hirshfeld Charges
- `reports\perchlorate_report.md:7`: - Charge: -1
- `reports\perchlorate_report.md:8`: - Multiplicity: 1
- `reports\perchlorate_report.md:28`: - HOMO Energy: -0.265836 Eh
- `reports\perchlorate_report.md:29`: - LUMO Energy: 0.517980 Eh
- `reports\perchlorate_report.md:30`: - HOMO-LUMO Gap: 0.783816 Eh
- `reports\perchlorate_report.md:32`: ## Atomic Charge Analysis
- `reports\perchlorate_report.md:33`: ### Mulliken Charges
- `reports\perchlorate_report.md:37`: ### Löwdin Charges
- `reports\perchlorate_report.md:41`: ### Hirshfeld Charges
- `reports\permanganic_acid_report.md:7`: - Charge: 0
- `reports\permanganic_acid_report.md:8`: - Multiplicity: 1
- `reports\permanganic_acid_report.md:29`: - HOMO Energy: -0.513796 Eh
- `reports\permanganic_acid_report.md:30`: - LUMO Energy: -0.058468 Eh
- `reports\permanganic_acid_report.md:31`: - HOMO-LUMO Gap: 0.455328 Eh
- `reports\permanganic_acid_report.md:33`: ## Atomic Charge Analysis
- `reports\permanganic_acid_report.md:34`: ### Mulliken Charges
- `reports\permanganic_acid_report.md:42`: ### Löwdin Charges
- `reports\permanganic_acid_report.md:50`: ### Hirshfeld Charges
- `reports\sulfur_hexafluoride_report.md:7`: - Charge: 0
- `reports\sulfur_hexafluoride_report.md:8`: - Multiplicity: 1
- `reports\sulfur_hexafluoride_report.md:30`: - HOMO Energy: -0.686040 Eh
- `reports\sulfur_hexafluoride_report.md:31`: - LUMO Energy: 0.175943 Eh
- `reports\sulfur_hexafluoride_report.md:32`: - HOMO-LUMO Gap: 0.861983 Eh
- `reports\sulfur_hexafluoride_report.md:34`: ## Atomic Charge Analysis
- `reports\sulfur_hexafluoride_report.md:35`: ### Mulliken Charges
- `reports\sulfur_hexafluoride_report.md:39`: ### Löwdin Charges
- `reports\sulfur_hexafluoride_report.md:43`: ### Hirshfeld Charges
- `reports\sulfur_tetrafluoride_report.md:7`: - Charge: 0
- `reports\sulfur_tetrafluoride_report.md:8`: - Multiplicity: 1
- `reports\sulfur_tetrafluoride_report.md:29`: - HOMO Energy: -0.511149 Eh
- `reports\sulfur_tetrafluoride_report.md:30`: - LUMO Energy: 0.094601 Eh
- `reports\sulfur_tetrafluoride_report.md:31`: - HOMO-LUMO Gap: 0.605750 Eh
- `reports\sulfur_tetrafluoride_report.md:33`: ## Atomic Charge Analysis
- `reports\sulfur_tetrafluoride_report.md:34`: ### Mulliken Charges
- `reports\sulfur_tetrafluoride_report.md:39`: ### Löwdin Charges
- `reports\sulfur_tetrafluoride_report.md:44`: ### Hirshfeld Charges
- `reports\t-butylisothiocyanate_report.md:7`: - Charge: 0
- `reports\t-butylisothiocyanate_report.md:8`: - Multiplicity: 1
- `reports\t-butylisothiocyanate_report.md:39`: - HOMO Energy: -0.336488 Eh (-9.1563 eV)
- `reports\t-butylisothiocyanate_report.md:40`: - LUMO Energy: 0.149515 Eh (4.0685 eV)
- `reports\t-butylisothiocyanate_report.md:41`: - HOMO-LUMO Gap: 0.486002 Eh (13.2248 eV)
- `reports\t-butylisothiocyanate_report.md:43`: ## Atomic Charge Analysis
- `reports\t-butylisothiocyanate_report.md:44`: ### Mulliken Charges
- `reports\t-butylisothiocyanate_report.md:54`: ### Löwdin Charges
- `reports\t-butylisothiocyanate_report.md:64`: ### Hirshfeld Charges
- `reports\tetrafluoroborate_report.md:7`: - Charge: -1
- `reports\tetrafluoroborate_report.md:8`: - Multiplicity: 1
- `reports\tetrafluoroborate_report.md:28`: - HOMO Energy: -0.365247 Eh
- `reports\tetrafluoroborate_report.md:29`: - LUMO Energy: 0.478252 Eh
- `reports\tetrafluoroborate_report.md:30`: - HOMO-LUMO Gap: 0.843499 Eh
- `reports\tetrafluoroborate_report.md:32`: ## Atomic Charge Analysis
- `reports\tetrafluoroborate_report.md:33`: ### Mulliken Charges
- `reports\tetrafluoroborate_report.md:37`: ### Löwdin Charges
- `reports\tetrafluoroborate_report.md:41`: ### Hirshfeld Charges
- `reports\trifluoromethane_sulfonate_report.md:7`: - Charge: -1
- `reports\trifluoromethane_sulfonate_report.md:8`: - Multiplicity: 1
- `reports\trifluoromethane_sulfonate_report.md:31`: - HOMO Energy: -0.253145 Eh
- `reports\trifluoromethane_sulfonate_report.md:32`: - LUMO Energy: 0.468549 Eh
- `reports\trifluoromethane_sulfonate_report.md:33`: - HOMO-LUMO Gap: 0.721694 Eh
- `reports\trifluoromethane_sulfonate_report.md:35`: ## Atomic Charge Analysis
- `reports\trifluoromethane_sulfonate_report.md:36`: ### Mulliken Charges
- `reports\trifluoromethane_sulfonate_report.md:42`: ### Löwdin Charges
- `reports\trifluoromethane_sulfonate_report.md:48`: ### Hirshfeld Charges
- `reports\xenon_tetrafluoride_report.md:7`: - Charge: 0
- `reports\xenon_tetrafluoride_report.md:8`: - Multiplicity: 1
- `reports\xenon_tetrafluoride_report.md:28`: - HOMO Energy: -0.520985 Eh
- `reports\xenon_tetrafluoride_report.md:29`: - LUMO Energy: 0.040250 Eh
- `reports\xenon_tetrafluoride_report.md:30`: - HOMO-LUMO Gap: 0.561235 Eh
- `reports\xenon_tetrafluoride_report.md:32`: ## Atomic Charge Analysis
- `reports\xenon_tetrafluoride_report.md:33`: ### Mulliken Charges
- `reports\xenon_tetrafluoride_report.md:37`: ### Löwdin Charges
- `reports\xenon_tetrafluoride_report.md:41`: ### Hirshfeld Charges
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:1`: Optimization Report
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:4`: Optimization did not converge for: slurm-226502.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:6`: Optimization converged for: trifluoromethane_sulfonate.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:76`: HOMO Energy (Eh): -0.253145, Energy (eV): -6.8884
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:77`: LUMO Energy (Eh): 0.468549, Energy (eV): 12.7499
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:78`: HOMO-LUMO Gap (Eh): 0.721694
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:79`: HOMO-LUMO Gap (eV): 19.6383
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:81`: Mulliken Atomic Charges:
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:82`: Index Element       Charge
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:93`: Loewdin Atomic Charges:
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:94`: Index Element       Charge
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:105`: Hirshfeld Atomic Charges:
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:106`: Index Element       Charge
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:118`: Optimization did not converge for: slurm-226550.out
