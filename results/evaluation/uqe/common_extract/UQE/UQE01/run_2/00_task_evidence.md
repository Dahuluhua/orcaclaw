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

- `! OPT FREQ HF def2-SVP`: 3 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_239da8eea487 | aspirin_opt_freq_hf | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -644.479445662265 | -644.29822966 | -644.34693875 |  |  |  | False | `aspirin\aspirin_opt_freq_hf\aspirin.out` |
| raw_4451facfd52c | caffeine_opt_freq_hf | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -675.837324685682 | -675.62068918 | -675.67183508 |  |  |  | False | `caffeine\caffeine_opt_freq_hf\caffeine.out` |
| raw_d7707ae221a0 | theobromine_opt_freq_hf | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -636.837819211777 | -636.65232316 | -636.70030665 |  |  |  | False | `theobromine\theobromine_opt_freq_hf\theobromine.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `aspirin\aspirin_final_report.md:1`: # Acetylsalicylic Acid (Aspirin) Computational Chemistry Report
- `aspirin\aspirin_final_report.md:20`: ### HOMO-LUMO Gap
- `aspirin\aspirin_final_report.md:21`: - **HOMO (Highest Occupied MO):** Orbital 45, Energy = -9.9053 eV = -0.364012 Eh
- `aspirin\aspirin_final_report.md:22`: - **LUMO (Lowest Unoccupied MO):** Orbital 47, Energy = 2.1847 eV = 0.080286 Eh
- `aspirin\aspirin_final_report.md:25`: ## 5. Atomic Charge Analysis
- `aspirin\aspirin_final_report.md:27`: ### Mulliken Atomic Charges
- `aspirin\aspirin_final_report.md:52`: ### Löwdin Atomic Charges
- `aspirin\aspirin_final_report.md:77`: ### Hirshfeld Atomic Charges
- `caffeine\caffeine_final_report.md:1`: # Caffeine Computational Chemistry Report
- `caffeine\caffeine_final_report.md:20`: ### HOMO-LUMO Gap
- `caffeine\caffeine_final_report.md:21`: - **HOMO (Highest Occupied MO):** Orbital 50, Energy = -0.320411 Eh
- `caffeine\caffeine_final_report.md:22`: - **LUMO (Lowest Unoccupied MO):** Orbital 51, Energy = 0.113616 Eh
- `caffeine\caffeine_final_report.md:25`: ## 5. Atomic Charge Analysis
- `caffeine\caffeine_final_report.md:27`: ### Mulliken Atomic Charges
- `caffeine\caffeine_final_report.md:53`: Sum of atomic charges:   -0.0000000
- `caffeine\caffeine_final_report.md:56`: ### Löwdin Atomic Charges
- `caffeine\caffeine_final_report.md:84`: ### Hirshfeld Atomic Charges
- `theobromine\theobromine_final_report.md:1`: # Theobromine Computational Chemistry Report
- `theobromine\theobromine_final_report.md:20`: ### HOMO-LUMO Gap
- `theobromine\theobromine_final_report.md:21`: - **HOMO (Highest Occupied MO):** Orbital 46, Energy = -8.8283 eV = -0.3244 Eh
- `theobromine\theobromine_final_report.md:22`: - **LUMO (Lowest Unoccupied MO):** Orbital 47, Energy = 3.0051 eV = 0.1104 Eh
- `theobromine\theobromine_final_report.md:25`: ## 5. Atomic Charge Analysis
- `theobromine\theobromine_final_report.md:27`: ### Mulliken Atomic Charges
- `theobromine\theobromine_final_report.md:50`: Sum of atomic charges:    0.0000000
- `theobromine\theobromine_final_report.md:53`: ### Löwdin Atomic Charges
- `theobromine\theobromine_final_report.md:78`: ### Hirshfeld Atomic Charges
