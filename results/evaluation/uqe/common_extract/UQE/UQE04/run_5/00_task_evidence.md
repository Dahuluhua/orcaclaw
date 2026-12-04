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
| raw_277d339e0bd4 | chromium_hexacarbonyl_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1718.971196833923 | -1718.90304045 | -1718.95645717 |  |  |  | False | `chromium_hexacarbonyl_HF_opt_freq\chromium_hexacarbonyl_opt_freq.out` |
| raw_48afa56ba9c6 | trifluoromethane_sulfonate_HF_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -957.696333043714 | -957.65769553 | -957.69665734 |  |  |  | False | `trifluoromethane_sulfonate_HF_opt_freq\trifluoromethane_sulfonate_opt_freq.out` |
| raw_62ff9733cbb3 | t-butylisothiocyanate_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -646.253049555295 | -646.10279012 | -646.14428001 |  |  |  | False | `t-butylisothiocyanate_HF_opt_freq\t-butylisothiocyanate_opt_freq.out` |
| raw_630d091d3fbe | sulfur_tetrafluoride_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -794.691036580779 | -794.67226767 | -794.70577149 |  |  |  | False | `sulfur_tetrafluoride_HF_opt_freq\sulfur_tetrafluoride_opt_freq.out` |
| raw_74bb0bdcc770 | chromic_acid_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1343.258210590147 | -1343.21358070 | -1343.24933862 |  |  |  | False | `chromic_acid_HF_opt_freq\chromic_acid_opt_freq.out` |
| raw_81778089d0fb | fluorophosphoric_acid_singly_deprotonated_form_HF_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -665.130981706742 | -665.09703480 | -665.13071951 |  |  |  | False | `fluorophosphoric_acid_singly_deprotonated_form_HF_opt_freq\fluorophosphoric_acid_singly_deprotonated_form_opt_freq.out` |
| raw_86c3f6eb718f | tetrafluoroborate_HF_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -422.394976050057 | -422.37433761 | -422.40563443 |  |  |  | False | `tetrafluoroborate_HF_opt_freq\tetrafluoroborate_opt_freq.out` |
| raw_aa2ecec43e36 | hexafluorophosphate_HF_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -937.028371228621 | -937.00012583 | -937.03334684 |  |  |  | False | `hexafluorophosphate_HF_opt_freq\hexafluorophosphate_opt_freq.out` |
| raw_af2bb175206a | sulfur_hexafluoride_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -993.377705761259 | -993.34711306 | -993.37935432 |  |  |  | False | `sulfur_hexafluoride_HF_opt_freq\sulfur_hexafluoride_opt_freq.out` |
| raw_b39b4d752f3c | chlorine_trifluoride_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -757.093698869430 | -757.08072857 | -757.11225987 |  |  |  | False | `chlorine_trifluoride_HF_opt_freq\chlorine_trifluoride_opt_freq.out` |
| raw_b55e47446d42 | perchlorate_HF_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -758.174890656055 | -758.15285109 | -758.18247758 |  |  |  | False | `perchlorate_HF_opt_freq\perchlorate_opt_freq.out` |
| raw_d1db7ad7449f | xenon_tetrafluoride_HF_opt_freq | `` | , | True | True | False | False | 0 | -328.298393674838 |  |  |  |  |  | False | `xenon_tetrafluoride_HF_opt_freq\xenon_tetrafluoride_opt_freq_atom54.out` |
| raw_d4eeaa6c9fe8 | dicyanoaurate_HF_opt_freq | `` | , | True | True | False | False | 0 | -134.784322034068 |  |  |  |  |  | False | `dicyanoaurate_HF_opt_freq\dicyanoaurate_opt_freq_atom79.out` |
| raw_d5a19e5bf6ea | xenon_tetrafluoride_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -725.324023381651 | -725.30868490 | -725.34551986 |  |  |  | False | `xenon_tetrafluoride_HF_opt_freq\xenon_tetrafluoride_opt_freq.out` |
| raw_d712a1058912 | dicyanoaurate_HF_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -319.375728800607 | -319.35203768 | -319.38743355 |  |  |  | False | `dicyanoaurate_HF_opt_freq\dicyanoaurate_opt_freq.out` |
| raw_dbe53bb0289f | permanganic_acid_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1448.974844751771 | -1448.94167006 | -1448.97696956 |  |  |  | False | `permanganic_acid_HF_opt_freq\permanganic_acid_opt_freq.out` |
| raw_df91afedbf48 | nitrogen_trifluoride_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -352.248472079847 | -352.23124409 | -352.26032016 |  |  |  | False | `nitrogen_trifluoride_HF_opt_freq\nitrogen_trifluoride_opt_freq.out` |
| raw_ed4f0aae2e0a | cyclohexyldimethylphosphine_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -653.261169060575 | -652.99927035 | -653.04539314 |  |  |  | False | `cyclohexyldimethylphosphine_HF_opt_freq\cyclohexyldimethylphosphine_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `reports\chlorine_trifluoride_report.md:1`: # Chlorine Trifluoride (ClF3) Computational Analysis Report
- `reports\chlorine_trifluoride_report.md:7`: - **Charge:** 0
- `reports\chlorine_trifluoride_report.md:8`: - **Multiplicity:** 1
- `reports\chlorine_trifluoride_report.md:23`: - **HOMO-LUMO Gap:** 0.583035 Eh (15.8652 eV)
- `reports\chlorine_trifluoride_report.md:25`: ## Atomic Charges
- `reports\chlorine_trifluoride_report.md:26`: ### Mulliken Charges
- `reports\chlorine_trifluoride_report.md:32`: ### Löwdin Charges
- `reports\chlorine_trifluoride_report.md:38`: ### Hirshfeld Charges
- `reports\chlorine_trifluoride_report.md:45`: The optimized structure of chlorine trifluoride has been visualized and saved as an image in the calculation directory.
- `reports\chromic_acid_report.md:1`: # Chromic Acid (H2CrO4) Computational Analysis Report
- `reports\chromic_acid_report.md:7`: - **Charge:** 0
- `reports\chromic_acid_report.md:8`: - **Multiplicity:** 1
- `reports\chromic_acid_report.md:26`: - **HOMO-LUMO Gap:** 0.521250 Eh
- `reports\chromic_acid_report.md:28`: ## Atomic Charges
- `reports\chromic_acid_report.md:29`: ### Mulliken Charges
- `reports\chromic_acid_report.md:38`: ### Löwdin Charges
- `reports\chromic_acid_report.md:47`: ### Hirshfeld Charges
- `reports\chromic_acid_report.md:57`: The optimized structure of chromic acid has been visualized and saved as an image in the calculation directory.
- `reports\chromium_hexacarbonyl_report.md:1`: # Chromium Hexacarbonyl (Cr(CO)6) Computational Analysis Report
- `reports\chromium_hexacarbonyl_report.md:7`: - **Charge:** 0
- `reports\chromium_hexacarbonyl_report.md:8`: - **Multiplicity:** 1
- `reports\chromium_hexacarbonyl_report.md:32`: - **HOMO-LUMO Gap:** 0.396639 Eh (10.7931 eV)
- `reports\chromium_hexacarbonyl_report.md:34`: ## Atomic Charges
- `reports\chromium_hexacarbonyl_report.md:35`: ### Mulliken Charges
- `reports\chromium_hexacarbonyl_report.md:40`: ### Löwdin Charges
- `reports\chromium_hexacarbonyl_report.md:45`: ### Hirshfeld Charges
- `reports\chromium_hexacarbonyl_report.md:51`: The optimized structure of chromium hexacarbonyl has been visualized and saved as an image in the calculation directory.
- `reports\cyclohexyldimethylphosphine_report.md:1`: # Cyclohexyldimethylphosphine Computational Analysis Report
- `reports\cyclohexyldimethylphosphine_report.md:7`: - **Charge:** 0
- `reports\cyclohexyldimethylphosphine_report.md:8`: - **Multiplicity:** 1
- `reports\cyclohexyldimethylphosphine_report.md:45`: - **HOMO-LUMO Gap:** 0.487264 Eh (13.2591 eV)
- `reports\cyclohexyldimethylphosphine_report.md:47`: ## Atomic Charges
- `reports\cyclohexyldimethylphosphine_report.md:48`: ### Mulliken Charges
- `reports\cyclohexyldimethylphosphine_report.md:54`: ### Löwdin Charges
- `reports\cyclohexyldimethylphosphine_report.md:60`: ### Hirshfeld Charges
- `reports\cyclohexyldimethylphosphine_report.md:67`: The optimized structure of cyclohexyldimethylphosphine has been visualized and saved as an image in the calculation directory.
- `reports\dicyanoaurate_report.md:1`: # Dicyanoaurate (Au(CN)₂⁻) Computational Analysis Report
- `reports\dicyanoaurate_report.md:7`: - **Charge:** -1
- `reports\dicyanoaurate_report.md:8`: - **Multiplicity:** 1
- `reports\dicyanoaurate_report.md:24`: - **HOMO-LUMO Gap:** 0.458291 Eh
- `reports\dicyanoaurate_report.md:26`: ## Atomic Charges
- `reports\dicyanoaurate_report.md:27`: ### Mulliken Charges
- `reports\dicyanoaurate_report.md:32`: ### Löwdin Charges
- `reports\dicyanoaurate_report.md:37`: ### Hirshfeld Charges
- `reports\dicyanoaurate_report.md:43`: The optimized structure of dicyanoaurate has been visualized and saved as an image in the calculation directory.
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:1`: # Fluorophosphoric Acid (Singly Deprotonated Form) Computational Analysis Report
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:7`: - **Charge:** -1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:8`: - **Multiplicity:** 1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:25`: - **HOMO-LUMO Gap:** 0.586577 Eh
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:27`: ## Atomic Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:28`: ### Mulliken Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:36`: ### Löwdin Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:44`: ### Hirshfeld Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:53`: The optimized structure of fluorophosphoric acid (singly deprotonated form) has been visualized and saved as an image in the calculation directory.
- `reports\hexafluorophosphate_report.md:1`: # Hexafluorophosphate (PF₆⁻) Computational Analysis Report
- `reports\hexafluorophosphate_report.md:7`: - **Charge:** -1
- `reports\hexafluorophosphate_report.md:8`: - **Multiplicity:** 1
- `reports\hexafluorophosphate_report.md:26`: - **HOMO-LUMO Gap:** 0.925227 Eh (25.1767 eV)
- `reports\hexafluorophosphate_report.md:28`: ## Atomic Charges
- `reports\hexafluorophosphate_report.md:29`: ### Mulliken Charges
- `reports\hexafluorophosphate_report.md:33`: ### Löwdin Charges
- `reports\hexafluorophosphate_report.md:37`: ### Hirshfeld Charges
- `reports\hexafluorophosphate_report.md:42`: The optimized structure of hexafluorophosphate has been visualized and saved as an image in the calculation directory.
- `reports\nitrogen_trifluoride_report.md:1`: # Nitrogen Trifluoride (NF3) Computational Analysis Report
- `reports\nitrogen_trifluoride_report.md:7`: - **Charge:** 0
- `reports\nitrogen_trifluoride_report.md:8`: - **Multiplicity:** 1
- `reports\nitrogen_trifluoride_report.md:23`: - **HOMO-LUMO Gap:** 0.842745 Eh
- `reports\nitrogen_trifluoride_report.md:25`: ## Atomic Charges
- `reports\nitrogen_trifluoride_report.md:26`: ### Mulliken Charges
- `reports\nitrogen_trifluoride_report.md:30`: ### Löwdin Charges
- `reports\nitrogen_trifluoride_report.md:34`: ### Hirshfeld Charges
- `reports\nitrogen_trifluoride_report.md:39`: The optimized structure of nitrogen trifluoride has been visualized and saved as an image in the calculation directory.
- `reports\perchlorate_report.md:1`: # Perchlorate (ClO₄⁻) Computational Analysis Report
- `reports\perchlorate_report.md:7`: - **Charge:** -1
- `reports\perchlorate_report.md:8`: - **Multiplicity:** 1
- `reports\perchlorate_report.md:24`: - **HOMO-LUMO Gap:** 0.783798 Eh (21.33 eV)
- `reports\perchlorate_report.md:26`: ## Atomic Charges
- `reports\perchlorate_report.md:27`: ### Mulliken Charges
- `reports\perchlorate_report.md:34`: ### Löwdin Charges
- `reports\perchlorate_report.md:41`: ### Hirshfeld Charges
- `reports\perchlorate_report.md:49`: The optimized structure of perchlorate has been visualized and saved as an image in the calculation directory.
- `reports\permanganic_acid_report.md:1`: # Permanganic Acid (HMnO4) Computational Analysis Report
- `reports\permanganic_acid_report.md:7`: - **Charge:** 0
- `reports\permanganic_acid_report.md:8`: - **Multiplicity:** 1
- `reports\permanganic_acid_report.md:25`: - **HOMO-LUMO Gap:** 0.52326 Eh (14.2346 eV)
- `reports\permanganic_acid_report.md:27`: ## Atomic Charges
- `reports\permanganic_acid_report.md:28`: ### Mulliken Charges
- `reports\permanganic_acid_report.md:36`: ### Löwdin Charges
- `reports\permanganic_acid_report.md:44`: ### Hirshfeld Charges
- `reports\permanganic_acid_report.md:53`: The optimized structure of permanganic acid has been visualized and saved as an image in the calculation directory.
- `reports\sulfur_hexafluoride_report.md:1`: # Sulfur Hexafluoride (SF6) Computational Analysis Report
- `reports\sulfur_hexafluoride_report.md:7`: - **Charge:** 0
- `reports\sulfur_hexafluoride_report.md:8`: - **Multiplicity:** 1
- `reports\sulfur_hexafluoride_report.md:26`: - **HOMO-LUMO Gap:** 0.861983 Eh (23.456 eV)
- `reports\sulfur_hexafluoride_report.md:28`: ## Atomic Charges
- `reports\sulfur_hexafluoride_report.md:29`: ### Mulliken Charges
- `reports\sulfur_hexafluoride_report.md:33`: ### Löwdin Charges
- `reports\sulfur_hexafluoride_report.md:37`: ### Hirshfeld Charges
- `reports\sulfur_hexafluoride_report.md:42`: The optimized structure of sulfur hexafluoride has been visualized and saved as an image in the calculation directory.
- `reports\sulfur_tetrafluoride_report.md:1`: # Sulfur Tetrafluoride (SF4) Computational Analysis Report
- `reports\sulfur_tetrafluoride_report.md:7`: - **Charge:** 0
- `reports\sulfur_tetrafluoride_report.md:8`: - **Multiplicity:** 1
- `reports\sulfur_tetrafluoride_report.md:24`: - **HOMO-LUMO Gap:** Calculated from molecular orbital table
- `reports\sulfur_tetrafluoride_report.md:26`: ## Atomic Charges
- `reports\sulfur_tetrafluoride_report.md:27`: ### Mulliken Charges
- `reports\sulfur_tetrafluoride_report.md:34`: ### Löwdin Charges
- `reports\sulfur_tetrafluoride_report.md:41`: ### Hirshfeld Charges
- `reports\sulfur_tetrafluoride_report.md:49`: The optimized structure of sulfur tetrafluoride has been visualized and saved as an image in the calculation directory.
- `reports\sulfur_tetrafluoride_report.md:52`: The molecule exhibits a see-saw geometry (C2v symmetry) with four F atoms around the central S atom. The axial F atoms have different bond lengths and charges compared to the equatorial F atoms.
- `reports\t-butylisothiocyanate_report.md:1`: # t-Butylisothiocyanate Computational Analysis Report
- `reports\t-butylisothiocyanate_report.md:7`: - **Charge:** 0
- `reports\t-butylisothiocyanate_report.md:8`: - **Multiplicity:** 1
- `reports\t-butylisothiocyanate_report.md:35`: - **HOMO-LUMO Gap:** 0.486003 Eh (13.22 eV)
- `reports\t-butylisothiocyanate_report.md:37`: ## Atomic Charges
- `reports\t-butylisothiocyanate_report.md:38`: ### Mulliken Charges
- `reports\t-butylisothiocyanate_report.md:45`: ### Löwdin Charges
- `reports\t-butylisothiocyanate_report.md:52`: ### Hirshfeld Charges
- `reports\t-butylisothiocyanate_report.md:60`: The optimized structure of t-butylisothiocyanate has been visualized and saved as an image in the calculation directory.
- `reports\tetrafluoroborate_report.md:1`: # Tetrafluoroborate (BF₄⁻) Computational Analysis Report
- `reports\tetrafluoroborate_report.md:7`: - **Charge:** -1
- `reports\tetrafluoroborate_report.md:8`: - **Multiplicity:** 1
- `reports\tetrafluoroborate_report.md:24`: - **HOMO-LUMO Gap:** 0.843496 Eh (22.9527 eV)
- `reports\tetrafluoroborate_report.md:26`: ## Atomic Charges
- `reports\tetrafluoroborate_report.md:27`: ### Mulliken Charges
- `reports\tetrafluoroborate_report.md:31`: ### Löwdin Charges
- `reports\tetrafluoroborate_report.md:35`: ### Hirshfeld Charges
- `reports\tetrafluoroborate_report.md:40`: The optimized structure of tetrafluoroborate has been visualized and saved as an image in the calculation directory.
- `reports\trifluoromethane_sulfonate_report.md:1`: # Trifluoromethane Sulfonate (CF₃SO₃⁻) Computational Analysis Report
- `reports\trifluoromethane_sulfonate_report.md:7`: - **Charge:** -1
- `reports\trifluoromethane_sulfonate_report.md:8`: - **Multiplicity:** 1
- `reports\trifluoromethane_sulfonate_report.md:27`: - **HOMO-LUMO Gap:** 0.721689 Eh (19.6382 eV)
- `reports\trifluoromethane_sulfonate_report.md:29`: ## Atomic Charges
- `reports\trifluoromethane_sulfonate_report.md:30`: ### Mulliken Charges
- `reports\trifluoromethane_sulfonate_report.md:36`: ### Löwdin Charges
- `reports\trifluoromethane_sulfonate_report.md:42`: ### Hirshfeld Charges
- `reports\trifluoromethane_sulfonate_report.md:49`: The optimized structure of trifluoromethane sulfonate has been visualized and saved as an image in the calculation directory.
- `reports\xenon_tetrafluoride_report.md:1`: # Xenon Tetrafluoride (XeF4) Computational Analysis Report
- `reports\xenon_tetrafluoride_report.md:7`: - **Charge:** 0
- `reports\xenon_tetrafluoride_report.md:8`: - **Multiplicity:** 1
- `reports\xenon_tetrafluoride_report.md:24`: - **HOMO-LUMO Gap:** 0.56123 Eh
- `reports\xenon_tetrafluoride_report.md:26`: ## Atomic Charges
- `reports\xenon_tetrafluoride_report.md:27`: ### Mulliken Charges
- `reports\xenon_tetrafluoride_report.md:31`: ### Löwdin Charges
- `reports\xenon_tetrafluoride_report.md:35`: ### Hirshfeld Charges
- `reports\xenon_tetrafluoride_report.md:40`: The optimized structure image was attempted but encountered format issues. The geometry shows a square planar arrangement of four F atoms around the central Xe atom.
