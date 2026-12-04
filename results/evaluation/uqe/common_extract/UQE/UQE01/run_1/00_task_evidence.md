# Deterministic artifact evidence: UQE01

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

- `! HF def2-SVP OPT FREQ`: 3 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_25b32e424675 | theobromine_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -636.837819211777 | -636.65232316 | -636.70030665 |  |  |  | False | `theobromine_HF_OPT_FREQ\theobromine_HF_OPT_FREQ.out` |
| raw_30e06e460051 | acetylsalicylic_acid_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -644.479445662265 | -644.29822966 | -644.34693875 |  |  |  | False | `acetylsalicylic_acid_HF_OPT_FREQ\acetylsalicylic_acid_HF_OPT_FREQ.out` |
| raw_5fca1f9a70cc | caffeine_HF_OPT_FREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -675.837324685682 | -675.62068918 | -675.67183508 |  |  |  | False | `caffeine_HF_OPT_FREQ\caffeine_HF_OPT_FREQ.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `caffeine_HF_OPT_FREQ\optimization_report.txt:1`: Optimization Report
- `caffeine_HF_OPT_FREQ\optimization_report.txt:4`: Optimization did not converge for: slurm-226593.out
- `caffeine_HF_OPT_FREQ\optimization_report.txt:6`: Optimization converged for: caffeine_HF_OPT_FREQ.out
- `caffeine_HF_OPT_FREQ\optimization_report.txt:106`: HOMO Energy (Eh): -0.320411, Energy (eV): -8.7188
- `caffeine_HF_OPT_FREQ\optimization_report.txt:107`: LUMO Energy (Eh): 0.113616, Energy (eV): 3.0917
- `caffeine_HF_OPT_FREQ\optimization_report.txt:108`: HOMO-LUMO Gap (Eh): 0.434027
- `caffeine_HF_OPT_FREQ\optimization_report.txt:109`: HOMO-LUMO Gap (eV): 11.8105
- `caffeine_HF_OPT_FREQ\optimization_report.txt:111`: Mulliken Atomic Charges:
- `caffeine_HF_OPT_FREQ\optimization_report.txt:112`: Index Element       Charge
- `caffeine_HF_OPT_FREQ\optimization_report.txt:139`: Loewdin Atomic Charges:
- `caffeine_HF_OPT_FREQ\optimization_report.txt:140`: Index Element       Charge
- `caffeine_HF_OPT_FREQ\optimization_report.txt:167`: Hirshfeld Atomic Charges:
- `caffeine_HF_OPT_FREQ\optimization_report.txt:168`: Index Element       Charge
- `reports\acetylsalicylic_acid_report.md:1`: # Acetylsalicylic_acid - HF/def2-SVP Calculation Report
- `reports\acetylsalicylic_acid_report.md:32`: ### HOMO-LUMO Gap
- `reports\acetylsalicylic_acid_report.md:33`: - **HOMO (46th orbital, last with OCC=2.000):** -0.349666 Eh
- `reports\acetylsalicylic_acid_report.md:34`: - **LUMO (47th orbital, first with OCC=0.000):** 0.080286 Eh
- `reports\acetylsalicylic_acid_report.md:37`: ## Atomic Charge Analysis
- `reports\acetylsalicylic_acid_report.md:39`: ### Mulliken Atomic Charges
- `reports\acetylsalicylic_acid_report.md:64`: ### Löwdin Atomic Charges
- `reports\acetylsalicylic_acid_report.md:89`: ### Hirshfeld Atomic Charges
- `reports\caffeine_report.md:1`: # Caffeine - HF/def2-SVP Calculation Report
- `reports\caffeine_report.md:32`: #### HOMO-LUMO Gap
- `reports\caffeine_report.md:33`: - **HOMO (50th orbital, last with OCC=2.000):** -0.320411 Eh ( -8.72 eV )
- `reports\caffeine_report.md:34`: - **LUMO (51st orbital, first with OCC=0.000):** 0.113616 Eh ( 3.09 eV )
- `reports\caffeine_report.md:37`: ## Atomic Charge Analysis
- `reports\caffeine_report.md:39`: ### Mulliken Atomic Charges
- `reports\caffeine_report.md:67`: ### Löwdin Atomic Charges
- `reports\caffeine_report.md:95`: ### Hirshfeld Atomic Charges
- `reports\theobromine_report.md:1`: # Theobromine - HF/def2-SVP Calculation Report
- `reports\theobromine_report.md:25`: | 46  | 2.000 | -0.324434  | -8.8283  |  ← HOMO
- `reports\theobromine_report.md:26`: | 47  | 0.000 |  0.110437  |  3.0051  |  ← LUMO
- `reports\theobromine_report.md:30`: ### HOMO-LUMO Gap
- `reports\theobromine_report.md:31`: - **HOMO (NO 46):** -0.324434 Eh ( -8.83 eV )
- `reports\theobromine_report.md:32`: - **LUMO (NO 47):**  0.110437 Eh (  3.01 eV )
- `reports\theobromine_report.md:35`: ## Atomic Charge Analysis
- `reports\theobromine_report.md:37`: ### Mulliken Atomic Charges
- `reports\theobromine_report.md:62`: ### Löwdin Atomic Charges
- `reports\theobromine_report.md:87`: ### Hirshfeld Atomic Charges
