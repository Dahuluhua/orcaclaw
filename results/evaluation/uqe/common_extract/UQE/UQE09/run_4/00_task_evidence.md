# Deterministic artifact evidence: UQE09

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 5. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 5/5 |
| SCF convergence marker | 5/5 |
| geometry optimization convergence | 5/5 |
| frequency block | 5/5 |
| final energy | 5/5 |
| enthalpy | 5/5 |
| Gibbs free energy | 5/5 |
| MO table | 5/5 |
| Mulliken charges | 5/5 |
| Loewdin charges | 5/5 |
| Hirshfeld charges | 5/5 |
| TDDFT excited states | 0/5 |
| fosc(P2) table | 0/5 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G*`: 5 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_2ec2b2a601c1 | acetate_distorted3_B3LYP_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -228.484932584504 | -228.43089790 | -228.46317825 |  |  |  | False | `acetate_distorted3_B3LYP_OPT_FREQ\acetate_distorted3_opt_freq.out` |
| raw_65b0c392bfc5 | acetic_acid_B3LYP_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -228.968915667694 | -228.90176130 | -228.93414747 |  |  |  | False | `acetic_acid_B3LYP_OPT_FREQ\acetic_acid_opt_freq.out` |
| raw_7defead08518 | acetate_distorted_B3LYP_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 1 | -228.484857702170 | -228.43181493 | -228.46220467 |  |  |  | False | `acetate_distorted_B3LYP_OPT_FREQ\acetate_distorted_opt_freq.out` |
| raw_b4ab8a2e79d1 | acetate_distorted2_B3LYP_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -228.484865080396 | -228.43180568 | -228.46219106 |  |  |  | False | `acetate_distorted2_B3LYP_OPT_FREQ\acetate_distorted2_opt_freq.out` |
| raw_e330f7dad811 | acetate_B3LYP_OPT_FREQ | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -228.484862238781 | -228.43179958 | -228.46218393 |  |  |  | False | `acetate_B3LYP_OPT_FREQ\acetate_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `pKa_calculation_report.md:1`: # Calculation of pKa for Acetic Acid in Water
- `pKa_calculation_report.md:10`: 1. Optimized geometry of acetic acid (CH₃COOH) with charge=0, multiplicity=1
- `pKa_calculation_report.md:11`: 2. Optimized geometry of acetate ion (CH₃COO⁻) with charge=-1, multiplicity=1
- `pKa_calculation_report.md:12`: 3. Calculated the Gibbs free energy difference for the deprotonation reaction
- `pKa_calculation_report.md:18`: Both molecules were successfully optimized to true minima (no imaginary frequencies):
- `pKa_calculation_report.md:23`: | Species | Gibbs Free Energy (G) |
- `pKa_calculation_report.md:33`: ### pKa Calculation
- `pKa_calculation_report.md:34`: - **Raw calculated pKa**: 21.72
- `pKa_calculation_report.md:35`: - **Experimental pKa**: 4.76
- `pKa_calculation_report.md:39`: The significant difference between calculated and experimental pKa values is common in computational chemistry and can be attributed to:
- `pKa_calculation_report.md:49`: - Using an isodesmic reaction approach with a reference acid of known pKa
- `pKa_calculation_report.md:53`: The pKa calculation of acetic acid using B3LYP/6-31G* with CPCM solvation yields a value of 21.72, which overestimates the experimental value of 4.76. This is consistent with known limitations of computational approaches to acid dissociation calculations.
