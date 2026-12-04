# Deterministic artifact evidence: UQE04

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 33. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 18/33 |
| SCF convergence marker | 33/33 |
| geometry optimization convergence | 16/33 |
| frequency block | 16/33 |
| final energy | 18/33 |
| enthalpy | 16/33 |
| Gibbs free energy | 16/33 |
| MO table | 18/33 |
| Mulliken charges | 16/33 |
| Loewdin charges | 16/33 |
| Hirshfeld charges | 16/33 |
| TDDFT excited states | 0/33 |
| fosc(P2) table | 0/33 |

## Input methods observed

- `! OPT FREQ HF def2-SVP`: 31 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_04528dcd4dc1 | chromium_hexacarbonyl_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1718.971196833925 | -1718.90304045 | -1718.95645717 |  |  |  | False | `chromium_hexacarbonyl_opt_freq\chromium_hexacarbonyl.out` |
| raw_0510174867b1 | cyclohexyldimethylphosphine_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -653.261169066638 | -652.99926939 | -653.04539173 |  |  |  | False | `cyclohexyldimethylphosphine_opt_freq\cyclohexyldimethylphosphine_fixed.out` |
| raw_0b6233c12b63 | sulfur_hexafluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -993.377705762798 | -993.34711305 | -993.37935429 |  |  |  | False | `sulfur_hexafluoride_opt_freq\sulfur_hexafluoride_fixed.out` |
| raw_0bcd5a781ffb | tetrafluoroborate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -422.394976057178 | -422.37433759 | -422.40459710 |  |  |  | False | `tetrafluoroborate_opt_freq\tetrafluoroborate_fixed.out` |
| raw_0ecb2c4bcf9d | nitrogen_trifluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -352.248472079847 | -352.23124409 | -352.26032016 |  |  |  | False | `nitrogen_trifluoride_opt_freq\nitrogen_trifluoride_fixed.out` |
| raw_0fdfdda49958 | tetrafluoroborate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,2 | False | True | False | False | 0 |  |  |  |  |  |  | False | `tetrafluoroborate_opt_freq\tetrafluoroborate.out` |
| raw_182727e6d143 | dicyanoaurate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -319.375728800591 | -319.35203771 | -319.38743387 |  |  |  | False | `dicyanoaurate_opt_freq\dicyanoaurate_fixed.out` |
| raw_2833b150ef80 | t-butylisothiocyanate_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -646.253049555295 | -646.10279012 | -646.14428001 |  |  |  | False | `t-butylisothiocyanate_opt_freq\t-butylisothiocyanate_fixed.out` |
| raw_2f0ce7a7dc09 | sulfur_tetrafluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -794.691036631600 | -794.67226778 | -794.70511723 |  |  |  | False | `sulfur_tetrafluoride_opt_freq\sulfur_tetrafluoride_fixed.out` |
| raw_2fc837b450e1 | xenon_tetrafluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -725.324023381651 | -725.30868490 | -725.34551986 |  |  |  | False | `xenon_tetrafluoride_opt_freq\xenon_tetrafluoride_fixed.out` |
| raw_3e7ba1f4d59f | chlorine_trifluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -757.093698869430 | -757.08072857 | -757.11225987 |  |  |  | False | `chlorine_trifluoride_opt_freq\chlorine_trifluoride_fixed.out` |
| raw_404d95d2efa5 | fluorophosphoric_acid_singly_deprotonated_form_opt_freq | `! OPT FREQ HF def2-SVP` | -1,2 | False | True | False | False | 0 |  |  |  |  |  |  | False | `fluorophosphoric_acid_singly_deprotonated_form_opt_freq\fluorophosphoric_acid_singly_deprotonated_form.out` |
| raw_44168dfcafd8 | xenon_tetrafluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `xenon_tetrafluoride_opt_freq\xenon_tetrafluoride.out` |
| raw_46cfaeb2dd19 | sulfur_tetrafluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `sulfur_tetrafluoride_opt_freq\sulfur_tetrafluoride.out` |
| raw_63b291c88aba | sulfur_hexafluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `sulfur_hexafluoride_opt_freq\sulfur_hexafluoride.out` |
| raw_6aa536bf5267 | hexafluorophosphate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,2 | False | True | False | False | 0 |  |  |  |  |  |  | False | `hexafluorophosphate_opt_freq\hexafluorophosphate.out` |
| raw_738bcd74bf48 | fluorophosphoric_acid_singly_deprotonated_form_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -665.130981706402 | -665.09703501 | -665.13071966 |  |  |  | False | `fluorophosphoric_acid_singly_deprotonated_form_opt_freq\fluorophosphoric_acid_singly_deprotonated_form_fixed.out` |
| raw_9341f6b3d7ab | dicyanoaurate_opt_freq | `` | , | True | True | False | False | 0 | -134.784322034068 |  |  |  |  |  | False | `dicyanoaurate_opt_freq\dicyanoaurate_fixed_atom79.out` |
| raw_9c99331a64fa | nitrogen_trifluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `nitrogen_trifluoride_opt_freq\nitrogen_trifluoride.out` |
| raw_9e79a4b15f26 | trifluoromethane_sulfonate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -957.696333057539 | -957.65769681 | -957.69665746 |  |  |  | False | `trifluoromethane_sulfonate_opt_freq\trifluoromethane_sulfonate_fixed.out` |
| raw_a6d556f43500 | trifluoromethane_sulfonate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,2 | False | True | False | False | 0 |  |  |  |  |  |  | False | `trifluoromethane_sulfonate_opt_freq\trifluoromethane_sulfonate.out` |
| raw_ad4cfc589723 | chlorine_trifluoride_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `chlorine_trifluoride_opt_freq\chlorine_trifluoride.out` |
| raw_ccddfb2e6f29 | chromic_acid_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1343.258210590147 | -1343.21358070 | -1343.24933862 |  |  |  | False | `chromic_acid_opt_freq\chromic_acid_fixed.out` |
| raw_d317cd548a1d | permanganic_acid_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `permanganic_acid_opt_freq\permanganic_acid.out` |
| raw_d36ebc277dc2 | hexafluorophosphate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -937.028371226691 | -937.00012568 | -937.03334663 |  |  |  | False | `hexafluorophosphate_opt_freq\hexafluorophosphate_fixed.out` |
| raw_d86e31127ec1 | xenon_tetrafluoride_opt_freq | `` | , | True | True | False | False | 0 | -328.298393674838 |  |  |  |  |  | False | `xenon_tetrafluoride_opt_freq\xenon_tetrafluoride_fixed_atom54.out` |
| raw_e651ebfa568e | dicyanoaurate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,2 | False | True | False | False | 0 |  |  |  |  |  |  | False | `dicyanoaurate_opt_freq\dicyanoaurate.out` |
| raw_ea006c2c2e47 | permanganic_acid_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1448.861018303493 | -1448.82878258 | -1448.86351242 |  |  |  | False | `permanganic_acid_opt_freq\permanganic_acid_fixed.out` |
| raw_eb976eead046 | cyclohexyldimethylphosphine_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `cyclohexyldimethylphosphine_opt_freq\cyclohexyldimethylphosphine.out` |
| raw_edf883e7e1a9 | t-butylisothiocyanate_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `t-butylisothiocyanate_opt_freq\tbutylisothiocyanate.out` |
| raw_f8f3035e4062 | chromic_acid_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | False | True | False | False | 0 |  |  |  |  |  |  | False | `chromic_acid_opt_freq\chromic_acid.out` |
| raw_fafa99c45f83 | perchlorate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -758.174890653334 | -758.15285003 | -758.18247636 |  |  |  | False | `perchlorate_opt_freq\perchlorate_fixed.out` |
| raw_ffe19caf661a | perchlorate_opt_freq | `! OPT FREQ HF def2-SVP` | -1,2 | False | True | False | False | 0 |  |  |  |  |  |  | False | `perchlorate_opt_freq\perchlorate.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:7`: - Charge: -1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:8`: - Multiplicity: 1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:25`: - HOMO Energy: -0.232311 Eh (-6.3215 eV)
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:26`: - LUMO Energy: 0.354239 Eh (9.6393 eV)
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:27`: - HOMO-LUMO Gap: 0.586550 Eh (15.9608 eV)
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:29`: ## Atomic Charge Analysis
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:30`: ### Mulliken Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:38`: ### Löwdin Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:46`: ### Hirshfeld Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:61`: The frontier molecular orbitals show a HOMO-LUMO gap of 0.586550 Eh (15.9608 eV), indicating high stability.
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:62`: The anionic nature of the molecule is reflected in the relatively high energy of the HOMO (-0.232311 Eh),
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:63`: which is consistent with a negatively charged species.
- `reports\hexafluorophosphate_report.md:1`: # Hexafluorophosphate Analysis Report
- `reports\hexafluorophosphate_report.md:7`: - Charge: -1
- `reports\hexafluorophosphate_report.md:8`: - Multiplicity: 1
- `reports\hexafluorophosphate_report.md:26`: - HOMO Energy: -0.406531 Eh
- `reports\hexafluorophosphate_report.md:27`: - LUMO Energy: 0.518701 Eh
- `reports\hexafluorophosphate_report.md:28`: - HOMO-LUMO Gap: 0.925232 Eh (25.18 eV)
- `reports\hexafluorophosphate_report.md:30`: ## Atomic Charge Analysis
- `reports\hexafluorophosphate_report.md:31`: ### Mulliken Charges
- `reports\hexafluorophosphate_report.md:40`: ### Löwdin Charges
- `reports\hexafluorophosphate_report.md:49`: ### Hirshfeld Charges
- `reports\hexafluorophosphate_report.md:65`: The frontier molecular orbitals show an exceptionally large HOMO-LUMO gap of 0.925232 Eh (25.18 eV),
- `reports\hexafluorophosphate_report.md:68`: The negative charge is evenly distributed among the six fluorine atoms, as shown by the uniform charge distribution.
- `reports\nitrogen_trifluoride_report.md:1`: # Nitrogen Trifluoride Analysis Report
- `reports\nitrogen_trifluoride_report.md:7`: - Charge: 0
- `reports\nitrogen_trifluoride_report.md:8`: - Multiplicity: 1
- `reports\nitrogen_trifluoride_report.md:23`: - HOMO Energy: -0.539314 Eh
- `reports\nitrogen_trifluoride_report.md:24`: - LUMO Energy: 0.303431 Eh
- `reports\nitrogen_trifluoride_report.md:25`: - HOMO-LUMO Gap: 0.842745 Eh (22.93 eV)
- `reports\nitrogen_trifluoride_report.md:27`: ## Atomic Charge Analysis
- `reports\nitrogen_trifluoride_report.md:28`: ### Mulliken Charges
- `reports\nitrogen_trifluoride_report.md:34`: ### Löwdin Charges
- `reports\nitrogen_trifluoride_report.md:40`: ### Hirshfeld Charges
- `reports\nitrogen_trifluoride_report.md:53`: The frontier molecular orbitals show an exceptionally large HOMO-LUMO gap of 0.842745 Eh (22.93 eV),
- `reports\nitrogen_trifluoride_report.md:54`: indicating high stability. This is consistent with the known chemical inertness of NF3. The negative charge
- `reports\nitrogen_trifluoride_report.md:56`: positive charge, reflecting the high electronegativity of fluorine.
- `reports\perchlorate_report.md:1`: # Perchlorate Analysis Report
- `reports\perchlorate_report.md:7`: - Charge: -1
- `reports\perchlorate_report.md:8`: - Multiplicity: 1
- `reports\perchlorate_report.md:24`: - HOMO Energy: -0.265836 Eh (-7.2338 eV)
- `reports\perchlorate_report.md:25`: - LUMO Energy: 0.517980 Eh (14.0950 eV)
- `reports\perchlorate_report.md:26`: - HOMO-LUMO Gap: 0.783816 Eh (21.3288 eV)
- `reports\perchlorate_report.md:28`: ## Atomic Charge Analysis
- `reports\perchlorate_report.md:29`: ### Mulliken Charges
- `reports\perchlorate_report.md:36`: ### Löwdin Charges
- `reports\perchlorate_report.md:43`: ### Hirshfeld Charges
- `reports\perchlorate_report.md:57`: The frontier molecular orbitals show a HOMO-LUMO gap of 0.783816 Eh (21.3288 eV), which is exceptionally large,
- `reports\perchlorate_report.md:59`: The near-zero dipole moment (0.000020497 Debye) confirms the high symmetry of the molecule. The negative charge
- `reports\perchlorate_report.md:60`: is evenly distributed among the four oxygen atoms, as shown by the uniform charge distribution in all population
- `reports\permanganic_acid_report.md:1`: # Permanganic Acid Analysis Report
- `reports\permanganic_acid_report.md:7`: - Charge: 0
- `reports\permanganic_acid_report.md:8`: - Multiplicity: 1
- `reports\permanganic_acid_report.md:25`: - HOMO Energy: -0.513796 Eh
- `reports\permanganic_acid_report.md:26`: - LUMO Energy: -0.058468 Eh
- `reports\permanganic_acid_report.md:27`: - HOMO-LUMO Gap: 0.455328 Eh (12.39 eV)
- `reports\permanganic_acid_report.md:29`: ## Atomic Charge Analysis
- `reports\permanganic_acid_report.md:30`: ### Mulliken Charges
- `reports\permanganic_acid_report.md:38`: ### Löwdin Charges
- `reports\permanganic_acid_report.md:46`: ### Hirshfeld Charges
- `reports\permanganic_acid_report.md:61`: The frontier molecular orbitals show a HOMO-LUMO gap of 0.455328 Eh (12.39 eV), indicating high stability.
- `reports\permanganic_acid_report.md:62`: The negative LUMO energy (-0.058468 Eh) suggests that the molecule is a strong oxidant, which is
- `reports\permanganic_acid_report.md:63`: consistent with the powerful oxidizing nature of permanganic acid. The Mn center carries a large positive charge
- `reports\sulfur_hexafluoride_report.md:1`: # Sulfur Hexafluoride Analysis Report
- `reports\sulfur_hexafluoride_report.md:7`: - Charge: 0
- `reports\sulfur_hexafluoride_report.md:8`: - Multiplicity: 1
- `reports\sulfur_hexafluoride_report.md:26`: - HOMO Energy: -0.686040 Eh
- `reports\sulfur_hexafluoride_report.md:27`: - LUMO Energy: 0.175943 Eh
- `reports\sulfur_hexafluoride_report.md:28`: - HOMO-LUMO Gap: 0.861983 Eh (23.46 eV)
- `reports\sulfur_hexafluoride_report.md:30`: ## Atomic Charge Analysis
- `reports\sulfur_hexafluoride_report.md:31`: ### Mulliken Charges
- `reports\sulfur_hexafluoride_report.md:34`: - F2-F6: -0.385608 (all F atoms have the same charge)
- `reports\sulfur_hexafluoride_report.md:36`: ### Löwdin Charges
- `reports\sulfur_hexafluoride_report.md:39`: - F2-F6: -0.252773 (all F atoms have the same charge)
- `reports\sulfur_hexafluoride_report.md:41`: ### Hirshfeld Charges
- `reports\sulfur_hexafluoride_report.md:52`: The frontier molecular orbitals show an exceptionally large HOMO-LUMO gap of 0.861983 Eh (23.46 eV),
- `reports\sulfur_hexafluoride_report.md:55`: confirms the high symmetry of the molecule. The negative charge is evenly distributed among the
- `reports\sulfur_hexafluoride_report.md:56`: six fluorine atoms, with the sulfur atom bearing a significant positive charge.
- `reports\sulfur_tetrafluoride_report.md:1`: # Sulfur Tetrafluoride Analysis Report
- `reports\sulfur_tetrafluoride_report.md:7`: - Charge: 0
- `reports\sulfur_tetrafluoride_report.md:8`: - Multiplicity: 1
- `reports\sulfur_tetrafluoride_report.md:24`: - HOMO Energy: -0.511149 Eh
- `reports\sulfur_tetrafluoride_report.md:25`: - LUMO Energy: 0.094601 Eh
- `reports\sulfur_tetrafluoride_report.md:26`: - HOMO-LUMO Gap: 0.605750 Eh (16.48 eV)
- `reports\sulfur_tetrafluoride_report.md:28`: ## Atomic Charge Analysis
- `reports\sulfur_tetrafluoride_report.md:29`: ### Mulliken Charges
- `reports\sulfur_tetrafluoride_report.md:36`: ### Löwdin Charges
- `reports\sulfur_tetrafluoride_report.md:43`: ### Hirshfeld Charges
- `reports\sulfur_tetrafluoride_report.md:57`: The frontier molecular orbitals show a large HOMO-LUMO gap of 0.605750 Eh (16.48 eV),
- `reports\sulfur_tetrafluoride_report.md:58`: indicating high stability. The equatorial fluorine atoms (F3, F5) carry less negative charge
- `reports\sulfur_tetrafluoride_report.md:60`: sulfur compounds. The dipole moment of 1.13 Debye reflects the asymmetric charge distribution
- `reports\t-butylisothiocyanate_report.md:1`: # t-Butylisothiocyanate Analysis Report
- `reports\t-butylisothiocyanate_report.md:7`: - Charge: 0
- `reports\t-butylisothiocyanate_report.md:8`: - Multiplicity: 1
- `reports\t-butylisothiocyanate_report.md:35`: - HOMO Energy: -0.336487 Eh (-9.1563 eV)
- `reports\t-butylisothiocyanate_report.md:36`: - LUMO Energy: 0.149514 Eh (4.0685 eV)
- `reports\t-butylisothiocyanate_report.md:37`: - HOMO-LUMO Gap: 0.486001 Eh (13.2248 eV)
- `reports\t-butylisothiocyanate_report.md:39`: ## Atomic Charge Analysis
- `reports\t-butylisothiocyanate_report.md:40`: ### Mulliken Charges
- `reports\t-butylisothiocyanate_report.md:50`: ### Löwdin Charges
- `reports\t-butylisothiocyanate_report.md:60`: ### Hirshfeld Charges
- `reports\t-butylisothiocyanate_report.md:77`: The frontier molecular orbitals show a HOMO-LUMO gap of 0.486001 Eh (13.2248 eV), indicating high stability.
- `reports\t-butylisothiocyanate_report.md:78`: The HOMO is primarily concentrated around the isothiocyanate group (-N=C=S), while the LUMO shows
- `reports\tetrafluoroborate_report.md:1`: # Tetrafluoroborate Analysis Report
- `reports\tetrafluoroborate_report.md:7`: - Charge: -1
- `reports\tetrafluoroborate_report.md:8`: - Multiplicity: 1
- `reports\tetrafluoroborate_report.md:24`: - HOMO Energy: -0.365247 Eh
- `reports\tetrafluoroborate_report.md:25`: - LUMO Energy: 0.478252 Eh
- `reports\tetrafluoroborate_report.md:26`: - HOMO-LUMO Gap: 0.843499 Eh (22.95 eV)
- `reports\tetrafluoroborate_report.md:28`: ## Atomic Charge Analysis
- `reports\tetrafluoroborate_report.md:29`: ### Mulliken Charges
- `reports\tetrafluoroborate_report.md:36`: ### Löwdin Charges
- `reports\tetrafluoroborate_report.md:43`: ### Hirshfeld Charges
- `reports\tetrafluoroborate_report.md:57`: The frontier molecular orbitals show an exceptionally large HOMO-LUMO gap of 0.843499 Eh (22.95 eV),
- `reports\tetrafluoroborate_report.md:60`: The negative charge is evenly distributed among the four fluorine atoms, as shown by the uniform charge
- `reports\trifluoromethane_sulfonate_report.md:1`: # Trifluoromethane Sulfonate Analysis Report
- `reports\trifluoromethane_sulfonate_report.md:7`: - Charge: -1
- `reports\trifluoromethane_sulfonate_report.md:8`: - Multiplicity: 1
- `reports\trifluoromethane_sulfonate_report.md:27`: - HOMO Energy: -0.253145 Eh
- `reports\trifluoromethane_sulfonate_report.md:28`: - LUMO Energy: 0.468549 Eh
- `reports\trifluoromethane_sulfonate_report.md:29`: - HOMO-LUMO Gap: 0.721694 Eh (19.64 eV)
- `reports\trifluoromethane_sulfonate_report.md:31`: ## Atomic Charge Analysis
- `reports\trifluoromethane_sulfonate_report.md:32`: ### Mulliken Charges
- `reports\trifluoromethane_sulfonate_report.md:42`: ### Löwdin Charges
- `reports\trifluoromethane_sulfonate_report.md:52`: ### Hirshfeld Charges
- `reports\trifluoromethane_sulfonate_report.md:69`: The frontier molecular orbitals show a HOMO-LUMO gap of 0.721694 Eh (19.64 eV), indicating high stability.
- `reports\trifluoromethane_sulfonate_report.md:71`: concentrated predominantly on the oxygen atoms, as evidenced by the negative charge distribution.
- `reports\xenon_tetrafluoride_report.md:1`: # Xenon Tetrafluoride Analysis Report
- `reports\xenon_tetrafluoride_report.md:7`: - Charge: 0
- `reports\xenon_tetrafluoride_report.md:8`: - Multiplicity: 1
- `reports\xenon_tetrafluoride_report.md:24`: - HOMO Energy: -0.520985 Eh
- `reports\xenon_tetrafluoride_report.md:25`: - LUMO Energy: 0.040250 Eh
- `reports\xenon_tetrafluoride_report.md:26`: - HOMO-LUMO Gap: 0.561235 Eh (15.27 eV)
- `reports\xenon_tetrafluoride_report.md:28`: ## Atomic Charge Analysis
- `reports\xenon_tetrafluoride_report.md:29`: ### Mulliken Charges
- `reports\xenon_tetrafluoride_report.md:36`: ### Löwdin Charges
- `reports\xenon_tetrafluoride_report.md:43`: ### Hirshfeld Charges
- `reports\xenon_tetrafluoride_report.md:54`: The frontier molecular orbitals show a large HOMO-LUMO gap of 0.561235 Eh (15.27 eV),
- `reports\xenon_tetrafluoride_report.md:56`: high symmetry of the molecule. The negative charge is evenly distributed among the four
- `reports\xenon_tetrafluoride_report.md:57`: fluorine atoms, with the xenon atom bearing a significant positive charge, which is consistent
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:1`: Optimization Report
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:4`: Optimization did not converge for: slurm-226470.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:6`: Optimization did not converge for: trifluoromethane_sulfonate.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:8`: Optimization did not converge for: slurm-226486.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:10`: Optimization did not converge for: slurm-226518.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:12`: Optimization did not converge for: slurm-226534.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:14`: Optimization did not converge for: slurm-226565.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:16`: Optimization converged for: trifluoromethane_sulfonate_fixed.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:86`: HOMO Energy (Eh): -0.253145, Energy (eV): -6.8884
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:87`: LUMO Energy (Eh): 0.468549, Energy (eV): 12.7499
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:88`: HOMO-LUMO Gap (Eh): 0.721694
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:89`: HOMO-LUMO Gap (eV): 19.6383
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:91`: Mulliken Atomic Charges:
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:92`: Index Element       Charge
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:103`: Loewdin Atomic Charges:
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:104`: Index Element       Charge
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:115`: Hirshfeld Atomic Charges:
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:116`: Index Element       Charge
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:128`: Optimization did not converge for: slurm-226579.out
- `trifluoromethane_sulfonate_opt_freq\optimization_report.txt:130`: Optimization did not converge for: slurm-226585.out
