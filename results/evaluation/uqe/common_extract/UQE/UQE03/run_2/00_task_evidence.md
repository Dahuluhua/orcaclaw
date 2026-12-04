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
| raw_0abc38d21a6e | chlorine_trifluoride_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -757.093698869316 | -757.08072857 | -757.11225987 |  |  |  | False | `chlorine_trifluoride_HF_OPT_FREQ\chlorine_trifluoride.out` |
| raw_a4295938067c | chromium_hexacarbonyl_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1718.971196785988 | -1718.90304073 | -1718.95946029 |  |  |  | False | `chromium_hexacarbonyl_HF_OPT_FREQ\chromium_hexacarbonyl.out` |
| raw_ec11ab08a972 | fluorophosphoric_acid_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -665.130981377890 | -665.09703496 | -665.13071932 |  |  |  | False | `fluorophosphoric_acid_HF_OPT_FREQ\fluorophosphoric_acid.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:1`: Optimization Report
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:4`: Optimization did not converge for: slurm-226442.out
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:6`: Optimization converged for: chlorine_trifluoride.out
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:57`: HOMO Energy (Eh): -0.536689, Energy (eV): -14.6041
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:58`: LUMO Energy (Eh): 0.046346, Energy (eV): 1.2611
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:59`: HOMO-LUMO Gap (Eh): 0.583035
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:60`: HOMO-LUMO Gap (eV): 15.8652
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:62`: Mulliken Atomic Charges:
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:63`: Index Element       Charge
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:70`: Loewdin Atomic Charges:
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:71`: Index Element       Charge
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:78`: Hirshfeld Atomic Charges:
- `chlorine_trifluoride_HF_OPT_FREQ\optimization_report.txt:79`: Index Element       Charge
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:1`: Optimization Report
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:4`: Optimization did not converge for: slurm-226443.out
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:6`: Optimization converged for: fluorophosphoric_acid.out
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:62`: HOMO Energy (Eh): -0.232312, Energy (eV): -6.3215
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:63`: LUMO Energy (Eh): 0.354279, Energy (eV): 9.6404
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:64`: HOMO-LUMO Gap (Eh): 0.586591
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:65`: HOMO-LUMO Gap (eV): 15.9619
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:67`: Mulliken Atomic Charges:
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:68`: Index Element       Charge
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:77`: Loewdin Atomic Charges:
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:78`: Index Element       Charge
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:87`: Hirshfeld Atomic Charges:
- `fluorophosphoric_acid_HF_OPT_FREQ\optimization_report.txt:88`: Index Element       Charge
- `reports\Chlorine_Trifluoride_report.md:1`: # Computational Chemistry Report: Chlorine_Trifluoride
- `reports\Chlorine_Trifluoride_report.md:7`: - Charge: 0
- `reports\Chlorine_Trifluoride_report.md:8`: - Multiplicity: 1
- `reports\Chlorine_Trifluoride_report.md:11`: ![Optimized Structure](reports/chlorine_trifluoride_optimized.png)
- `reports\Chlorine_Trifluoride_report.md:18`: - HOMO-LUMO Gap: 15.85 eV
- `reports\Chlorine_Trifluoride_report.md:20`: ## Atomic Charges
- `reports\Chlorine_Trifluoride_report.md:21`: ### Mulliken Charges
- `reports\Chlorine_Trifluoride_report.md:25`: ### Löwdin Charges
- `reports\Chlorine_Trifluoride_report.md:29`: ### Hirshfeld Charges
- `reports\Chromium_Hexacarbonyl_report.md:1`: # Computational Chemistry Report: Chromium_Hexacarbonyl
- `reports\Chromium_Hexacarbonyl_report.md:7`: - Charge: 0
- `reports\Chromium_Hexacarbonyl_report.md:8`: - Multiplicity: 1
- `reports\Chromium_Hexacarbonyl_report.md:11`: ![Optimized Structure](reports/chromium_hexacarbonyl_optimized.png)
- `reports\Chromium_Hexacarbonyl_report.md:18`: - HOMO-LUMO Gap: 10.79 eV
- `reports\Chromium_Hexacarbonyl_report.md:20`: ## Atomic Charges
- `reports\Chromium_Hexacarbonyl_report.md:21`: ### Mulliken Charges
- `reports\Chromium_Hexacarbonyl_report.md:26`: ### Löwdin Charges
- `reports\Chromium_Hexacarbonyl_report.md:31`: ### Hirshfeld Charges
- `reports\Fluorophosphoric_Acid_report.md:1`: # Computational Chemistry Report: Fluorophosphoric_Acid
- `reports\Fluorophosphoric_Acid_report.md:7`: - Charge: -1
- `reports\Fluorophosphoric_Acid_report.md:8`: - Multiplicity: 1
- `reports\Fluorophosphoric_Acid_report.md:11`: ![Optimized Structure](reports/fluorophosphoric_acid_optimized.png)
- `reports\Fluorophosphoric_Acid_report.md:18`: - HOMO-LUMO Gap: 15.96 eV
- `reports\Fluorophosphoric_Acid_report.md:20`: ## Atomic Charges
- `reports\Fluorophosphoric_Acid_report.md:21`: ### Mulliken Charges
- `reports\Fluorophosphoric_Acid_report.md:29`: ### Löwdin Charges
- `reports\Fluorophosphoric_Acid_report.md:37`: ### Hirshfeld Charges
