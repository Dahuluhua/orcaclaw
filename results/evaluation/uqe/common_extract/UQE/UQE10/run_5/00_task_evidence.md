# Deterministic artifact evidence: UQE10

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 10. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 10/10 |
| SCF convergence marker | 10/10 |
| geometry optimization convergence | 10/10 |
| frequency block | 10/10 |
| final energy | 10/10 |
| enthalpy | 10/10 |
| Gibbs free energy | 10/10 |
| MO table | 10/10 |
| Mulliken charges | 10/10 |
| Loewdin charges | 10/10 |
| Hirshfeld charges | 10/10 |
| TDDFT excited states | 0/10 |
| fosc(P2) table | 0/10 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G* TightSCF`: 10 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_0137d2dd6a34 | chloroacetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | -1,1 | True | True | True | True | 0 | -688.026796610373 | -687.98037731 | -688.01551707 |  |  |  | False | `chloroacetate_ion_optfreq\chloroacetate_ion_distorted_optfreq.out` |
| raw_2fb0f65a6ead | fluoroacetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | -1,1 | True | True | True | True | 0 | -327.688653264137 | -327.64089894 | -327.67463146 |  |  |  | False | `fluoroacetate_ion_optfreq\fluoroacetate_ion_optfreq.out` |
| raw_30bca57a8259 | fluoroacetic_acid_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | 0,1 | True | True | True | True | 0 | -328.155220323062 | -328.09453442 | -328.12863423 |  |  |  | False | `fluoroacetic_acid_optfreq\fluoroacetic_acid_optfreq.out` |
| raw_4eb6c2ad68d1 | acetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | -1,1 | True | True | True | True | 0 | -228.492577252726 | -228.43852461 | -228.47065691 |  |  |  | False | `acetate_ion_optfreq\acetate_ion_distorted_optfreq.out` |
| raw_6accc7114c0a | chloroacetic_acid_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | 0,1 | True | True | True | True | 0 | -688.490657855742 | -688.43125949 | -688.46673515 |  |  |  | False | `chloroacetic_acid_optfreq\chloroacetic_acid_optfreq.out` |
| raw_88e13b2e4534 | acetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | -1,1 | True | True | True | True | 0 | -228.492568843939 | -228.43947940 | -228.46983079 |  |  |  | False | `acetate_ion_optfreq\acetate_ion_optfreq.out` |
| raw_8f0e1c82d28b | acetic_acid_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | 0,1 | True | True | True | True | 0 | -228.968095841155 | -228.90116281 | -228.93357969 |  |  |  | False | `acetic_acid_optfreq\acetic_acid_optfreq.out` |
| raw_b9688a83eacd | chloroacetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | -1,1 | True | True | True | True | 1 | -688.023596481266 | -687.97786490 | -688.01128526 |  |  |  | False | `chloroacetate_ion_optfreq\chloroacetate_ion_optfreq.out` |
| raw_bf5406cdc1f8 | chlorofluoroacetate_ion_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | -1,1 | True | True | True | True | 0 | -787.223585418413 | -787.18410618 | -787.22094173 |  |  |  | False | `chlorofluoroacetate_ion_optfreq\chlorofluoroacetate_ion_optfreq.out` |
| raw_f1f5a8285f14 | chlorofluoroacetic_acid_optfreq | `! OPT FREQ B3LYP 6-31G* TightSCF` | 0,1 | True | True | True | True | 0 | -787.681546271710 | -787.62943092 | -787.66671423 |  |  |  | False | `chlorofluoroacetic_acid_optfreq\chlorofluoroacetic_acid_optfreq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `pka_calculation_report.md:1`: # pKa Calculation for Chlorofluoroacetic Acid
- `pka_calculation_report.md:6`: - All structures optimized and verified as true minima (no imaginary frequencies)
- `pka_calculation_report.md:10`: | Molecule | Gibbs Free Energy (Hartree) |
- `pka_calculation_report.md:21`: ## Calculated ΔG Values for Deprotonation (kJ/mol)
- `pka_calculation_report.md:23`: | Acid | ΔG (kJ/mol) | Uncalibrated pKa | Calibration Factor | Calibrated pKa |
- `pka_calculation_report.md:30`: ## Calibration Statistics
- `pka_calculation_report.md:31`: - Average calibration factor: -206.36
- `pka_calculation_report.md:32`: - Standard deviation of calibration factors: 1.42
- `pka_calculation_report.md:38`: - Acetic acid (baseline): pKa = 4.76
- `pka_calculation_report.md:39`: - Effect of adding F: Δ(pKa) = -2.17
- `pka_calculation_report.md:40`: - Effect of adding Cl: Δ(pKa) = -1.90
- `pka_calculation_report.md:41`: - Predicted effect of adding both F and Cl: Δ(pKa) = -6.08
- `pka_calculation_report.md:44`: Based on our B3LYP/6-31G* calculations with PCM water solvation and calibration using known carboxylic acids, the predicted pKa of chlorofluoroacetic acid is **-1.32**.
- `pka_calculation_report.md:46`: The halogen substituents significantly increase the acidity of the carboxylic acid group, with fluorine having a slightly stronger effect than chlorine. The combined effect of both halogens results in a highly acidic compound, with a predicted pKa of -1.32, which is approximately 6.08 units lower than acetic acid.
