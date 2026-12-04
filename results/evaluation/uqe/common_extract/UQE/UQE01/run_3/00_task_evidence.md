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
| raw_189223647ac0 | acetylsalicylic_acid_HF_OPTFREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -644.479445662255 | -644.29822966 | -644.34693875 |  |  |  | False | `acetylsalicylic_acid_HF_OPTFREQ\acetylsalicylic_acid_HF_OPTFREQ.out` |
| raw_3eec1dc75abd | caffeine_HF_OPTFREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -675.837324685682 | -675.62068918 | -675.67183508 |  |  |  | False | `caffeine_HF_OPTFREQ\caffeine_HF_OPTFREQ.out` |
| raw_7291feaa8dbc | theobromine_HF_OPTFREQ | `! HF def2-SVP OPT FREQ` | 0,1 | True | True | True | True | 0 | -636.837819211777 | -636.65232316 | -636.70030665 |  |  |  | False | `theobromine_HF_OPTFREQ\theobromine_HF_OPTFREQ.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `acetylsalicylic_acid_HF_OPTFREQ\acetylsalicylic_acid_report.md:1`: # Acetylsalicylic Acid - Computational Chemistry Report (HF/def2-SVP)
- `acetylsalicylic_acid_HF_OPTFREQ\acetylsalicylic_acid_report.md:37`: Multiplicity       :   1
- `acetylsalicylic_acid_HF_OPTFREQ\acetylsalicylic_acid_report.md:7790`: * MULLIKEN POPULATION ANALYSIS *
- `acetylsalicylic_acid_HF_OPTFREQ\acetylsalicylic_acid_report.md:7795`: Key: MULLIKEN ATOMIC CHARGES
- `acetylsalicylic_acid_HF_OPTFREQ\acetylsalicylic_acid_report.md:7817`: Sum of atomic charges:   -0.0000000
- `acetylsalicylic_acid_HF_OPTFREQ\acetylsalicylic_acid_report.md:7821`: Key: LOEWDIN ATOMIC CHARGES
- `acetylsalicylic_acid_HF_OPTFREQ\acetylsalicylic_acid_report.md:7846`: Key: HIRSHFELD ANALYSIS
- `acetylsalicylic_acid_HF_OPTFREQ\acetylsalicylic_acid_report.md:7851`: ATOM     CHARGE      SPIN
- `caffeine_HF_OPTFREQ\caffeine_report.md:1`: # Caffeine - Computational Chemistry Report (HF/def2-SVP)
- `caffeine_HF_OPTFREQ\caffeine_report.md:81`: Multiplicity       :   1
- `caffeine_HF_OPTFREQ\caffeine_report.md:7828`: * MULLIKEN POPULATION ANALYSIS *
- `caffeine_HF_OPTFREQ\caffeine_report.md:7833`: Key: MULLIKEN ATOMIC CHARGES
- `caffeine_HF_OPTFREQ\caffeine_report.md:7858`: Sum of atomic charges:   -0.0000000
- `theobromine_HF_OPTFREQ\theobromine_report.md:1`: # Theobromine - Computational Chemistry Report (HF/def2-SVP)
- `theobromine_HF_OPTFREQ\theobromine_report.md:37`: Multiplicity       :   1
- `theobromine_HF_OPTFREQ\theobromine_report.md:7808`: * MULLIKEN POPULATION ANALYSIS *
- `theobromine_HF_OPTFREQ\theobromine_report.md:7813`: Key: MULLIKEN ATOMIC CHARGES
- `theobromine_HF_OPTFREQ\theobromine_report.md:7835`: Sum of atomic charges:    0.0000000
