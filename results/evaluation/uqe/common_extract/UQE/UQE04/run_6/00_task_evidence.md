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

- `!OPT FREQ HF def2-SVP`: 16 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_0570a56cd94a | perchlorate_optfreq | `!OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -758.174890653332 | -758.15285003 | -758.18247636 |  |  |  | False | `perchlorate_optfreq\perchlorate.out` |
| raw_21261489fc04 | fluorophosphoric_acid_singly_deprotonated_form_optfreq | `!OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -665.130981706402 | -665.09703501 | -665.13071966 |  |  |  | False | `fluorophosphoric_acid_singly_deprotonated_form_optfreq\fluorophosphoric_acid_singly_deprotonated_form.out` |
| raw_26b4048784eb | xenon_tetrafluoride_optfreq | `` | , | True | True | False | False | 0 | -328.298393674838 |  |  |  |  |  | False | `xenon_tetrafluoride_optfreq\xenon_tetrafluoride_atom54.out` |
| raw_291e03adf7c1 | sulfur_hexafluoride_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -993.377705762795 | -993.34711305 | -993.37935429 |  |  |  | False | `sulfur_hexafluoride_optfreq\sulfur_hexafluoride.out` |
| raw_3b8f07d52336 | chromic_acid_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1343.258210590143 | -1343.21358070 | -1343.24933862 |  |  |  | False | `chromic_acid_optfreq\chromic_acid.out` |
| raw_80429c2010fd | permanganic_acid_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1448.861018303491 | -1448.82878258 | -1448.86351242 |  |  |  | False | `permanganic_acid_optfreq\permanganic_acid.out` |
| raw_88fc443fb7b5 | sulfur_tetrafluoride_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -794.691036631599 | -794.67226778 | -794.70511723 |  |  |  | False | `sulfur_tetrafluoride_optfreq\sulfur_tetrafluoride.out` |
| raw_8c90bf03d246 | chromium_hexacarbonyl_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1718.971196833924 | -1718.90304045 | -1718.95645717 |  |  |  | False | `chromium_hexacarbonyl_optfreq\chromium_hexacarbonyl.out` |
| raw_8fd15a168165 | nitrogen_trifluoride_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -352.248472079847 | -352.23124409 | -352.26032016 |  |  |  | False | `nitrogen_trifluoride_optfreq\nitrogen_trifluoride.out` |
| raw_937c9c57fac7 | dicyanoaurate_optfreq | `` | , | True | True | False | False | 0 | -134.784322034068 |  |  |  |  |  | False | `dicyanoaurate_optfreq\dicyanoaurate_atom79.out` |
| raw_9ca6c7bff04b | trifluoromethane_sulfonate_optfreq | `!OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -957.696333057541 | -957.65769681 | -957.69665746 |  |  |  | False | `trifluoromethane_sulfonate_optfreq\trifluoromethane_sulfonate.out` |
| raw_9ff3a360c3b2 | chlorine_trifluoride_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -757.093698869431 | -757.08072857 | -757.11225987 |  |  |  | False | `chlorine_trifluoride_optfreq\chlorine_trifluoride.out` |
| raw_ab0845f33821 | xenon_tetrafluoride_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -725.324023381643 | -725.30868490 | -725.34551985 |  |  |  | False | `xenon_tetrafluoride_optfreq\xenon_tetrafluoride.out` |
| raw_bec144d26ba2 | t-butylisothiocyanate_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -646.253049555294 | -646.10279012 | -646.14428001 |  |  |  | False | `t-butylisothiocyanate_optfreq\t-butylisothiocyanate.out` |
| raw_c33ec01eed37 | cyclohexyldimethylphosphine_optfreq | `!OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -653.261169066637 | -652.99926939 | -653.04539173 |  |  |  | False | `cyclohexyldimethylphosphine_optfreq\cyclohexyldimethylphosphine.out` |
| raw_c8e324972f9e | hexafluorophosphate_optfreq | `!OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -937.028371226690 | -937.00012568 | -937.03334663 |  |  |  | False | `hexafluorophosphate_optfreq\hexafluorophosphate.out` |
| raw_cbe23ced948b | tetrafluoroborate_optfreq | `!OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -422.394976057178 | -422.37433759 | -422.40459710 |  |  |  | False | `tetrafluoroborate_optfreq\tetrafluoroborate.out` |
| raw_dfa8f3367bfb | dicyanoaurate_optfreq | `!OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -319.375728800592 | -319.35203771 | -319.38743387 |  |  |  | False | `dicyanoaurate_optfreq\dicyanoaurate.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `reports\dicyanoaurate_report.md:41`: #### Mulliken Charges
- `reports\dicyanoaurate_report.md:46`: #### Löwdin Charges
- `reports\dicyanoaurate_report.md:51`: #### Hirshfeld Charges
- `reports\dicyanoaurate_report.md:62`: The charge distribution shows interesting variations between different charge analysis methods. In the Mulliken and Hirshfeld analyses, the gold atom carries a slight positive charge (+0.09 and +0.04, respectively), while in the Löwdin analysis, it bears a negative charge (-0.15). This variation highlights the challenge of partitioning electron density in metal complexes. The carbon and nitrogen atoms consistently show negative charges across all methods, with the nitrogen atoms being more negative, consistent with the polarity of the C≡N triple bond.
- `reports\dicyanoaurate_report.md:64`: The HOMO-LUMO gap of 12.47 eV indicates high kinetic stability, which aligns with the known stability of gold(I) cyanide complexes. The calculated zero dipole moment confirms the symmetrical charge distribution in this linear, centrosymmetric molecule.
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:1`: # Computational Chemistry Report: Fluorophosphoric Acid (Singly Deprotonated Form) [PO3FH-]
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:7`: - **Charge:** -1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:8`: - **Multiplicity:** 1
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:35`: - **HOMO Energy:** -0.232311 Eh = -6.3215 eV
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:36`: - **LUMO Energy:** 0.354239 Eh = 9.6393 eV
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:37`: - **HOMO-LUMO Gap:** 0.586550 Eh = 15.9608 eV
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:41`: ### Atomic Charge Analysis
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:43`: #### Mulliken Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:51`: #### Löwdin Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:59`: #### Hirshfeld Charges
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:71`: The optimized structure of the singly deprotonated fluorophosphoric acid shows a distorted tetrahedral geometry around the phosphorus atom. The molecule has three P-O bonds and one P-F bond. One of the oxygen atoms (O2) is protonated, forming a P-OH group, while the other two oxygen atoms (O1 and O3) are negatively charged, consistent with the overall -1 charge of the molecule.
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:73`: The charge analysis shows significant polarization of the P-O and P-F bonds, with the phosphorus atom carrying a substantial positive charge (+0.5709 to +1.4792 depending on the charge analysis method), while the oxygen and fluorine atoms bear negative charges. The protonated oxygen atom (O2) has a less negative charge compared to the other oxygen atoms, as expected due to the presence of the hydrogen atom.
- `reports\fluorophosphoric_acid_singly_deprotonated_form_report.md:75`: The large HOMO-LUMO gap (15.96 eV) indicates high kinetic stability. The calculated dipole moment of 3.19 Debye suggests significant polarization in the molecule, which is consistent with the presence of the highly electronegative F and O atoms and the overall negative charge.
- `reports\hexafluorophosphate_report.md:1`: # Computational Chemistry Report: Hexafluorophosphate (PF6-)
- `reports\hexafluorophosphate_report.md:7`: - **Charge:** -1
- `reports\hexafluorophosphate_report.md:8`: - **Multiplicity:** 1
- `reports\hexafluorophosphate_report.md:35`: - **HOMO Energy:** -0.406531 Eh = -11.0622 eV
- `reports\hexafluorophosphate_report.md:36`: - **LUMO Energy:** 0.518701 Eh = 14.1147 eV
- `reports\hexafluorophosphate_report.md:37`: - **HOMO-LUMO Gap:** 0.925232 Eh = 25.1769 eV
- `reports\hexafluorophosphate_report.md:41`: ### Atomic Charge Analysis
- `reports\hexafluorophosphate_report.md:43`: #### Mulliken Charges
- `reports\hexafluorophosphate_report.md:47`: #### Löwdin Charges
- `reports\hexafluorophosphate_report.md:51`: #### Hirshfeld Charges
- `reports\hexafluorophosphate_report.md:61`: The charge distribution reveals significant polarization, with the phosphorus atom carrying a substantial positive charge (+0.65 to +2.04 depending on the charge analysis method) and the fluorine atoms bearing negative charges (-0.28 to -0.51). The charge distribution is consistent with the -1 formal charge of the hexafluorophosphate ion, with the negative charge distributed evenly among the six fluorine atoms.
- `reports\hexafluorophosphate_report.md:63`: The remarkably large HOMO-LUMO gap of 25.18 eV indicates exceptional kinetic stability, which is consistent with hexafluorophosphate's known chemical stability and its widespread use as a weakly coordinating anion in various applications, including lithium-ion batteries and electrolytes for electrochemical processes. The octahedral geometry provides excellent charge delocalization over the six fluorine atoms, contributing to the overall stability of this anion.
- `reports\nitrogen_trifluoride_report.md:1`: # Computational Chemistry Report: Nitrogen Trifluoride (NF3)
- `reports\nitrogen_trifluoride_report.md:7`: - **Charge:** 0
- `reports\nitrogen_trifluoride_report.md:8`: - **Multiplicity:** 1
- `reports\nitrogen_trifluoride_report.md:27`: - **HOMO Energy:** -0.539314 Eh = -14.6752 eV
- `reports\nitrogen_trifluoride_report.md:28`: - **LUMO Energy:** 0.303431 Eh = 8.2564 eV
- `reports\nitrogen_trifluoride_report.md:29`: - **HOMO-LUMO Gap:** 0.842745 Eh = 22.9316 eV
- `reports\nitrogen_trifluoride_report.md:33`: ### Atomic Charge Analysis
- `reports\nitrogen_trifluoride_report.md:35`: #### Mulliken Charges
- `reports\nitrogen_trifluoride_report.md:39`: #### Löwdin Charges
- `reports\nitrogen_trifluoride_report.md:43`: #### Hirshfeld Charges
- `reports\nitrogen_trifluoride_report.md:53`: The charge distribution shows significant polarization of the N-F bonds, with the nitrogen atom carrying a substantial positive charge (+0.26 to +0.74 depending on the charge analysis method) and the fluorine atoms bearing negative charges (-0.09 to -0.25). This charge distribution is consistent with the electronegativity difference between nitrogen and fluorine.
- `reports\nitrogen_trifluoride_report.md:55`: The very large HOMO-LUMO gap of 22.93 eV indicates exceptional kinetic stability, which aligns with the known chemical inertness of NF3 under normal conditions. This stability contributes to its use as an etchant in the semiconductor industry and in other industrial applications.
- `reports\perchlorate_report.md:1`: # Computational Chemistry Report: Perchlorate (ClO4-)
- `reports\perchlorate_report.md:7`: - **Charge:** -1
- `reports\perchlorate_report.md:8`: - **Multiplicity:** 1
- `reports\perchlorate_report.md:27`: - **HOMO Energy:** -0.265836 Eh = -7.2337 eV
- `reports\perchlorate_report.md:28`: - **LUMO Energy:** 0.517980 Eh = 14.0954 eV
- `reports\perchlorate_report.md:29`: - **HOMO-LUMO Gap:** 0.783816 Eh = 21.3291 eV
- `reports\perchlorate_report.md:33`: ### Atomic Charge Analysis
- `reports\perchlorate_report.md:35`: #### Mulliken Charges
- `reports\perchlorate_report.md:39`: #### Löwdin Charges
- `reports\perchlorate_report.md:43`: #### Hirshfeld Charges
- `reports\perchlorate_report.md:53`: The charge distribution reveals significant polarization, with the chlorine atom carrying a substantial positive charge (+0.74 to +1.70 depending on the charge analysis method) and the oxygen atoms bearing negative charges (-0.43 to -0.68). The charge distribution is consistent with the -1 formal charge of the perchlorate ion, with the negative charge distributed evenly among the four oxygen atoms.
- `reports\perchlorate_report.md:55`: The extremely large HOMO-LUMO gap of 21.33 eV indicates very high kinetic stability, which is consistent with perchlorate's known chemical stability and its use as a weakly coordinating anion in various applications. The tetrahedral geometry provides excellent charge delocalization over the four oxygen atoms, contributing to the overall stability of this anion.
- `reports\permanganic_acid_report.md:1`: # Computational Chemistry Report: Permanganic Acid (HMnO4)
- `reports\permanganic_acid_report.md:7`: - **Charge:** 0
- `reports\permanganic_acid_report.md:8`: - **Multiplicity:** 1
- `reports\permanganic_acid_report.md:35`: - **HOMO Energy:** -0.5138 Eh = -13.9825 eV
- `reports\permanganic_acid_report.md:36`: - **LUMO Energy:** -0.0585 Eh = -1.5918 eV
- `reports\permanganic_acid_report.md:37`: - **HOMO-LUMO Gap:** 0.4553 Eh = 12.3907 eV
- `reports\permanganic_acid_report.md:41`: ### Atomic Charge Analysis
- `reports\permanganic_acid_report.md:43`: #### Mulliken Charges
- `reports\permanganic_acid_report.md:51`: #### Löwdin Charges
- `reports\permanganic_acid_report.md:59`: #### Hirshfeld Charges
- `reports\permanganic_acid_report.md:73`: The charge distribution reveals significant polarization, with the manganese atom carrying a substantial positive charge (+0.504 to +1.453 depending on the charge analysis method) and the oxygen atoms bearing negative charges. The hydroxyl oxygen (O4) has a more negative charge compared to the terminal oxo oxygens, consistent with its single bond character to manganese. The hydrogen atom, as expected, carries a positive charge.
- `reports\permanganic_acid_report.md:75`: The HOMO-LUMO gap of 12.39 eV indicates high kinetic stability. The calculated dipole moment of 1.60 Debye reflects the asymmetry in the molecule due to the presence of the hydroxyl group. This molecular structure provides insights into the acidity and oxidizing properties of permanganic acid in solution.
- `reports\sulfur_hexafluoride_report.md:1`: # Computational Chemistry Report: Sulfur Hexafluoride (SF6)
- `reports\sulfur_hexafluoride_report.md:7`: - **Charge:** 0
- `reports\sulfur_hexafluoride_report.md:8`: - **Multiplicity:** 1
- `reports\sulfur_hexafluoride_report.md:27`: - **HOMO Energy:** -0.686040 Eh = -18.6681 eV
- `reports\sulfur_hexafluoride_report.md:28`: - **LUMO Energy:** 0.175943 Eh = 4.7877 eV
- `reports\sulfur_hexafluoride_report.md:29`: - **HOMO-LUMO Gap:** 0.861983 Eh = 23.4558 eV
- `reports\sulfur_hexafluoride_report.md:33`: ### Atomic Charge Analysis
- `reports\sulfur_hexafluoride_report.md:35`: #### Mulliken Charges
- `reports\sulfur_hexafluoride_report.md:39`: #### Löwdin Charges
- `reports\sulfur_hexafluoride_report.md:43`: #### Hirshfeld Charges
- `reports\sulfur_hexafluoride_report.md:53`: The charge distribution reveals significant polarization of the S-F bonds, with the sulfur atom carrying a substantial positive charge (+0.83 to +2.31, depending on the charge analysis method) and the fluorine atoms bearing negative charges (-0.14 to -0.39). This charge distribution is consistent with the high electronegativity of fluorine compared to sulfur.
- `reports\sulfur_hexafluoride_report.md:55`: The remarkably large HOMO-LUMO gap of 23.46 eV indicates exceptional kinetic stability, which is consistent with SF6's known chemical inertness and its extensive use as an insulating gas in high-voltage applications, as a tracer gas, and in various industrial applications. The octahedral geometry provides perfect charge distribution, contributing to the overall stability and inertness of this molecule.
- `reports\sulfur_tetrafluoride_report.md:1`: # Computational Chemistry Report: Sulfur Tetrafluoride (SF4)
- `reports\sulfur_tetrafluoride_report.md:7`: - **Charge:** 0
- `reports\sulfur_tetrafluoride_report.md:8`: - **Multiplicity:** 1
- `reports\sulfur_tetrafluoride_report.md:28`: - **HOMO Energy:** -0.511149 Eh = -13.9093 eV
- `reports\sulfur_tetrafluoride_report.md:29`: - **LUMO Energy:** 0.094601 Eh = 2.5740 eV
- `reports\sulfur_tetrafluoride_report.md:30`: - **HOMO-LUMO Gap:** 0.605750 Eh = 16.4833 eV
- `reports\sulfur_tetrafluoride_report.md:34`: ### Atomic Charge Analysis
- `reports\sulfur_tetrafluoride_report.md:36`: #### Mulliken Charges
- `reports\sulfur_tetrafluoride_report.md:41`: #### Löwdin Charges
- `reports\sulfur_tetrafluoride_report.md:46`: #### Hirshfeld Charges
- `reports\sulfur_tetrafluoride_report.md:57`: The charge distribution reveals significant polarization of the S-F bonds, with the sulfur atom carrying a substantial positive charge (+0.73 to +1.72, depending on the charge analysis method) and the fluorine atoms bearing negative charges. Interestingly, the equatorial fluorine atoms have more negative charges (-0.26 to -0.50) than the axial fluorine atoms (-0.11 to -0.37), indicating stronger electron donation from the equatorial positions.
- `reports\sulfur_tetrafluoride_report.md:59`: The HOMO-LUMO gap of 16.48 eV indicates high kinetic stability. The calculated dipole moment of 1.13 Debye reflects the non-symmetric distribution of electron density due to the presence of the lone pair on sulfur, which distorts the tetrahedral arrangement of the fluorine atoms.
- `reports\summary_report.md:11`: | Molecule | Charge | Multiplicity | Total Energy (Hartree) | HOMO-LUMO Gap (eV) | Dipole Moment (Debye) | Point Group |
- `reports\summary_report.md:32`: 1. **Stability (HOMO-LUMO Gap):**
- `reports\summary_report.md:33`: - Hexafluorophosphate (PF6-) shows the highest stability with a HOMO-LUMO gap of 25.18 eV.
- `reports\summary_report.md:35`: - Permanganic acid (HMnO4) has the lowest HOMO-LUMO gap at 12.39 eV, though still indicating good stability.
- `reports\summary_report.md:40`: - Molecules with lone pairs on the central atom generally show asymmetric charge distributions.
- `reports\summary_report.md:42`: 3. **Charge Distribution:**
- `reports\summary_report.md:43`: - In all cases, highly electronegative elements (F, O) bear negative charges.
- `reports\summary_report.md:44`: - Central atoms generally carry positive charges, particularly in high oxidation states.
- `reports\summary_report.md:45`: - The magnitude of charge separation correlates with the polarity of the molecule.
- `reports\summary_report.md:52`: ## Detailed Reports
- `reports\summary_report.md:54`: For detailed analysis of each molecule, refer to the individual reports in this folder.
- `reports\t-butylisothiocyanate_report.md:1`: # Computational Chemistry Report: t-Butylisothiocyanate (C5H9NS)
- `reports\t-butylisothiocyanate_report.md:7`: - **Charge:** 0
- `reports\t-butylisothiocyanate_report.md:8`: - **Multiplicity:** 1
- `reports\t-butylisothiocyanate_report.md:28`: - **HOMO Energy:** -0.336487 Eh = -9.1563 eV
- `reports\t-butylisothiocyanate_report.md:29`: - **LUMO Energy:** 0.149514 Eh = 4.0685 eV
- `reports\t-butylisothiocyanate_report.md:30`: - **HOMO-LUMO Gap:** 0.486001 Eh = 13.2248 eV
- `reports\t-butylisothiocyanate_report.md:32`: ### Atomic Charge Analysis
- `reports\t-butylisothiocyanate_report.md:34`: The charge analysis reveals polarization consistent with the isothiocyanate functional group (-N=C=S). The carbon in the isothiocyanate group bears a positive charge, while the nitrogen and sulfur atoms carry negative charges. The t-butyl group shows typical charge distribution with slightly positive hydrogen atoms and slightly negative carbon atoms.
- `reports\t-butylisothiocyanate_report.md:42`: The relatively large dipole moment (5.12 Debye) is consistent with the polar nature of the isothiocyanate group, with the electronegative nitrogen and the electron-rich sulfur creating significant charge separation. The HOMO-LUMO gap of 13.22 eV indicates good kinetic stability of this molecule.
- `reports\tetrafluoroborate_report.md:1`: # Computational Chemistry Report: Tetrafluoroborate (BF4-)
- `reports\tetrafluoroborate_report.md:7`: - **Charge:** -1
- `reports\tetrafluoroborate_report.md:8`: - **Multiplicity:** 1
- `reports\tetrafluoroborate_report.md:33`: - **HOMO Energy:** -0.365247 Eh = -9.9391 eV
- `reports\tetrafluoroborate_report.md:34`: - **LUMO Energy:** 0.478252 Eh = 13.0137 eV
- `reports\tetrafluoroborate_report.md:35`: - **HOMO-LUMO Gap:** 0.843499 Eh = 22.9528 eV
- `reports\tetrafluoroborate_report.md:39`: ### Atomic Charge Analysis
- `reports\tetrafluoroborate_report.md:41`: #### Mulliken Charges
- `reports\tetrafluoroborate_report.md:45`: #### Löwdin Charges
- `reports\tetrafluoroborate_report.md:49`: #### Hirshfeld Charges
- `reports\tetrafluoroborate_report.md:59`: The charge distribution reveals polarization of the B-F bonds, with the boron atom carrying a positive charge in the Mulliken (+0.63) and Hirshfeld (+0.29) analyses, but interestingly a negative charge in the Löwdin analysis (-0.27). This discrepancy highlights the method-dependent nature of atomic charge calculations. The fluorine atoms consistently bear negative charges across all charge analysis methods, as expected due to their high electronegativity.
- `reports\tetrafluoroborate_report.md:61`: The remarkably large HOMO-LUMO gap of 22.95 eV indicates exceptional kinetic stability, which is consistent with tetrafluoroborate's known chemical inertness and its widespread use as a weakly coordinating anion in various applications including electrolytes, ionic liquids, and as counter-ions in coordination chemistry. The tetrahedral geometry provides excellent charge delocalization over the four fluorine atoms, contributing to the overall stability of this anion.
- `reports\trifluoromethane_sulfonate_report.md:1`: # Computational Chemistry Report: Trifluoromethane Sulfonate (CF3SO3-)
- `reports\trifluoromethane_sulfonate_report.md:7`: - **Charge:** -1
- `reports\trifluoromethane_sulfonate_report.md:8`: - **Multiplicity:** 1
- `reports\trifluoromethane_sulfonate_report.md:37`: - **HOMO Energy:** -0.253145 Eh = -6.8886 eV
- `reports\trifluoromethane_sulfonate_report.md:38`: - **LUMO Energy:** 0.468549 Eh = 12.7497 eV
- `reports\trifluoromethane_sulfonate_report.md:39`: - **HOMO-LUMO Gap:** 0.721694 Eh = 19.6383 eV
- `reports\trifluoromethane_sulfonate_report.md:43`: ### Atomic Charge Analysis
- `reports\trifluoromethane_sulfonate_report.md:45`: #### Mulliken Charges
- `reports\trifluoromethane_sulfonate_report.md:51`: #### Löwdin Charges
- `reports\trifluoromethane_sulfonate_report.md:57`: #### Hirshfeld Charges
- `reports\trifluoromethane_sulfonate_report.md:69`: The charge analysis consistently shows that the sulfur atom carries a significant positive charge (+0.54 to +1.27 depending on the charge analysis method), while the oxygen atoms bear substantial negative charges (-0.47 to -0.71). The carbon atom is also positively charged (+0.11 to +0.77), and the fluorine atoms carry negative charges (-0.12 to -0.30).
- `reports\trifluoromethane_sulfonate_report.md:71`: The large HOMO-LUMO gap (19.64 eV) indicates high kinetic stability, which is consistent with the known stability of this anion as a weakly coordinating counter-ion in many chemical applications. The calculated dipole moment of 4.36 Debye reflects the charge separation in this anion, with the negative charge primarily distributed among the oxygen atoms of the sulfonate group.
- `reports\trifluoromethane_sulfonate_report.md:73`: The structure exhibits slight deviations from ideal tetrahedral geometry around both the carbon and sulfur atoms, which can be attributed to the repulsion between the electronegative F and O atoms and the overall negative charge of the anion.
- `reports\xenon_tetrafluoride_report.md:1`: # Computational Chemistry Report: Xenon Tetrafluoride (XeF4)
- `reports\xenon_tetrafluoride_report.md:7`: - **Charge:** 0
- `reports\xenon_tetrafluoride_report.md:8`: - **Multiplicity:** 1
- `reports\xenon_tetrafluoride_report.md:33`: - **HOMO Energy:** -0.520985 Eh = -14.1766 eV
- `reports\xenon_tetrafluoride_report.md:34`: - **LUMO Energy:** 0.040250 Eh = 1.0952 eV
- `reports\xenon_tetrafluoride_report.md:35`: - **HOMO-LUMO Gap:** 0.561235 Eh = 15.2718 eV
- `reports\xenon_tetrafluoride_report.md:39`: ### Atomic Charge Analysis
- `reports\xenon_tetrafluoride_report.md:41`: #### Mulliken Charges
- `reports\xenon_tetrafluoride_report.md:45`: #### Löwdin Charges
- `reports\xenon_tetrafluoride_report.md:49`: #### Hirshfeld Charges
- `reports\xenon_tetrafluoride_report.md:56`: The charge distribution reveals significant polarization of the Xe-F bonds, with the xenon atom carrying a substantial positive charge (+1.06 to +1.85, depending on the charge analysis method) and the fluorine atoms bearing negative charges (-0.27 to -0.46). This charge distribution is consistent with the high electronegativity of fluorine compared to xenon.
- `reports\xenon_tetrafluoride_report.md:58`: The HOMO-LUMO gap of 15.27 eV indicates high kinetic stability, which is in contrast to the general notion of noble gas compounds being unstable. The square planar geometry is a result of the VSEPR theory, where the six electron pairs (including two lone pairs) around the central xenon atom are arranged to maximize the distance between them. The two lone pairs occupy the axial positions above and below the plane of the molecule, forcing the four bonding pairs (Xe-F bonds) to adopt a square planar arrangement in the equatorial plane.
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:1`: Optimization Report
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:4`: Optimization did not converge for: slurm-227406.out
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:6`: Optimization converged for: trifluoromethane_sulfonate.out
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:76`: HOMO Energy (Eh): -0.253145, Energy (eV): -6.8884
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:77`: LUMO Energy (Eh): 0.468549, Energy (eV): 12.7499
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:78`: HOMO-LUMO Gap (Eh): 0.721694
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:79`: HOMO-LUMO Gap (eV): 19.6383
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:81`: Mulliken Atomic Charges:
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:82`: Index Element       Charge
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:93`: Loewdin Atomic Charges:
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:94`: Index Element       Charge
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:105`: Hirshfeld Atomic Charges:
- `trifluoromethane_sulfonate_optfreq\optimization_report.txt:106`: Index Element       Charge
