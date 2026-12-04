# Deterministic artifact evidence: UQE09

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

- `! OPT FREQ B3LYP 6-31G*`: 4 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_00e7296e5210 | acetate | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 1 | -228.484857963587 | -228.43180349 | -228.46218911 |  |  |  | False | `acetate\acetate_distorted_opt_freq.out` |
| raw_2bda2bad045f | acetate | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -228.484858940634 | -228.43181296 | -228.46220057 |  |  |  | False | `acetate\acetate_opt_freq.out` |
| raw_886f79e78d3c | acetic_acid | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -228.968762523840 | -228.90160851 | -228.93401544 |  |  |  | False | `acetic_acid\acetic_acid_opt_freq.out` |
| raw_9b475b1004d3 | acetate | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -228.484862903743 | -228.43181731 | -228.46220634 |  |  |  | False | `acetate\acetate_distorted2_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `acetic_acid_pKa_report.md:1`: # pKa Calculation Report for Acetic Acid
- `acetic_acid_pKa_report.md:9`: The pKa was calculated using the Gibbs free energies of the species involved in the deprotonation reaction:
- `acetic_acid_pKa_report.md:15`: - Charge: 0, Multiplicity: 1
- `acetic_acid_pKa_report.md:16`: - Gibbs free energy: -228.93401544 Hartree
- `acetic_acid_pKa_report.md:19`: - Charge: -1, Multiplicity: 1
- `acetic_acid_pKa_report.md:20`: - Gibbs free energy: -228.46220634 Hartree
- `acetic_acid_pKa_report.md:26`: - ΔG° = G°(A⁻) + G°(H⁺) - G°(HA) = 0.04800910 Hartree = 30.13 kcal/mol
- `acetic_acid_pKa_report.md:27`: - pKa = ΔG°/(2.303·RT) = 30.13/1.364 = 22.09
- `acetic_acid_pKa_report.md:30`: The calculated pKa of acetic acid in water at the B3LYP/6-31G* level of theory with CPCM solvation is **22.09**.
- `acetic_acid_pKa_report.md:33`: - The experimental pKa of acetic acid is approximately 4.76.
