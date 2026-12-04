# Deterministic artifact evidence: UQE03

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 4. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 4/4 |
| SCF convergence marker | 4/4 |
| geometry optimization convergence | 4/4 |
| frequency block | 4/4 |
| final energy | 4/4 |
| enthalpy | 4/4 |
| Gibbs free energy | 4/4 |
| MO table | 4/4 |
| Mulliken charges | 4/4 |
| Loewdin charges | 4/4 |
| Hirshfeld charges | 4/4 |
| TDDFT excited states | 0/4 |
| fosc(P2) table | 0/4 |

## Input methods observed

- `! OPT FREQ HF def2-SVP`: 4 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_6e6dbd1b4912 | fluorophosphoric_acid_HF_opt_freq | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -665.130981611718 | -665.09703350 | -665.13071553 |  |  |  | False | `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\fluorophosphoric_acid_HF_opt_freq.out` |
| raw_8d9541d95ff6 | chlorine_trifluoride_distorted_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -757.093698812204 | -757.08072710 | -757.11291196 |  |  |  | False | `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\chlorine_trifluoride_distorted_HF_opt_freq.out` |
| raw_e72a55b77d45 | chlorine_trifluoride_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 2 | -757.021574593433 | -757.01179982 | -757.04189027 |  |  |  | False | `chlorine_trifluoride\chlorine_trifluoride_HF_opt_freq\chlorine_trifluoride_HF_opt_freq.out` |
| raw_f11cd9ff1d2c | chromium_hexacarbonyl_HF_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1718.971196803000 | -1718.90304069 | -1718.95946066 |  |  |  | False | `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\chromium_hexacarbonyl_HF_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:1`: Optimization Report
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:4`: Optimization did not converge for: slurm-226466.out
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:6`: Optimization converged for: chlorine_trifluoride_distorted_HF_opt_freq.out
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:57`: HOMO Energy (Eh): -0.536650, Energy (eV): -14.6030
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:58`: LUMO Energy (Eh): 0.046366, Energy (eV): 1.2617
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:59`: HOMO-LUMO Gap (Eh): 0.583016
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:60`: HOMO-LUMO Gap (eV): 15.8647
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:62`: Mulliken Atomic Charges:
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:63`: Index Element       Charge
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:70`: Loewdin Atomic Charges:
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:71`: Index Element       Charge
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:78`: Hirshfeld Atomic Charges:
- `chlorine_trifluoride\chlorine_trifluoride_distorted_HF_opt_freq\optimization_report.txt:79`: Index Element       Charge
- `chlorine_trifluoride\chlorine_trifluoride_report.md:1`: # Chlorine Trifluoride (ClF₃) Analysis Report
- `chlorine_trifluoride\chlorine_trifluoride_report.md:68`: ----------------------|Geometry convergence|-------------------------
- `chlorine_trifluoride\chlorine_trifluoride_report.md:69`: Item                value                   Tolerance       Converged
- `chlorine_trifluoride\chlorine_trifluoride_report.md:81`: The step convergence is overachieved with
- `chlorine_trifluoride\chlorine_trifluoride_report.md:82`: reasonable convergence on the gradient
- `chlorine_trifluoride\chlorine_trifluoride_report.md:83`: Convergence will therefore be signaled now
- `chlorine_trifluoride\chlorine_trifluoride_report.md:87`: ***        THE OPTIMIZATION HAS CONVERGED     ***
- `chlorine_trifluoride\chlorine_trifluoride_report.md:114`: Checking convergence            :      0.000 s ( 1.667 %)
- `chlorine_trifluoride\chlorine_trifluoride_report.md:128`: Multiplicity       :   1
- `chlorine_trifluoride\chlorine_trifluoride_report.md:186`: ## Atomic Charge Analysis
- `chlorine_trifluoride\chlorine_trifluoride_report.md:187`: Key: MULLIKEN ATOMIC CHARGES
- `chlorine_trifluoride\chlorine_trifluoride_report.md:192`: Sum of atomic charges:   -0.0000000
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:1`: Optimization Report
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:4`: Optimization did not converge for: slurm-226447.out
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:6`: Optimization converged for: chromium_hexacarbonyl_HF_opt_freq.out
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:98`: HOMO Energy (Eh): -0.321540, Energy (eV): -8.7495
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:99`: LUMO Energy (Eh): 0.075096, Energy (eV): 2.0435
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:100`: HOMO-LUMO Gap (Eh): 0.396636
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:101`: HOMO-LUMO Gap (eV): 10.7930
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:103`: Mulliken Atomic Charges:
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:104`: Index Element       Charge
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:120`: Loewdin Atomic Charges:
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:121`: Index Element       Charge
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:137`: Hirshfeld Atomic Charges:
- `chromium_hexacarbonyl\chromium_hexacarbonyl_HF_opt_freq\optimization_report.txt:138`: Index Element       Charge
- `chromium_hexacarbonyl\chromium_hexacarbonyl_report.md:1`: # Chromium Hexacarbonyl (Cr(CO)₆) Analysis Report
- `chromium_hexacarbonyl\chromium_hexacarbonyl_report.md:69`: ----------------------|Geometry convergence|-------------------------
- `chromium_hexacarbonyl\chromium_hexacarbonyl_report.md:70`: Item                value                   Tolerance       Converged
- `chromium_hexacarbonyl\chromium_hexacarbonyl_report.md:83`: ***        THE OPTIMIZATION HAS CONVERGED     ***
- `chromium_hexacarbonyl\chromium_hexacarbonyl_report.md:141`: Checking convergence            :      0.000 s ( 0.542 %)
- `chromium_hexacarbonyl\chromium_hexacarbonyl_report.md:155`: Multiplicity       :   1
- `chromium_hexacarbonyl\chromium_hexacarbonyl_report.md:245`: ## Atomic Charge Analysis
- `chromium_hexacarbonyl\chromium_hexacarbonyl_report.md:246`: Key: HIRSHFELD ANALYSIS
- `chromium_hexacarbonyl\chromium_hexacarbonyl_report.md:251`: ATOM     CHARGE      SPIN
- `chromium_hexacarbonyl\optimization_report.txt:1`: Optimization Report
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:1`: Optimization Report
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:4`: Optimization did not converge for: slurm-226449.out
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:6`: Optimization converged for: fluorophosphoric_acid_HF_opt_freq.out
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:62`: HOMO Energy (Eh): -0.232306, Energy (eV): -6.3214
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:63`: LUMO Energy (Eh): 0.354265, Energy (eV): 9.6400
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:64`: HOMO-LUMO Gap (Eh): 0.586571
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:65`: HOMO-LUMO Gap (eV): 15.9614
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:67`: Mulliken Atomic Charges:
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:68`: Index Element       Charge
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:77`: Loewdin Atomic Charges:
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:78`: Index Element       Charge
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:87`: Hirshfeld Atomic Charges:
- `fluorophosphoric_acid\fluorophosphoric_acid_HF_opt_freq\optimization_report.txt:88`: Index Element       Charge
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:1`: # Fluorophosphoric Acid (Deprotonated) Analysis Report
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:7`: - **Charge**: -1
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:8`: - **Multiplicity**: 1
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:70`: ----------------------|Geometry convergence|-------------------------
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:71`: Item                value                   Tolerance       Converged
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:83`: Everything but the energy has converged. However, the energy
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:84`: appears to be close enough to convergence to make sure that the
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:86`: Convergence will therefore be signaled now
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:90`: ***        THE OPTIMIZATION HAS CONVERGED     ***
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:127`: Checking convergence            :      0.000 s ( 1.143 %)
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:141`: Multiplicity       :   1
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:202`: ## Atomic Charge Analysis
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:203`: Key: HIRSHFELD ANALYSIS
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:208`: ATOM     CHARGE      SPIN
- `fluorophosphoric_acid\optimization_report.txt:1`: Optimization Report
- `optimization_report.txt:1`: Optimization Report
