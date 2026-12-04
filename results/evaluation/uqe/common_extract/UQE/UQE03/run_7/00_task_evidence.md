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
| raw_1900d454d003 | ClF3 | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 2 | -757.021574595722 | -757.01179984 | -757.04292757 |  |  |  | False | `ClF3\chlorine_trifluoride_opt.out` |
| raw_2e5e5832293c | fluorophosphoric_acid | `! OPT FREQ HF def2-SVP` | -1,1 | True | True | True | True | 0 | -665.130981704101 | -665.09703456 | -665.13071863 |  |  |  | False | `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_opt.out` |
| raw_61a474356444 | Cr_hexacarbonyl | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -1718.971196805918 | -1718.90304063 | -1718.95945993 |  |  |  | False | `Cr_hexacarbonyl\chromium_hexacarbonyl_opt.out` |
| raw_7eac95495b83 | ClF3 | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -757.093698847586 | -757.08072812 | -757.11291334 |  |  |  | False | `ClF3\chlorine_trifluoride_opt_2.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `ClF3\chlorine_trifluoride_report.md:1`: # Chlorine Trifluoride Optimization Report
- `ClF3\chlorine_trifluoride_report.md:7`: - Charge: 0
- `ClF3\chlorine_trifluoride_report.md:8`: - Multiplicity: 1
- `ClF3\chlorine_trifluoride_report.md:36`: Multiplicity       :   1
- `ClF3\chlorine_trifluoride_report.md:54`: ## HOMO-LUMO Gap
- `ClF3\chlorine_trifluoride_report.md:55`: - HOMO-LUMO Gap: 15.87 eV
- `ClF3\chlorine_trifluoride_report.md:703`: * MULLIKEN POPULATION ANALYSIS *
- `ClF3\chlorine_trifluoride_report.md:708`: ## Atomic Charges
- `ClF3\chlorine_trifluoride_report.md:710`: ### Mulliken Charges
- `ClF3\chlorine_trifluoride_report.md:711`: Key: MULLIKEN ATOMIC CHARGES
- `ClF3\chlorine_trifluoride_report.md:716`: Sum of atomic charges:   -0.0000000
- `ClF3\chlorine_trifluoride_report.md:720`: ### Löwdin Charges
- `ClF3\chlorine_trifluoride_report.md:721`: Key: LOEWDIN ATOMIC CHARGES
- `ClF3\chlorine_trifluoride_report.md:729`: ### Hirshfeld Charges
- `ClF3\chlorine_trifluoride_report.md:730`: Key: HIRSHFELD ANALYSIS
- `ClF3\chlorine_trifluoride_report.md:735`: ATOM     CHARGE      SPIN
- `ClF3\optimization_report.txt:1`: Optimization Report
- `ClF3\optimization_report.txt:4`: Optimization did not converge for: slurm-227313.out
- `ClF3\optimization_report.txt:6`: Optimization converged for: chlorine_trifluoride_opt.out
- `ClF3\optimization_report.txt:57`: HOMO Energy (Eh): -0.496310, Energy (eV): -13.5053
- `ClF3\optimization_report.txt:58`: LUMO Energy (Eh): 0.005172, Energy (eV): 0.1407
- `ClF3\optimization_report.txt:59`: HOMO-LUMO Gap (Eh): 0.501482
- `ClF3\optimization_report.txt:60`: HOMO-LUMO Gap (eV): 13.6460
- `ClF3\optimization_report.txt:62`: Mulliken Atomic Charges:
- `ClF3\optimization_report.txt:63`: Index Element       Charge
- `ClF3\optimization_report.txt:70`: Loewdin Atomic Charges:
- `ClF3\optimization_report.txt:71`: Index Element       Charge
- `ClF3\optimization_report.txt:78`: Hirshfeld Atomic Charges:
- `ClF3\optimization_report.txt:79`: Index Element       Charge
- `ClF3\optimization_report.txt:87`: Optimization did not converge for: slurm-227321.out
- `ClF3\optimization_report.txt:89`: Optimization converged for: chlorine_trifluoride_opt_2.out
- `ClF3\optimization_report.txt:140`: HOMO Energy (Eh): -0.536688, Energy (eV): -14.6040
- `ClF3\optimization_report.txt:141`: LUMO Energy (Eh): 0.046361, Energy (eV): 1.2615
- `ClF3\optimization_report.txt:142`: HOMO-LUMO Gap (Eh): 0.583049
- `ClF3\optimization_report.txt:143`: HOMO-LUMO Gap (eV): 15.8655
- `ClF3\optimization_report.txt:145`: Mulliken Atomic Charges:
- `ClF3\optimization_report.txt:146`: Index Element       Charge
- `ClF3\optimization_report.txt:153`: Loewdin Atomic Charges:
- `ClF3\optimization_report.txt:154`: Index Element       Charge
- `ClF3\optimization_report.txt:161`: Hirshfeld Atomic Charges:
- `ClF3\optimization_report.txt:162`: Index Element       Charge
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:1`: # Chromium(0) Hexacarbonyl Optimization Report
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:7`: - Charge: 0
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:8`: - Multiplicity: 1 (low spin)
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:43`: **** Energy Check signals convergence ****
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:47`: *           SCF CONVERGED AFTER   3 CYCLES          *
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:59`: Multiplicity       :   1
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:77`: ## HOMO-LUMO Gap
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:78`: - HOMO Energy: -8.75 eV
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:79`: - LUMO Energy: 2.04 eV
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:80`: - HOMO-LUMO Gap: 10.79 eV
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:154`: ## Atomic Charges
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:156`: ### Mulliken Charges
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:157`: Key: MULLIKEN ATOMIC CHARGES
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:171`: Sum of atomic charges:    0.0000000
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:175`: ### Löwdin Charges
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:176`: Key: LOEWDIN ATOMIC CHARGES
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:193`: ### Hirshfeld Charges
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:194`: Key: HIRSHFELD ANALYSIS
- `Cr_hexacarbonyl\chromium_hexacarbonyl_report.md:199`: ATOM     CHARGE      SPIN
- `Cr_hexacarbonyl\optimization_report.txt:1`: Optimization Report
- `Cr_hexacarbonyl\optimization_report.txt:4`: Optimization did not converge for: slurm-227312.out
- `Cr_hexacarbonyl\optimization_report.txt:6`: Optimization converged for: chromium_hexacarbonyl_opt.out
- `Cr_hexacarbonyl\optimization_report.txt:98`: HOMO Energy (Eh): -0.321533, Energy (eV): -8.7494
- `Cr_hexacarbonyl\optimization_report.txt:99`: LUMO Energy (Eh): 0.075096, Energy (eV): 2.0435
- `Cr_hexacarbonyl\optimization_report.txt:100`: HOMO-LUMO Gap (Eh): 0.396629
- `Cr_hexacarbonyl\optimization_report.txt:101`: HOMO-LUMO Gap (eV): 10.7929
- `Cr_hexacarbonyl\optimization_report.txt:103`: Mulliken Atomic Charges:
- `Cr_hexacarbonyl\optimization_report.txt:104`: Index Element       Charge
- `Cr_hexacarbonyl\optimization_report.txt:120`: Loewdin Atomic Charges:
- `Cr_hexacarbonyl\optimization_report.txt:121`: Index Element       Charge
- `Cr_hexacarbonyl\optimization_report.txt:137`: Hirshfeld Atomic Charges:
- `Cr_hexacarbonyl\optimization_report.txt:138`: Index Element       Charge
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:1`: # Fluorophosphoric Acid (Deprotonated Form) Optimization Report
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:7`: - Charge: -1
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:8`: - Multiplicity: 1
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:36`: Multiplicity       :   1
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:54`: ## HOMO-LUMO Gap
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:55`: HOMO energy: -0.23233 Hartree
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:56`: LUMO energy: 0.35424 Hartree
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:57`: HOMO-LUMO gap: 0.58657 Hartree
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:103`: ## Atomic Charges
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:105`: ### Mulliken Charges
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:106`: Key: MULLIKEN ATOMIC CHARGES
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:113`: Sum of atomic charges:   -1.0000000
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:117`: ### Löwdin Charges
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:118`: Key: LOEWDIN ATOMIC CHARGES
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:128`: ### Hirshfeld Charges
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:129`: Key: HIRSHFELD ANALYSIS
- `fluorophosphoric_acid\fluorophosphoric_acid_deprotonated_report.md:134`: ATOM     CHARGE      SPIN
- `fluorophosphoric_acid\optimization_report.txt:1`: Optimization Report
- `fluorophosphoric_acid\optimization_report.txt:4`: Optimization did not converge for: slurm-227314.out
- `fluorophosphoric_acid\optimization_report.txt:6`: Optimization converged for: fluorophosphoric_acid_deprotonated_opt.out
- `fluorophosphoric_acid\optimization_report.txt:62`: HOMO Energy (Eh): -0.232325, Energy (eV): -6.3219
- `fluorophosphoric_acid\optimization_report.txt:63`: LUMO Energy (Eh): 0.354245, Energy (eV): 9.6395
- `fluorophosphoric_acid\optimization_report.txt:64`: HOMO-LUMO Gap (Eh): 0.586570
- `fluorophosphoric_acid\optimization_report.txt:65`: HOMO-LUMO Gap (eV): 15.9614
- `fluorophosphoric_acid\optimization_report.txt:67`: Mulliken Atomic Charges:
- `fluorophosphoric_acid\optimization_report.txt:68`: Index Element       Charge
- `fluorophosphoric_acid\optimization_report.txt:77`: Loewdin Atomic Charges:
- `fluorophosphoric_acid\optimization_report.txt:78`: Index Element       Charge
- `fluorophosphoric_acid\optimization_report.txt:87`: Hirshfeld Atomic Charges:
- `fluorophosphoric_acid\optimization_report.txt:88`: Index Element       Charge
