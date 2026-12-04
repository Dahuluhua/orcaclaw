# Deterministic artifact evidence: UQE10

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 9. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 9/9 |
| SCF convergence marker | 9/9 |
| geometry optimization convergence | 9/9 |
| frequency block | 9/9 |
| final energy | 9/9 |
| enthalpy | 9/9 |
| Gibbs free energy | 9/9 |
| MO table | 9/9 |
| Mulliken charges | 9/9 |
| Loewdin charges | 9/9 |
| Hirshfeld charges | 9/9 |
| TDDFT excited states | 0/9 |
| fosc(P2) table | 0/9 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G*`: 9 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_082515f2019e | fluoroacetic_acid_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -328.156402661067 | -328.09559975 | -328.12969669 |  |  |  | False | `molecules\fluoroacetic_acid_opt_freq\fluoroacetic_acid_opt_freq.out` |
| raw_1e38b0616767 | fluoroacetate_ion_opt_freq | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -327.683236985872 | -327.63548982 | -327.66919173 |  |  |  | False | `molecules\fluoroacetate_ion_opt_freq\fluoroacetate_ion_opt_freq.out` |
| raw_223aaa659e0f | acetate_ion_opt_freq | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -228.484861156037 | -228.43086933 | -228.46374327 |  |  |  | False | `molecules\acetate_ion_opt_freq\acetate_ion_opt_freq.out` |
| raw_9839b0c42f0a | acetic_acid_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -228.968902594246 | -228.90175400 | -228.93416211 |  |  |  | False | `molecules\acetic_acid_opt_freq\acetic_acid_opt_freq.out` |
| raw_9cbe4ab8793e | chloroacetate_ion_distorted_opt_freq | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -688.022873423492 | -687.97651092 | -688.01164310 |  |  |  | False | `molecules\chloroacetate_ion_distorted_opt_freq\chloroacetate_ion_distorted_opt_freq.out` |
| raw_c1d723b2103e | chloroacetic_acid_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -688.491371466303 | -688.43188220 | -688.46791927 |  |  |  | False | `molecules\chloroacetic_acid_opt_freq\chloroacetic_acid_opt_freq.out` |
| raw_cf537da7894b | chlorofluoroacetate_ion_opt_freq | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 0 | -787.220621920214 | -787.18125775 | -787.21830074 |  |  |  | False | `molecules\chlorofluoroacetate_ion_opt_freq\chlorofluoroacetate_ion_opt_freq.out` |
| raw_e55c0469f580 | chloroacetate_ion_opt_freq | `! OPT FREQ B3LYP 6-31G*` | -1,1 | True | True | True | True | 1 | -688.018664689382 | -687.97299797 | -688.00648445 |  |  |  | False | `molecules\chloroacetate_ion_opt_freq\chloroacetate_ion_opt_freq.out` |
| raw_eaba2f8b805f | chlorofluoroacetic_acid_opt_freq | `! OPT FREQ B3LYP 6-31G*` | 0,1 | True | True | True | True | 0 | -787.682526948661 | -787.63015485 | -787.66752444 |  |  |  | False | `molecules\chlorofluoroacetic_acid_opt_freq\chlorofluoroacetic_acid_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `pKa_calculation_results.md:1`: # pKa Calculation Results for Chlorofluoroacetic Acid
- `pKa_calculation_results.md:7`: ## Gibbs Free Energies (Hartree)
- `pKa_calculation_results.md:23`: ## Calibration of H+ Solvation Energy
- `pKa_calculation_results.md:24`: Using known experimental pKa values:
- `pKa_calculation_results.md:25`: - Acetic acid: pKa = 4.76 → G_H+ = -288.70 kcal/mol
- `pKa_calculation_results.md:26`: - Fluoroacetic acid: pKa = 2.586 → G_H+ = -285.44 kcal/mol
- `pKa_calculation_results.md:27`: - Chloroacetic acid: pKa = 2.86 → G_H+ = -282.42 kcal/mol
- `pKa_calculation_results.md:28`: - Calibrated G_H+ = -285.52 kcal/mol (average)
- `pKa_calculation_results.md:31`: - pKa = 0.2382 * ΔG + -65.7207
- `pKa_calculation_results.md:34`: ## Validation of Calibration
- `pKa_calculation_results.md:35`: Prediction of known pKa values using average G_H+ approach:
- `pKa_calculation_results.md:40`: ## Predicted pKa of Chlorofluoroacetic Acid
