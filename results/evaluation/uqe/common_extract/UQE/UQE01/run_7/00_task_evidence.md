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
| raw_4e9ade8c914f | aspirin_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -644.479445662265 | -644.29822966 | -644.34693875 |  |  |  | False | `aspirin\aspirin_HF_OPT_FREQ\aspirin.out` |
| raw_6e46632f87b2 | caffeine_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -675.837324685682 | -675.62068918 | -675.67183508 |  |  |  | False | `caffeine\caffeine_HF_OPT_FREQ\caffeine.out` |
| raw_e6be02621d3f | theobromine_HF_OPT_FREQ | `! OPT FREQ HF def2-SVP` | 0,1 | True | True | True | True | 0 | -636.837819211777 | -636.65232316 | -636.70030665 |  |  |  | False | `theobromine\theobromine_HF_OPT_FREQ\theobromine.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `aspirin\aspirin_final_report.md:1`: # Computational Chemistry Report: Acetylsalicylic Acid (Aspirin)
- `aspirin\aspirin_final_report.md:69`: Multiplicity       :   1
- `aspirin\aspirin_final_report.md:152`: ## HOMO-LUMO Gap
- `aspirin\aspirin_final_report.md:153`: HOMO (No. 46): -9.5149 eV
- `aspirin\aspirin_final_report.md:154`: LUMO (No. 47): 2.1847 eV
- `aspirin\aspirin_final_report.md:155`: HOMO-LUMO gap: 11.6996 eV
- `aspirin\aspirin_final_report.md:158`: ## Mulliken Atomic Charges
- `aspirin\aspirin_final_report.md:159`: Key: MULLIKEN ATOMIC CHARGES
- `aspirin\aspirin_final_report.md:181`: Sum of atomic charges:    0.0000000
- `aspirin\aspirin_final_report.md:185`: ## Löwdin Atomic Charges
- `aspirin\aspirin_final_report.md:186`: Key: LOEWDIN ATOMIC CHARGES
- `aspirin\aspirin_final_report.md:211`: ## Hirshfeld Atomic Charges
- `aspirin\aspirin_final_report.md:212`: Key: HIRSHFELD ANALYSIS
- `aspirin\aspirin_final_report.md:217`: ATOM     CHARGE      SPIN
- `aspirin_report\dipole_moment.md:5`: Multiplicity       :   1
- `aspirin_report\hirshfeld_charges.md:1`: Key: HIRSHFELD ANALYSIS
- `aspirin_report\hirshfeld_charges.md:6`: ATOM     CHARGE      SPIN
- `aspirin_report\homo_lumo_gap.md:1`: HOMO (No. 46): -9.5149 eV
- `aspirin_report\homo_lumo_gap.md:2`: LUMO (No. 47): 2.1847 eV
- `aspirin_report\homo_lumo_gap.md:3`: HOMO-LUMO gap: 11.6996 eV
- `aspirin_report\loewdin_charges.md:1`: Key: LOEWDIN ATOMIC CHARGES
- `aspirin_report\mulliken_charges.md:1`: Key: MULLIKEN ATOMIC CHARGES
- `aspirin_report\mulliken_charges.md:23`: Sum of atomic charges:    0.0000000
- `caffeine\caffeine_final_report.md:1`: # Computational Chemistry Report: Caffeine
- `caffeine\caffeine_final_report.md:116`: Multiplicity       :   1
- `caffeine\caffeine_final_report.md:203`: ## HOMO-LUMO Gap
- `caffeine\caffeine_final_report.md:206`: | HOMO    | 2.0        | -8.7188      |
- `caffeine\caffeine_final_report.md:207`: | LUMO    | 0.0        | 3.0917      |
- `caffeine\caffeine_final_report.md:209`: HOMO-LUMO gap: 11.8105 eV
- `caffeine\caffeine_final_report.md:212`: ## Mulliken Atomic Charges
- `caffeine\caffeine_final_report.md:213`: Key: MULLIKEN ATOMIC CHARGES
- `caffeine\caffeine_final_report.md:238`: Sum of atomic charges:   -0.0000000
- `caffeine\caffeine_final_report.md:242`: ## Löwdin Atomic Charges
- `caffeine\caffeine_final_report.md:243`: Key: LOEWDIN ATOMIC CHARGES
- `caffeine\caffeine_final_report.md:271`: ## Hirshfeld Atomic Charges
- `caffeine\caffeine_final_report.md:272`: Key: HIRSHFELD ANALYSIS
- `caffeine\caffeine_final_report.md:277`: ATOM     CHARGE      SPIN
- `caffeine\caffeine_report\dipole_moment.md:5`: Multiplicity       :   1
- `caffeine\caffeine_report\hirshfeld_charges.md:1`: Key: HIRSHFELD ANALYSIS
- `caffeine\caffeine_report\hirshfeld_charges.md:6`: ATOM     CHARGE      SPIN
- `caffeine\caffeine_report\homo_lumo_gap.md:3`: | HOMO    | 2.0        | -8.7188      |
- `caffeine\caffeine_report\homo_lumo_gap.md:4`: | LUMO    | 0.0        | 3.0917      |
- `caffeine\caffeine_report\homo_lumo_gap.md:6`: HOMO-LUMO gap: 11.8105 eV
- `caffeine\caffeine_report\loewdin_charges.md:1`: Key: LOEWDIN ATOMIC CHARGES
- `caffeine\caffeine_report\mulliken_charges.md:1`: Key: MULLIKEN ATOMIC CHARGES
- `caffeine\caffeine_report\mulliken_charges.md:26`: Sum of atomic charges:   -0.0000000
- `theobromine\theobromine_final_report.md:1`: # Computational Chemistry Report: Theobromine
- `theobromine\theobromine_final_report.md:64`: Multiplicity       :   1
- `theobromine\theobromine_final_report.md:147`: ## HOMO-LUMO Gap
- `theobromine\theobromine_final_report.md:209`: **HOMO:** Orbital 46 at -8.8283 eV
- `theobromine\theobromine_final_report.md:210`: **LUMO:** Orbital 47 at 3.0051 eV
- `theobromine\theobromine_final_report.md:211`: **HOMO-LUMO gap:** 11.8334 eV
- `theobromine\theobromine_final_report.md:214`: ## Mulliken Atomic Charges
- `theobromine\theobromine_final_report.md:215`: Key: MULLIKEN ATOMIC CHARGES
- `theobromine\theobromine_final_report.md:237`: Sum of atomic charges:    0.0000000
- `theobromine\theobromine_final_report.md:241`: ## Löwdin Atomic Charges
- `theobromine\theobromine_final_report.md:242`: Key: LOEWDIN ATOMIC CHARGES
- `theobromine\theobromine_final_report.md:267`: ## Hirshfeld Atomic Charges
- `theobromine\theobromine_final_report.md:268`: Key: HIRSHFELD ANALYSIS
- `theobromine\theobromine_final_report.md:273`: ATOM     CHARGE      SPIN
- `theobromine_report\dipole_moment.md:5`: Multiplicity       :   1
- `theobromine_report\hirshfeld_charges.md:1`: Key: HIRSHFELD ANALYSIS
- `theobromine_report\hirshfeld_charges.md:6`: ATOM     CHARGE      SPIN
- `theobromine_report\homo_lumo_gap.md:62`: **HOMO:** Orbital 46 at -8.8283 eV
- `theobromine_report\homo_lumo_gap.md:63`: **LUMO:** Orbital 47 at 3.0051 eV
- `theobromine_report\homo_lumo_gap.md:64`: **HOMO-LUMO gap:** 11.8334 eV
- `theobromine_report\loewdin_charges.md:1`: Key: LOEWDIN ATOMIC CHARGES
- `theobromine_report\mulliken_charges.md:1`: Key: MULLIKEN ATOMIC CHARGES
- `theobromine_report\mulliken_charges.md:23`: Sum of atomic charges:    0.0000000
