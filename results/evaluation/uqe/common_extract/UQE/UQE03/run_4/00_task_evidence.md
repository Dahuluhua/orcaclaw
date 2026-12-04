# Deterministic artifact evidence: UQE03

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 3. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 3/3 |
| SCF convergence marker | 3/3 |
| geometry optimization convergence | 3/3 |
| frequency block | 3/3 |
| final energy | 3/3 |
| enthalpy | 3/3 |
| Gibbs free energy | 3/3 |
| MO table | 3/3 |
| Mulliken charges | 3/3 |
| Loewdin charges | 3/3 |
| Hirshfeld charges | 3/3 |
| TDDFT excited states | 0/3 |
| fosc(P2) table | 0/3 |

## Input methods observed

- `! OPT FREQ HF def2-SVP`: 3 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_2fcd1a3a7acf | chlorine_trifluoride_opt_freq_hf | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -757.093698869316 | -757.08072857 | -757.11225987 |  |  |  | False | `chlorine_trifluoride_opt_freq_hf\chlorine_trifluoride.out` |
| raw_83af0ef1a344 | fluorophosphoric_acid_opt_freq_hf | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -665.130981668370 | -665.09703369 | -665.13071678 |  |  |  | False | `fluorophosphoric_acid_opt_freq_hf\fluorophosphoric_acid.out` |
| raw_f8784edbde93 | cr_hexacarbonyl_opt_freq_hf | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1718.971196789669 | -1718.90304081 | -1718.95946038 |  |  |  | False | `cr_hexacarbonyl_opt_freq_hf\cr_hexacarbonyl.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `chlorine_trifluoride_opt_freq_hf\chlorine_trifluoride_final_report.md:1`: # Chlorine Trifluoride - Computational Analysis Report
- `chlorine_trifluoride_opt_freq_hf\chlorine_trifluoride_final_report.md:104`: ## Section 5: Atomic Charge Analysis
- `chlorine_trifluoride_opt_freq_hf\chlorine_trifluoride_final_report.md:105`: Key: HIRSHFELD ANALYSIS
- `chlorine_trifluoride_opt_freq_hf\chlorine_trifluoride_final_report.md:110`: ATOM     CHARGE      SPIN
- `chlorine_trifluoride_opt_freq_hf\chlorine_trifluoride_final_report.md:119`: LOEWDIN ATOMIC CHARGES and HIRSHFELD ANALYSIS are included above.
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:1`: Optimization Report
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:4`: Optimization did not converge for: slurm-227286.out
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:6`: Optimization converged for: chlorine_trifluoride.out
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:84`: HOMO Energy (Eh): -0.536689, Energy (eV): -14.6041
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:85`: LUMO Energy (Eh): 0.046346, Energy (eV): 1.2611
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:86`: HOMO-LUMO Gap (Eh): 0.583035
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:87`: HOMO-LUMO Gap (eV): 15.8652
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:89`: Mulliken Atomic Charges:
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:90`: Index Element       Charge
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:97`: Loewdin Atomic Charges:
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:98`: Index Element       Charge
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:105`: Hirshfeld Atomic Charges:
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:106`: Index Element       Charge
- `chlorine_trifluoride_opt_freq_hf\optimization_report.txt:114`: Optimization did not converge for: slurm-227292.out
- `cr_hexacarbonyl_opt_freq_hf\cr_hexacarbonyl_final_report.md:1`: # Chromium Hexacarbonyl - Computational Analysis Report
- `cr_hexacarbonyl_opt_freq_hf\cr_hexacarbonyl_final_report.md:11`: Multiplicity       :   1
- `cr_hexacarbonyl_opt_freq_hf\cr_hexacarbonyl_final_report.md:249`: ## Section 5: Atomic Charge Analysis
- `cr_hexacarbonyl_opt_freq_hf\cr_hexacarbonyl_final_report.md:250`: Key: LOEWDIN ATOMIC CHARGES
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:1`: Optimization Report
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:4`: Optimization did not converge for: slurm-227285.out
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:6`: Optimization converged for: cr_hexacarbonyl.out
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:232`: HOMO Energy (Eh): -0.321529, Energy (eV): -8.7492
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:233`: LUMO Energy (Eh): 0.075096, Energy (eV): 2.0435
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:234`: HOMO-LUMO Gap (Eh): 0.396625
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:235`: HOMO-LUMO Gap (eV): 10.7927
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:237`: Mulliken Atomic Charges:
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:238`: Index Element       Charge
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:254`: Loewdin Atomic Charges:
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:255`: Index Element       Charge
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:271`: Hirshfeld Atomic Charges:
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:272`: Index Element       Charge
- `cr_hexacarbonyl_opt_freq_hf\optimization_report.txt:289`: Optimization did not converge for: slurm-227291.out
- `final_summary_report.md:2`: # Summary Report: Computational Analysis of Three Molecules
- `final_summary_report.md:5`: This report presents a comparative computational analysis of three molecules: Chromium(0) hexacarbonyl, Chlorine trifluoride, and deprotonated Fluorophosphoric acid. Geometry optimizations and property calculations were performed using Hartree-Fock (HF) with the def2-SVP basis set. Key properties such as total energy, point group, dipole moment, and HOMO-LUMO gap were extracted and compared.
- `final_summary_report.md:9`: | Molecule                        | Total Energy (Eh) | Point Group | Dipole Moment (D) | HOMO-LUMO Gap (eV) |
- `final_summary_report.md:24`: Fluorophosphoric acid (deprotonated) features a central P atom bonded to one F and three O atoms, with one O atom further bonded to H. The geometry is distorted tetrahedral around P, with strong P=O and P–F bonds. The molecule is an anion (charge -1).
- `final_summary_report.md:27`: All three molecules were successfully optimized, and their key electronic and structural properties were determined. Chromium(0) hexacarbonyl exhibits a very low dipole moment and a moderate HOMO-LUMO gap, consistent with its high symmetry and strong metal-ligand bonding. Chlorine trifluoride shows a larger dipole moment and a T-shaped geometry, while deprotonated fluorophosphoric acid has the largest dipole moment and the widest HOMO-LUMO gap, reflecting its anionic nature and polar structure. These results highlight the diversity in bonding and electronic structure among the studied molecules.
- `fluorophosphoric_acid_opt_freq_hf\fluorophosphoric_acid_final_report.md:1`: # Fluorophosphoric Acid - Computational Analysis Report
- `fluorophosphoric_acid_opt_freq_hf\fluorophosphoric_acid_final_report.md:122`: HOMO index: 24, energy: -0.232317 Eh
- `fluorophosphoric_acid_opt_freq_hf\fluorophosphoric_acid_final_report.md:123`: LUMO index: 25, energy: 0.354245 Eh
- `fluorophosphoric_acid_opt_freq_hf\fluorophosphoric_acid_final_report.md:124`: HOMO-LUMO gap: 0.586562 Eh (15.96 eV)
- `fluorophosphoric_acid_opt_freq_hf\fluorophosphoric_acid_final_report.md:133`: ## Section 5: Atomic Charge Analysis
- `fluorophosphoric_acid_opt_freq_hf\fluorophosphoric_acid_final_report.md:134`: Key: MULLIKEN ATOMIC CHARGES
- `fluorophosphoric_acid_opt_freq_hf\fluorophosphoric_acid_final_report.md:141`: Sum of atomic charges:   -1.0000000
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:1`: Optimization Report
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:4`: Optimization did not converge for: slurm-227287.out
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:6`: Optimization converged for: fluorophosphoric_acid.out
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:105`: HOMO Energy (Eh): -0.232317, Energy (eV): -6.3217
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:106`: LUMO Energy (Eh): 0.354245, Energy (eV): 9.6395
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:107`: HOMO-LUMO Gap (Eh): 0.586562
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:108`: HOMO-LUMO Gap (eV): 15.9612
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:110`: Mulliken Atomic Charges:
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:111`: Index Element       Charge
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:120`: Loewdin Atomic Charges:
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:121`: Index Element       Charge
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:130`: Hirshfeld Atomic Charges:
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:131`: Index Element       Charge
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:141`: Optimization did not converge for: slurm-227293.out
