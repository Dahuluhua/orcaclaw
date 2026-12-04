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
| raw_2edbcf376852 | theobromine_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -636.837819211777 | -636.65232316 | -636.70030665 |  |  |  | False | `theobromine_opt_freq\theobromine.out` |
| raw_586ef8a8df5b | caffeine_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -675.837324685678 | -675.62068918 | -675.67183508 |  |  |  | False | `caffeine_opt_freq\caffeine.out` |
| raw_f9b58e82499a | aspirin_opt_freq | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -644.479445662265 | -644.29822966 | -644.34693875 |  |  |  | False | `aspirin_opt_freq\aspirin.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `reports\aspirin_report.md:1`: # Computational Chemistry Report: Acetylsalicylic Acid (Aspirin)
- `reports\aspirin_report.md:6`: - **Charge**: 0
- `reports\aspirin_report.md:7`: - **Multiplicity**: 1
- `reports\aspirin_report.md:55`: - **HOMO Energy**: -9.51 eV
- `reports\aspirin_report.md:56`: - **LUMO Energy**: 2.18 eV
- `reports\aspirin_report.md:57`: - **HOMO-LUMO Gap**: 11.70 eV
- `reports\aspirin_report.md:62`: | 45 | 2.000 | -0.364012   | -9.9053   | (HOMO-1)
- `reports\aspirin_report.md:63`: | 46 | 2.000 | -0.349666   | -9.5149   | ← HOMO
- `reports\aspirin_report.md:64`: | 47 | 0.000 |  0.080286   |  2.1847   | ← LUMO
- `reports\aspirin_report.md:68`: ## 8. Atomic Charge Analysis
- `reports\aspirin_report.md:70`: ### Mulliken Atomic Charges
- `reports\aspirin_report.md:95`: ### Löwdin Atomic Charges
- `reports\aspirin_report.md:120`: ### Hirshfeld Atomic Charges
- `reports\caffeine_report.md:1`: # Computational Chemistry Report: Caffeine
- `reports\caffeine_report.md:6`: - **Charge**: 0
- `reports\caffeine_report.md:7`: - **Multiplicity**: 1
- `reports\caffeine_report.md:58`: - **HOMO Energy**: -8.72 eV
- `reports\caffeine_report.md:59`: - **LUMO Energy**: 3.09 eV
- `reports\caffeine_report.md:60`: - **HOMO-LUMO Gap**: 11.81 eV
- `reports\caffeine_report.md:65`: | 50 | 2.000 | -8.72    |  ← HOMO
- `reports\caffeine_report.md:66`: | 51 | 0.000 |  3.09    |  ← LUMO
- `reports\caffeine_report.md:72`: ## 8. Atomic Charge Analysis
- `reports\caffeine_report.md:74`: ### Mulliken Atomic Charges
- `reports\caffeine_report.md:102`: ### Löwdin Atomic Charges
- `reports\caffeine_report.md:130`: ### Hirshfeld Atomic Charges
- `reports\summary_report.md:25`: | Molecule | Point Group | Dipole Moment (D) | HOMO (eV) | LUMO (eV) | HOMO-LUMO Gap (eV) |
- `reports\summary_report.md:31`: ## Individual Reports
- `reports\summary_report.md:32`: For detailed information on each molecule, please see the individual reports:
- `reports\summary_report.md:33`: - [Caffeine Report](caffeine_report.md)
- `reports\summary_report.md:34`: - [Theobromine Report](theobromine_report.md)
- `reports\summary_report.md:35`: - [Aspirin Report](aspirin_report.md)
- `reports\theobromine_report.md:1`: # Computational Chemistry Report: Theobromine
- `reports\theobromine_report.md:6`: - **Charge**: 0
- `reports\theobromine_report.md:7`: - **Multiplicity**: 1
- `reports\theobromine_report.md:55`: - **HOMO Energy**: -8.83 eV
- `reports\theobromine_report.md:56`: - **LUMO Energy**: 3.01 eV
- `reports\theobromine_report.md:57`: - **HOMO-LUMO Gap**: 11.84 eV
- `reports\theobromine_report.md:63`: | 46 | 2.000 | -0.324434   | -8.8283   |  ← HOMO
- `reports\theobromine_report.md:64`: | 47 | 0.000 |  0.110437   |  3.0051   |  ← LUMO
- `reports\theobromine_report.md:67`: ## 8. Atomic Charge Analysis
- `reports\theobromine_report.md:69`: ### Mulliken Atomic Charges
- `reports\theobromine_report.md:94`: ### Löwdin Atomic Charges
- `reports\theobromine_report.md:119`: ### Hirshfeld Atomic Charges
