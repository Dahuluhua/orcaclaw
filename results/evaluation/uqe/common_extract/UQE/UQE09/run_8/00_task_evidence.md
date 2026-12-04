# Deterministic artifact evidence: UQE09

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 2. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 2/2 |
| SCF convergence marker | 2/2 |
| geometry optimization convergence | 2/2 |
| frequency block | 2/2 |
| final energy | 2/2 |
| enthalpy | 2/2 |
| Gibbs free energy | 2/2 |
| MO table | 2/2 |
| Mulliken charges | 2/2 |
| Loewdin charges | 2/2 |
| Hirshfeld charges | 2/2 |
| TDDFT excited states | 0/2 |
| fosc(P2) table | 0/2 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G*`: 2 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_112a603a91c8 | acetic_acid_opt_freq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -228.968762523840 | -228.90160851 | -228.93401544 |  |  |  | False | `acetic_acid_opt_freq_b3lyp\acetic_acid_opt_freq.out` |
| raw_a91710993828 | acetate_ion_opt_freq_b3lyp | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -228.483439131109 | -228.42944998 | -228.46232720 |  |  |  | False | `acetate_ion_opt_freq_b3lyp\acetate_ion_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `pKa_acetic_acid_report.md:1`: # pKa Calculation for Acetic Acid in Water
- `pKa_acetic_acid_report.md:12`: - ΔG for deprotonation = 30.09 kcal/mol
- `pKa_acetic_acid_report.md:13`: - **Calculated pKa = 22.07**
- `pKa_acetic_acid_report.md:14`: - Experimental pKa = 4.76
- `pKa_acetic_acid_report.md:15`: - Error = 17.31 pKa units
- `pKa_acetic_acid_report.md:18`: The pKa of acetic acid was calculated to be 22.07, compared to the experimental value of 4.76.
- `pKa_acetic_acid_report.md:19`: This represents a deviation of 17.31 pKa units, which is 363.6% from the experimental value.
