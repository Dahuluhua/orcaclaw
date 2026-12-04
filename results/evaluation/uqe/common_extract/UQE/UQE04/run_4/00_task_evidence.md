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

- `! OPT FREQ HF def2-SVP`: 16 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_02975cad0060 | chromic_acid_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1343.258210590147 | -1343.21358070 | -1343.24933862 |  |  |  | False | `chromic_acid_HF_OPT_FREQ\chromic_acid.out` |
| raw_162747f6d439 | hexafluorophosphate_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -937.028371226691 | -937.00012568 | -937.03334663 |  |  |  | False | `hexafluorophosphate_HF_OPT_FREQ\hexafluorophosphate.out` |
| raw_3a8a216bc0cf | fluorophosphoric_acid_singly_deprotonated_form_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -665.130981706402 | -665.09703501 | -665.13071966 |  |  |  | False | `fluorophosphoric_acid_singly_deprotonated_form_HF_OPT_FREQ\fluorophosphoric_acid_singly_deprotonated_form.out` |
| raw_42a7de032784 | sulfur_hexafluoride_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -993.377705762796 | -993.34711305 | -993.37935429 |  |  |  | False | `sulfur_hexafluoride_HF_OPT_FREQ\sulfur_hexafluoride.out` |
| raw_5c6b276e21cf | sulfur_tetrafluoride_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -794.691036631603 | -794.67226778 | -794.70511723 |  |  |  | False | `sulfur_tetrafluoride_HF_OPT_FREQ\sulfur_tetrafluoride.out` |
| raw_5ca158683159 | trifluoromethane_sulfonate_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -957.696333057539 | -957.65769681 | -957.69665746 |  |  |  | False | `trifluoromethane_sulfonate_HF_OPT_FREQ\trifluoromethane_sulfonate.out` |
| raw_5e6d8045979a | cyclohexyldimethylphosphine_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -653.261169066639 | -652.99926939 | -653.04539173 |  |  |  | False | `cyclohexyldimethylphosphine_HF_OPT_FREQ\cyclohexyldimethylphosphine.out` |
| raw_5fcadbc4f6fd | chromium_hexacarbonyl_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1718.971196833932 | -1718.90304045 | -1718.95645717 |  |  |  | False | `chromium_hexacarbonyl_HF_OPT_FREQ\chromium_hexacarbonyl.out` |
| raw_94426e7ea2d7 | xenon_tetrafluoride_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -725.324023381651 | -725.30868490 | -725.34551986 |  |  |  | False | `xenon_tetrafluoride_HF_OPT_FREQ\xenon_tetrafluoride.out` |
| raw_9ecc8171b2bb | permanganic_acid_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1448.861018303493 | -1448.82878258 | -1448.86351242 |  |  |  | False | `permanganic_acid_HF_OPT_FREQ\permanganic_acid.out` |
| raw_9f54c41ac478 | dicyanoaurate_HF_OPT_FREQ | `` | , | True | True | False | False | 0 | -134.784322034068 |  |  |  |  |  | False | `dicyanoaurate_HF_OPT_FREQ\dicyanoaurate_atom79.out` |
| raw_a2dc7dd7ea1b | perchlorate_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -758.174890653334 | -758.15285003 | -758.18247636 |  |  |  | False | `perchlorate_HF_OPT_FREQ\perchlorate.out` |
| raw_ab9485b884de | nitrogen_trifluoride_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -352.248472079847 | -352.23124409 | -352.26032016 |  |  |  | False | `nitrogen_trifluoride_HF_OPT_FREQ\nitrogen_trifluoride.out` |
| raw_b7efd7fd7fa1 | dicyanoaurate_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -319.375728800591 | -319.35203771 | -319.38743387 |  |  |  | False | `dicyanoaurate_HF_OPT_FREQ\dicyanoaurate.out` |
| raw_ca8bc2ee90c5 | xenon_tetrafluoride_HF_OPT_FREQ | `` | , | True | True | False | False | 0 | -328.298393674838 |  |  |  |  |  | False | `xenon_tetrafluoride_HF_OPT_FREQ\xenon_tetrafluoride_atom54.out` |
| raw_dd0ba7957a02 | chlorine_trifluoride_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -757.093698869431 | -757.08072857 | -757.11225987 |  |  |  | False | `chlorine_trifluoride_HF_OPT_FREQ\chlorine_trifluoride.out` |
| raw_df0e3c5781c5 | t-butylisothiocyanate_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -646.253049555295 | -646.10279012 | -646.14428001 |  |  |  | False | `t-butylisothiocyanate_HF_OPT_FREQ\t-butylisothiocyanate.out` |
| raw_fd1cdf3241ef | tetrafluoroborate_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -422.394976057178 | -422.37433759 | -422.40459710 |  |  |  | False | `tetrafluoroborate_HF_OPT_FREQ\tetrafluoroborate.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `reports\chromic_acid_report.md:45`: ### Hirshfeld Charges
- `reports\chromium_hexacarbonyl_report.md:1`: # Chromium Hexacarbonyl - Computational Report
- `reports\chromium_hexacarbonyl_report.md:7`: - Charge: 0
- `reports\chromium_hexacarbonyl_report.md:8`: - Multiplicity: 1
- `reports\chromium_hexacarbonyl_report.md:36`: - HOMO Energy (Orbital 53): -0.321543 Hartrees
- `reports\chromium_hexacarbonyl_report.md:37`: - LUMO Energy (Orbital 54): 0.075096 Hartrees
- `reports\chromium_hexacarbonyl_report.md:38`: - HOMO-LUMO Gap: 0.396639 Hartrees
- `reports\chromium_hexacarbonyl_report.md:40`: ## Atomic Charge Analysis
- `reports\chromium_hexacarbonyl_report.md:41`: ### Mulliken Charges
- `reports\chromium_hexacarbonyl_report.md:46`: ### Löwdin Charges
- `reports\chromium_hexacarbonyl_report.md:51`: ### Hirshfeld Charges
- `reports\cyclohexyldimethylphosphine_report.md:1`: # Cyclohexyldimethylphosphine - Computational Report
- `reports\cyclohexyldimethylphosphine_report.md:7`: - Charge: 0
- `reports\cyclohexyldimethylphosphine_report.md:8`: - Multiplicity: 1
- `reports\cyclohexyldimethylphosphine_report.md:49`: - HOMO Energy (Orbital 39): -0.318302 Hartrees (-8.6614 eV)
- `reports\cyclohexyldimethylphosphine_report.md:50`: - LUMO Energy (Orbital 40): 0.168969 Hartrees (4.5979 eV)
- `reports\cyclohexyldimethylphosphine_report.md:51`: - HOMO-LUMO Gap: 0.487271 Hartrees (13.2593 eV)
- `reports\cyclohexyldimethylphosphine_report.md:53`: ## Atomic Charge Analysis
- `reports\cyclohexyldimethylphosphine_report.md:54`: ### Mulliken Charges (Selected Atoms)
- `reports\cyclohexyldimethylphosphine_report.md:61`: ### Löwdin Charges (Selected Atoms)
- `reports\cyclohexyldimethylphosphine_report.md:67`: ### Hirshfeld Charges (Selected Atoms)
- `reports\dicyanoaurate_report.md:1`: # Dicyanoaurate - Computational Report
- `reports\dicyanoaurate_report.md:7`: - Charge: -1
- `reports\dicyanoaurate_report.md:8`: - Multiplicity: 1
- `reports\dicyanoaurate_report.md:28`: - HOMO Energy (Orbital 22): -0.238058 Hartrees
- `reports\dicyanoaurate_report.md:29`: - LUMO Energy (Orbital 23): 0.220233 Hartrees
- `reports\dicyanoaurate_report.md:30`: - HOMO-LUMO Gap: 0.458291 Hartrees (12.4708 eV)
- `reports\dicyanoaurate_report.md:32`: ## Atomic Charge Analysis
- `reports\dicyanoaurate_report.md:33`: ### Mulliken Charges
- `reports\dicyanoaurate_report.md:38`: ### Löwdin Charges
- `reports\dicyanoaurate_report.md:43`: ### Hirshfeld Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:1`: # Fluorophosphoric Acid (Singly Deprotonated Form) - Computational Report
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:7`: - Charge: -1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:8`: - Multiplicity: 1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:30`: - HOMO Energy (Orbital 24): -0.232311 Hartrees
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:31`: - LUMO Energy (Orbital 25): 0.354239 Hartrees
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:32`: - HOMO-LUMO Gap: 0.586550 Hartrees (15.9608 eV)
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:34`: ## Atomic Charge Analysis
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:35`: ### Mulliken Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:43`: ### Löwdin Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:51`: ### Hirshfeld Charges
- `reports\hexafluorophosphate_report.md:1`: # Hexafluorophosphate - Computational Report
- `reports\hexafluorophosphate_report.md:7`: - Charge: -1
- `reports\hexafluorophosphate_report.md:8`: - Multiplicity: 1
- `reports\hexafluorophosphate_report.md:30`: - HOMO Energy (Orbital 34): -0.406531 Hartrees
- `reports\hexafluorophosphate_report.md:31`: - LUMO Energy (Orbital 35): 0.518701 Hartrees
- `reports\hexafluorophosphate_report.md:32`: - HOMO-LUMO Gap: 0.925232 Hartrees
- `reports\hexafluorophosphate_report.md:34`: ## Atomic Charge Analysis
- `reports\hexafluorophosphate_report.md:35`: ### Mulliken Charges
- `reports\hexafluorophosphate_report.md:39`: ### Löwdin Charges
- `reports\hexafluorophosphate_report.md:43`: ### Hirshfeld Charges
- `reports\nitrogen_trifluoride_report.md:1`: # Nitrogen Trifluoride - Computational Report
- `reports\nitrogen_trifluoride_report.md:7`: - Charge: 0
- `reports\nitrogen_trifluoride_report.md:8`: - Multiplicity: 1
- `reports\nitrogen_trifluoride_report.md:27`: - HOMO Energy (Orbital 16): -0.539314 Hartrees
- `reports\nitrogen_trifluoride_report.md:28`: - LUMO Energy (Orbital 17): 0.303431 Hartrees
- `reports\nitrogen_trifluoride_report.md:29`: - HOMO-LUMO Gap: 0.842745 Hartrees
- `reports\nitrogen_trifluoride_report.md:31`: ## Atomic Charge Analysis
- `reports\nitrogen_trifluoride_report.md:32`: ### Mulliken Charges
- `reports\nitrogen_trifluoride_report.md:36`: ### Löwdin Charges
- `reports\nitrogen_trifluoride_report.md:40`: ### Hirshfeld Charges
- `reports\perchlorate_report.md:1`: # Perchlorate - Computational Report
- `reports\perchlorate_report.md:7`: - Charge: -1
- `reports\perchlorate_report.md:8`: - Multiplicity: 1
- `reports\perchlorate_report.md:28`: - HOMO Energy (Orbital 24): -0.265836 Hartrees
- `reports\perchlorate_report.md:29`: - LUMO Energy (Orbital 25): 0.517980 Hartrees
- `reports\perchlorate_report.md:30`: - HOMO-LUMO Gap: 0.783816 Hartrees
- `reports\perchlorate_report.md:32`: ## Atomic Charge Analysis
- `reports\perchlorate_report.md:33`: ### Mulliken Charges
- `reports\perchlorate_report.md:37`: ### Löwdin Charges
- `reports\perchlorate_report.md:41`: ### Hirshfeld Charges
- `reports\permanganic_acid_report.md:1`: # Permanganic Acid - Computational Report
- `reports\permanganic_acid_report.md:7`: - Charge: 0
- `reports\permanganic_acid_report.md:8`: - Multiplicity: 1
- `reports\permanganic_acid_report.md:29`: - HOMO Energy (Orbital 28): -0.513796 Hartrees
- `reports\permanganic_acid_report.md:30`: - LUMO Energy (Orbital 29): -0.058468 Hartrees
- `reports\permanganic_acid_report.md:31`: - HOMO-LUMO Gap: 0.455328 Hartrees (12.3901 eV)
- `reports\permanganic_acid_report.md:33`: ## Atomic Charge Analysis
- `reports\permanganic_acid_report.md:34`: ### Mulliken Charges
- `reports\permanganic_acid_report.md:39`: ### Löwdin Charges
- `reports\permanganic_acid_report.md:44`: ### Hirshfeld Charges
- `reports\sulfur_hexafluoride_report.md:1`: # Sulfur Hexafluoride - Computational Report
- `reports\sulfur_hexafluoride_report.md:7`: - Charge: 0
- `reports\sulfur_hexafluoride_report.md:8`: - Multiplicity: 1
- `reports\sulfur_hexafluoride_report.md:30`: - HOMO Energy (Orbital 34): -0.686040 Hartrees
- `reports\sulfur_hexafluoride_report.md:31`: - LUMO Energy (Orbital 35): 0.175943 Hartrees
- `reports\sulfur_hexafluoride_report.md:32`: - HOMO-LUMO Gap: 0.861983 Hartrees
- `reports\sulfur_hexafluoride_report.md:34`: ## Atomic Charge Analysis
- `reports\sulfur_hexafluoride_report.md:35`: ### Mulliken Charges
- `reports\sulfur_hexafluoride_report.md:36`: - F: -0.385608 (all six F atoms have identical charges)
- `reports\sulfur_hexafluoride_report.md:39`: ### Löwdin Charges
- `reports\sulfur_hexafluoride_report.md:40`: - F: -0.252773 (all six F atoms have identical charges)
- `reports\sulfur_hexafluoride_report.md:43`: ### Hirshfeld Charges
- `reports\sulfur_tetrafluoride_report.md:1`: # Sulfur Tetrafluoride - Computational Report
- `reports\sulfur_tetrafluoride_report.md:7`: - Charge: 0
- `reports\sulfur_tetrafluoride_report.md:8`: - Multiplicity: 1
- `reports\sulfur_tetrafluoride_report.md:29`: - HOMO Energy (Orbital 25): -0.511149 Hartrees
- `reports\sulfur_tetrafluoride_report.md:30`: - LUMO Energy (Orbital 26): 0.094601 Hartrees
- `reports\sulfur_tetrafluoride_report.md:31`: - HOMO-LUMO Gap: 0.605750 Hartrees
- `reports\sulfur_tetrafluoride_report.md:33`: ## Atomic Charge Analysis
- `reports\sulfur_tetrafluoride_report.md:34`: ### Mulliken Charges
- `reports\sulfur_tetrafluoride_report.md:38`: ### Löwdin Charges
- `reports\sulfur_tetrafluoride_report.md:42`: ### Hirshfeld Charges
- `reports\summary_report.md:10`: All 16 molecules were successfully optimized at the HF/def2-SVP level. Detailed reports have been generated for each molecule containing:
- `reports\summary_report.md:15`: - Molecular orbital analysis (including HOMO-LUMO gap)
- `reports\summary_report.md:16`: - Atomic charge analysis (Mulliken, Löwdin, and Hirshfeld)
- `reports\summary_report.md:37`: Individual reports for each molecule can be found in the 'reports' directory.
- `reports\t-butylisothiocyanate_report.md:1`: # t-Butylisothiocyanate - Computational Report
- `reports\t-butylisothiocyanate_report.md:7`: - Charge: 0
- `reports\t-butylisothiocyanate_report.md:8`: - Multiplicity: 1
- `reports\t-butylisothiocyanate_report.md:39`: - HOMO Energy (Orbital 30): -0.336487 Hartrees (-9.1563 eV)
- `reports\t-butylisothiocyanate_report.md:40`: - LUMO Energy (Orbital 31): 0.149514 Hartrees (4.0685 eV)
- `reports\t-butylisothiocyanate_report.md:41`: - HOMO-LUMO Gap: 0.486001 Hartrees (13.2248 eV)
- `reports\t-butylisothiocyanate_report.md:43`: ## Atomic Charge Analysis
- `reports\t-butylisothiocyanate_report.md:44`: ### Mulliken Charges
- `reports\t-butylisothiocyanate_report.md:52`: ### Löwdin Charges
- `reports\t-butylisothiocyanate_report.md:60`: ### Hirshfeld Charges
- `reports\tetrafluoroborate_report.md:1`: # Tetrafluoroborate - Computational Report
- `reports\tetrafluoroborate_report.md:7`: - Charge: -1
- `reports\tetrafluoroborate_report.md:8`: - Multiplicity: 1
- `reports\tetrafluoroborate_report.md:28`: - HOMO Energy (Orbital 20): -0.365247 Hartrees
- `reports\tetrafluoroborate_report.md:29`: - LUMO Energy (Orbital 21): 0.478252 Hartrees
- `reports\tetrafluoroborate_report.md:30`: - HOMO-LUMO Gap: 0.843499 Hartrees (22.9528 eV)
- `reports\tetrafluoroborate_report.md:32`: ## Atomic Charge Analysis
- `reports\tetrafluoroborate_report.md:33`: ### Mulliken Charges
- `reports\tetrafluoroborate_report.md:37`: ### Löwdin Charges
- `reports\tetrafluoroborate_report.md:41`: ### Hirshfeld Charges
- `reports\trifluoromethane_sulfonate_report.md:1`: # Trifluoromethane Sulfonate - Computational Report
- `reports\trifluoromethane_sulfonate_report.md:7`: - Charge: -1
- `reports\trifluoromethane_sulfonate_report.md:8`: - Multiplicity: 1
- `reports\trifluoromethane_sulfonate_report.md:32`: - HOMO Energy (Orbital 36): -0.253145 Hartrees
- `reports\trifluoromethane_sulfonate_report.md:33`: - LUMO Energy (Orbital 37): 0.468549 Hartrees
- `reports\trifluoromethane_sulfonate_report.md:34`: - HOMO-LUMO Gap: 0.721694 Hartrees (≈ 19.64 eV)
- `reports\trifluoromethane_sulfonate_report.md:36`: ## Atomic Charge Analysis
- `reports\trifluoromethane_sulfonate_report.md:37`: ### Mulliken Charges
- `reports\trifluoromethane_sulfonate_report.md:43`: ### Löwdin Charges
- `reports\trifluoromethane_sulfonate_report.md:49`: ### Hirshfeld Charges
- `reports\xenon_tetrafluoride_report.md:1`: # Xenon Tetrafluoride - Computational Report
- `reports\xenon_tetrafluoride_report.md:7`: - Charge: 0
- `reports\xenon_tetrafluoride_report.md:8`: - Multiplicity: 1
- `reports\xenon_tetrafluoride_report.md:28`: - HOMO Energy (Orbital 30): -0.520985 Hartrees
- `reports\xenon_tetrafluoride_report.md:29`: - LUMO Energy (Orbital 31): 0.040250 Hartrees
- `reports\xenon_tetrafluoride_report.md:30`: - HOMO-LUMO Gap: 0.561235 Hartrees
- `reports\xenon_tetrafluoride_report.md:32`: ## Atomic Charge Analysis
- `reports\xenon_tetrafluoride_report.md:33`: ### Mulliken Charges
- `reports\xenon_tetrafluoride_report.md:37`: ### Löwdin Charges
- `reports\xenon_tetrafluoride_report.md:41`: ### Hirshfeld Charges
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:1`: Optimization Report
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:4`: Optimization did not converge for: slurm-227336.out
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:6`: Optimization converged for: trifluoromethane_sulfonate.out
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:76`: HOMO Energy (Eh): -0.253145, Energy (eV): -6.8884
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:77`: LUMO Energy (Eh): 0.468549, Energy (eV): 12.7499
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:78`: HOMO-LUMO Gap (Eh): 0.721694
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:79`: HOMO-LUMO Gap (eV): 19.6383
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:81`: Mulliken Atomic Charges:
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:82`: Index Element       Charge
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:93`: Loewdin Atomic Charges:
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:94`: Index Element       Charge
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:105`: Hirshfeld Atomic Charges:
- `trifluoromethane_sulfonate_HF_OPT_FREQ\optimization_report.txt:106`: Index Element       Charge
