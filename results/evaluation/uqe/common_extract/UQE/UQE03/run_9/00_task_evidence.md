# Deterministic artifact evidence: UQE03

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 5. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 5/5 |
| SCF convergence marker | 5/5 |
| geometry optimization convergence | 3/5 |
| frequency block | 3/5 |
| final energy | 5/5 |
| enthalpy | 3/5 |
| Gibbs free energy | 3/5 |
| MO table | 5/5 |
| Mulliken charges | 5/5 |
| Loewdin charges | 5/5 |
| Hirshfeld charges | 5/5 |
| TDDFT excited states | 0/5 |
| fosc(P2) table | 0/5 |

## Input methods observed

- `! HF def2-SVP OPT FREQ`: 3 unique records
- `! HF def2-SVP OPT FREQ TIGHTSCF TIGHTOPT SCFCONV8`: 2 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_134f8b17b514 | ClF3_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | False | False | 0 | -757.118405343670 |  |  |  |  |  | False | `ClF3_HF_OPT_FREQ\ClF3.out` |
| raw_67a665dfe35a | Cr_hexacarbonyl_HF_OPT_FREQ_retry | `! HF def2-SVP OPT FREQ TIGHTSCF TIGHTOPT SCFCONV8` | 0,1 | True | True | True | True | 0 | -1722.387318400496 | -1722.23909399 | -1722.28827409 |  |  |  | False | `Cr_hexacarbonyl_HF_OPT_FREQ_retry\Cr_hexacarbonyl.out` |
| raw_97cb137930c1 | ClF3_HF_OPT_FREQ_retry | `! HF def2-SVP OPT FREQ TIGHTSCF TIGHTOPT SCFCONV8` | 0,1 | True | True | True | True | 0 | -757.118516472796 | -757.10703612 | -757.14514698 |  |  |  | False | `ClF3_HF_OPT_FREQ_retry\ClF3.out` |
| raw_ac7efb5d183c | Cr_hexacarbonyl_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | False | False | 0 | -1722.251752069436 |  |  |  |  |  | False | `Cr_hexacarbonyl_HF_OPT_FREQ\Cr_hexacarbonyl.out` |
| raw_bc22b72f2f7e | Fluorophosphoric_acid_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | -1,1 | True | True | True | True | 0 | -665.130981712361 | -665.09703449 | -665.13071824 |  |  |  | False | `Fluorophosphoric_acid_HF_OPT_FREQ\Fluorophosphoric_acid.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:1`: Optimization Report
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:4`: Optimization did not converge for: slurm-227350.out
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:6`: Optimization converged for: ClF3.out
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:57`: HOMO Energy (Eh): -0.488674, Energy (eV): -13.2975
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:58`: LUMO Energy (Eh): 0.090545, Energy (eV): 2.4638
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:59`: HOMO-LUMO Gap (Eh): 0.579219
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:60`: HOMO-LUMO Gap (eV): 15.7613
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:62`: Mulliken Atomic Charges:
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:63`: Index Element       Charge
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:70`: Loewdin Atomic Charges:
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:71`: Index Element       Charge
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:78`: Hirshfeld Atomic Charges:
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:79`: Index Element       Charge
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:87`: Optimization did not converge for: slurm-227352.out
- `ClF3_HF_OPT_FREQ_retry\optimization_report.txt:89`: Optimization did not converge for: slurm-227354.out
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:1`: Optimization Report
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:4`: Optimization did not converge for: slurm-227349.out
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:6`: Optimization converged for: Cr_hexacarbonyl.out
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:107`: HOMO Energy (Eh): -0.362234, Energy (eV): -9.8569
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:108`: LUMO Energy (Eh): 0.070712, Energy (eV): 1.9242
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:109`: HOMO-LUMO Gap (Eh): 0.432946
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:110`: HOMO-LUMO Gap (eV): 11.7811
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:112`: Mulliken Atomic Charges:
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:113`: Index Element       Charge
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:135`: Loewdin Atomic Charges:
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:136`: Index Element       Charge
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:158`: Hirshfeld Atomic Charges:
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:159`: Index Element       Charge
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:182`: Optimization did not converge for: slurm-227351.out
- `Cr_hexacarbonyl_HF_OPT_FREQ_retry\optimization_report.txt:184`: Optimization did not converge for: slurm-227353.out
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:1`: Optimization Report
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:4`: Optimization did not converge for: slurm-227328.out
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:6`: Optimization converged for: Fluorophosphoric_acid.out
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:62`: HOMO Energy (Eh): -0.232317, Energy (eV): -6.3217
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:63`: LUMO Energy (Eh): 0.354242, Energy (eV): 9.6394
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:64`: HOMO-LUMO Gap (Eh): 0.586559
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:65`: HOMO-LUMO Gap (eV): 15.9611
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:67`: Mulliken Atomic Charges:
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:68`: Index Element       Charge
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:77`: Loewdin Atomic Charges:
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:78`: Index Element       Charge
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:87`: Hirshfeld Atomic Charges:
- `Fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:88`: Index Element       Charge
- `reports\chlorine_trifluoride_report.txt:1`: # Computational Report for Chlorine Trifluoride
- `reports\chlorine_trifluoride_report.txt:27`: - HOMO Energy: -0.488674 Eh
- `reports\chlorine_trifluoride_report.txt:28`: - LUMO Energy: 0.090545 Eh
- `reports\chlorine_trifluoride_report.txt:29`: - HOMO-LUMO Gap: 0.579219 Eh (15.7621 eV)
- `reports\chlorine_trifluoride_report.txt:31`: ## Charge Analysis
- `reports\chlorine_trifluoride_report.txt:33`: ### Mulliken Atomic Charges
- `reports\chlorine_trifluoride_report.txt:41`: ### Löwdin Atomic Charges
- `reports\chlorine_trifluoride_report.txt:49`: ### Hirshfeld Atomic Charges
- `reports\chlorine_trifluoride_report.txt:57`: *Note: An image of the optimized structure is available at: ClF3_HF_OPT_FREQ_retry/ClF3_optimized_structure.png*
- `reports\chromium_hexacarbonyl_report.txt:1`: # Computational Report for Chromium(0) Hexacarbonyl
- `reports\chromium_hexacarbonyl_report.txt:42`: - HOMO Energy: -0.362234 Eh
- `reports\chromium_hexacarbonyl_report.txt:43`: - LUMO Energy: 0.070712 Eh
- `reports\chromium_hexacarbonyl_report.txt:44`: - HOMO-LUMO Gap: 0.432946 Eh (11.7811 eV)
- `reports\chromium_hexacarbonyl_report.txt:46`: ## Charge Analysis
- `reports\chromium_hexacarbonyl_report.txt:48`: ### Mulliken Atomic Charges
- `reports\chromium_hexacarbonyl_report.txt:56`: ### Löwdin Atomic Charges
- `reports\chromium_hexacarbonyl_report.txt:64`: ### Hirshfeld Atomic Charges
- `reports\chromium_hexacarbonyl_report.txt:72`: *Note: An image of the optimized structure is available at: Cr_hexacarbonyl_HF_OPT_FREQ_retry/Cr_hexacarbonyl_optimized_structure.png*
- `reports\fluorophosphoric_acid_report.txt:1`: # Computational Report for Fluorophosphoric Acid (deprotonated form)
- `reports\fluorophosphoric_acid_report.txt:29`: - HOMO Energy: -0.232317 Eh
- `reports\fluorophosphoric_acid_report.txt:30`: - LUMO Energy: 0.354242 Eh
- `reports\fluorophosphoric_acid_report.txt:31`: - HOMO-LUMO Gap: 0.586559 Eh (15.9621 eV)
- `reports\fluorophosphoric_acid_report.txt:33`: ## Charge Analysis
- `reports\fluorophosphoric_acid_report.txt:35`: ### Mulliken Atomic Charges
- `reports\fluorophosphoric_acid_report.txt:45`: ### Löwdin Atomic Charges
- `reports\fluorophosphoric_acid_report.txt:55`: ### Hirshfeld Atomic Charges
- `reports\fluorophosphoric_acid_report.txt:65`: *Note: An image of the optimized structure is available at: Fluorophosphoric_acid_HF_OPT_FREQ/Fluorophosphoric_acid_optimized_structure.png*
