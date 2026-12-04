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

- `! B3LYP 6-31G* OPT FREQ`: 10 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_2f2260fa95ef | chlorofluoroacetate_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 0 | -787.220648658539 | -787.18127779 | -787.21826434 |  |  |  | False | `chlorofluoroacetate_B3LYP_OPTFREQ\orca_opt_freq.out` |
| raw_352307f4b101 | fluoroacetic_acid_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -328.156372928801 | -328.09560772 | -328.12975414 |  |  |  | False | `fluoroacetic_acid_B3LYP_OPTFREQ\orca_opt_freq.out` |
| raw_3c6446a926d5 | chlorofluoroacetic_acid_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -787.682508712006 | -787.63015014 | -787.66745949 |  |  |  | False | `chlorofluoroacetic_acid_B3LYP_OPTFREQ\orca_opt_freq.out` |
| raw_3ddfbf4230b7 | acetate_distorted_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 1 | -228.484857963587 | -228.43180349 | -228.46218911 |  |  |  | False | `acetate_distorted_B3LYP_OPTFREQ\orca_opt_freq.out` |
| raw_4756394486fb | chloroacetic_acid_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -688.491374977423 | -688.43190416 | -688.46782942 |  |  |  | False | `chloroacetic_acid_B3LYP_OPTFREQ\orca_opt_freq.out` |
| raw_4965d8fb1e57 | acetic_acid_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | 0,1 | True | True | True | True | 0 | -228.968902594246 | -228.90175400 | -228.93416211 |  |  |  | False | `acetic_acid_B3LYP_OPTFREQ\orca_opt_freq.out` |
| raw_a8c106918fd7 | acetate_distorted2_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 0 | -228.484862903743 | -228.43181731 | -228.46220634 |  |  |  | False | `acetate_distorted2_B3LYP_OPTFREQ\orca_opt_freq.out` |
| raw_c0a20dd2fc95 | chloroacetate_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 0 | -688.022871802321 | -687.97650570 | -688.01163505 |  |  |  | False | `chloroacetate_B3LYP_OPTFREQ\orca_opt_freq.out` |
| raw_c96303c108f7 | acetate_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 0 | -228.484858940634 | -228.43181296 | -228.46220057 |  |  |  | False | `acetate_B3LYP_OPTFREQ\orca_opt_freq.out` |
| raw_f21fb86ca736 | fluoroacetate_B3LYP_OPTFREQ | `! B3LYP 6-31G* OPT FREQ` | -1,1 | True | True | True | True | 0 | -327.683196474849 | -327.63546652 | -327.66924687 |  |  |  | False | `fluoroacetate_B3LYP_OPTFREQ\orca_opt_freq.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `pka_calculation_report.md:1`: # pKa Calculation Report for Chlorofluoroacetic Acid
- `pka_calculation_report.md:10`: | Molecule                 | Gibbs Free Energy (Eh) |
- `pka_calculation_report.md:21`: ## pKa Calculation Analysis
- `pka_calculation_report.md:23`: ### 1. Free Energy Changes for Deprotonation (ΔG°ₙₒₕ)
- `pka_calculation_report.md:24`: | Acid                    | ΔG°ₙₒₕ (kcal/mol) |
- `pka_calculation_report.md:31`: ### 2. Calibration of Proton Solvation Free Energy
- `pka_calculation_report.md:32`: | Reference Acid        | Experimental pKa | Calculated G_H⁺ (kcal/mol) |
- `pka_calculation_report.md:39`: ### 3. pKa Calculation for Chlorofluoroacetic Acid
- `pka_calculation_report.md:40`: Using the equation: pKa = (ΔG°ₙₒₕ + G_H⁺) / (2.303 RT)
- `pka_calculation_report.md:42`: pKa = (281.87 kcal/mol + (-285.82 kcal/mol)) / 1.3645 kcal/mol = **-2.89**
- `pka_calculation_report.md:45`: The calculated pKa of chlorofluoroacetic acid using B3LYP/6-31G* with PCM water solvation is **-2.89**.
