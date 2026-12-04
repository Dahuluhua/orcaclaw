# Deterministic artifact evidence: UQE10

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 8. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 8/8 |
| SCF convergence marker | 8/8 |
| geometry optimization convergence | 8/8 |
| frequency block | 8/8 |
| final energy | 8/8 |
| enthalpy | 8/8 |
| Gibbs free energy | 8/8 |
| MO table | 8/8 |
| Mulliken charges | 8/8 |
| Loewdin charges | 8/8 |
| Hirshfeld charges | 8/8 |
| TDDFT excited states | 0/8 |
| fosc(P2) table | 0/8 |

## Input methods observed

- `! B3LYP 6-31G* OPT FREQ`: 8 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_07736f6d4e0f | chloroacetate_opt_freq | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 1 | -688.023591934975 | -687.97786915 | -688.01129175 |  |  |  | False | `pKa_calculation\chloroacetate\chloroacetate_opt_freq\chloroacetate_opt_freq.out` |
| raw_2fed87f17110 | fluoroacetate_opt_freq | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 0 | -327.688653324148 | -327.64089908 | -327.67463119 |  |  |  | False | `pKa_calculation\fluoroacetate\fluoroacetate_opt_freq\fluoroacetate_opt_freq.out` |
| raw_655610f56b71 | acetic_acid_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -228.968085976549 | -228.90118286 | -228.93361831 |  |  |  | False | `pKa_calculation\acetic_acid\acetic_acid_opt_freq\acetic_acid_opt_freq.out` |
| raw_8ddfd45c3d4b | fluoroacetic_acid_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -328.155968315810 | -328.09541480 | -328.12949641 |  |  |  | False | `pKa_calculation\fluoroacetic_acid\fluoroacetic_acid_opt_freq\fluoroacetic_acid_opt_freq.out` |
| raw_970a32cd2651 | chloroacetic_acid_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -688.490648871651 | -688.43125176 | -688.46680739 |  |  |  | False | `pKa_calculation\chloroacetic_acid\chloroacetic_acid_opt_freq\chloroacetic_acid_opt_freq.out` |
| raw_adff798be7d4 | acetate_opt_freq | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 0 | -228.492568845220 | -228.43947935 | -228.46983074 |  |  |  | False | `pKa_calculation\acetate\acetate_opt_freq\acetate_opt_freq.out` |
| raw_b0c2a0015afd | chlorofluoroacetic_acid_opt_freq | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -787.681550418626 | -787.62942808 | -787.66670163 |  |  |  | False | `pKa_calculation\chlorofluoroacetic_acid\chlorofluoroacetic_acid_opt_freq\chlorofluoroacetic_acid_opt_freq.out` |
| raw_e195cd98b953 | chlorofluoroacetate_opt_freq | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 0 | -787.223585419164 | -787.18410619 | -787.22094175 |  |  |  | False | `pKa_calculation\chlorofluoroacetate\chlorofluoroacetate_opt_freq\chlorofluoroacetate_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `pKa_calculation\pKa_results_summary.md:1`: # pKa Calculation of Chlorofluoroacetic Acid
- `pKa_calculation\pKa_results_summary.md:4`: The pKa of chlorofluoroacetic acid has been calculated using B3LYP/6-31G* with CPCM water solvation. The calculation was calibrated using the known experimental pKa values of three related carboxylic acids.
- `pKa_calculation\pKa_results_summary.md:6`: **Final predicted pKa of chlorofluoroacetic acid: 3.48**
- `pKa_calculation\pKa_results_summary.md:11`: 3. Calibration using experimental pKa values of reference acids:
- `pKa_calculation\pKa_results_summary.md:12`: - Acetic acid (pKa = 4.76)
- `pKa_calculation\pKa_results_summary.md:13`: - Fluoroacetic acid (pKa = 2.586)
- `pKa_calculation\pKa_results_summary.md:14`: - Chloroacetic acid (pKa = 2.86)
- `pKa_calculation\pKa_results_summary.md:35`: ## Deprotonation Free Energies and Calculated pKa Values
- `pKa_calculation\pKa_results_summary.md:37`: | Acid | ΔG (Eh) | ΔG (kJ/mol) | Calculated pKa | Experimental pKa | Predicted pKa |
- `pKa_calculation\pKa_results_summary.md:44`: ## Calibration Model
- `pKa_calculation\pKa_results_summary.md:45`: A linear regression model was used to relate calculated pKa values to experimental values:
- `pKa_calculation\pKa_results_summary.md:47`: pKa_experimental = -0.589 × pKa_calculated + 98.892
- `pKa_calculation\pKa_results_summary.md:49`: This calibration accounts for systematic errors in the DFT calculations and the unknown free energy of the solvated proton.
- `pKa_calculation\pKa_results_summary.md:52`: The calculated pKa of chlorofluoroacetic acid (3.48) suggests that it is a stronger acid than acetic acid (pKa = 4.76) but slightly weaker than fluoroacetic acid (pKa = 2.59) and chloroacetic acid (pKa = 2.86). This is consistent with the expectation that the electron-withdrawing effects of both chlorine and fluorine substituents increase the acidity of the carboxylic acid.
