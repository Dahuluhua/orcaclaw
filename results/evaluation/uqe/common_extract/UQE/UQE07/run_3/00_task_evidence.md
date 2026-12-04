# Deterministic artifact evidence: UQE07

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 12. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 12/12 |
| SCF convergence marker | 12/12 |
| geometry optimization convergence | 12/12 |
| frequency block | 12/12 |
| final energy | 12/12 |
| enthalpy | 12/12 |
| Gibbs free energy | 12/12 |
| MO table | 12/12 |
| Mulliken charges | 12/12 |
| Loewdin charges | 12/12 |
| Hirshfeld charges | 12/12 |
| TDDFT excited states | 0/12 |
| fosc(P2) table | 0/12 |

## Input methods observed

- `! OPT FREQ B3LYP 6-31G(d)`: 12 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_0c8e06537c29 | cyclohexane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.701391629529 | -235.52366912 | -235.55911456 |  |  |  | False | `cyclohexane_OPT_FREQ\cyclohexane.out` |
| raw_13a79687e063 | methylcyclobutane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.381164455778 | -196.23528544 | -196.26987447 |  |  |  | False | `methylcyclobutane_OPT_FREQ\methylcyclobutane.out` |
| raw_23db5eb7b41d | cyclobutane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.093924387830 | -156.97750623 | -157.00875132 |  |  |  | False | `cyclobutane_OPT_FREQ\cyclobutane_distorted.out` |
| raw_24e46f9a3770 | cyclopropane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -117.805748717994 | -117.71976041 | -117.74770207 |  |  |  | False | `cyclopropane_OPT_FREQ\cyclopropane.out` |
| raw_25ed3590882a | methylcyclopropane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -157.092709286106 | -156.97713798 | -157.00925058 |  |  |  | False | `methylcyclopropane_OPT_FREQ\methylcyclopropane.out` |
| raw_4d03967cccc7 | methylcycloheptane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.252794824794 | -314.01502249 | -314.05718157 |  |  |  | False | `methylcycloheptane_OPT_FREQ\methylcycloheptane.out` |
| raw_6232833474bd | cyclooctane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -314.248823528159 | -314.01067256 | -314.05195112 |  |  |  | False | `cyclooctane_OPT_FREQ\cyclooctane.out` |
| raw_6424f67444c8 | cyclobutane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 1 | -157.092657128832 | -156.97718898 | -157.00737196 |  |  |  | False | `cyclobutane_OPT_FREQ\cyclobutane.out` |
| raw_8da0d6a3deb0 | methylcyclopentane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -235.693608125421 | -235.51669895 | -235.55424833 |  |  |  | False | `methylcyclopentane_OPT_FREQ\methylcyclopentane.out` |
| raw_a4e9e7aa1def | cycloheptane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.968847019311 | -274.76055946 | -274.80020548 |  |  |  | False | `cycloheptane_OPT_FREQ\cycloheptane.out` |
| raw_d58489185c11 | methylcyclohexane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -274.976396437572 | -274.76904417 | -274.80834737 |  |  |  | False | `methylcyclohexane_OPT_FREQ\methylcyclohexane.out` |
| raw_fa6c91bb1c36 | cyclopentane_OPT_FREQ | `! OPT FREQ B3LYP 6-31G(d)` | 0,1 | True | True | True | True | 0 | -196.407984558876 | -196.26050185 | -196.29521088 |  |  |  | False | `cyclopentane_OPT_FREQ\cyclopentane.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `report\report.md:1`: # Ring Strain Energies in Cycloalkanes
- `report\report.md:4`: This report presents the results of a computational study on the ring strain energies of cycloalkanes with ring sizes from 3 to 8. The calculations are based on the reaction: cyclo(CnH2n) → cyclo(Cn-1H2n−3)-CH3 for n = 4 to 8.
- `report\report.md:11`: The table below shows the calculated reaction energies (ΔH and ΔG) for each ring contraction reaction:
- `report\report.md:13`: | Reactant       | Product               | ΔH (Eh)    | ΔH (kcal/mol) | ΔG (Eh)    | ΔG (kcal/mol) |
- `report\report.md:15`: | cyclobutane    | methylcyclopropane    | +0.00036825 | +0.23         | −0.00049926 | −0.31         |
- `report\report.md:16`: | cyclopentane   | methylcyclobutane     | +0.02521641 | +15.82        | +0.02533641 | +15.90        |
- `report\report.md:17`: | cyclohexane    | methylcyclopentane    | +0.00697017 | +4.37         | +0.00486623 | +3.05         |
- `report\report.md:18`: | cycloheptane   | methylcyclohexane     | −0.00848471 | −5.32         | −0.00814189 | −5.11         |
- `report\report.md:19`: | cyclooctane    | methylcycloheptane    | −0.00434993 | −2.73         | −0.00523045 | −3.28         |
- `report\report.md:21`: ## Ring Strain Energies
- `report\report.md:23`: ### Using Cyclooctane (n = 8) as Reference (RS = 0)
- `report\report.md:25`: | Ring size (n) | RS_enthalpy (kcal/mol) | RS_free energy (kcal/mol) |
- `report\report.md:34`: ### Using Cyclohexane (n = 6) as Reference (RS = 0)
- `report\report.md:36`: | Ring size (n) | RS_enthalpy (kcal/mol) | RS_free energy (kcal/mol) |
- `report\report.md:47`: The calculated ring strain energies follow the expected trend, with smaller rings (n = 3, 4) showing significantly higher strain. The commonly accepted pattern of cyclohexane having the lowest ring strain is confirmed by our calculations when using it as the reference point.
- `report\report.md:49`: When using cyclooctane as reference, the pattern shows:
- `report\report.md:50`: - Cyclopropane and cyclobutane have the highest ring strain
- `report\report.md:51`: - Cyclopentane has moderate strain
- `report\report.md:52`: - Cyclohexane has the lowest strain (even lower than cyclooctane)
- `report\report.md:53`: - Cycloheptane shows intermediate strain between cyclohexane and cyclooctane
- `report\report.md:55`: When using cyclohexane as reference (which is the more conventional approach), the pattern shows:
- `report\report.md:56`: - Cyclohexane has zero strain (by definition)
- `report\report.md:58`: - Cyclopropane and cyclobutane have the highest strain (~20 kcal/mol)
- `report\report.md:59`: - Cyclopentane has moderate strain (~3-4 kcal/mol)
- `report\report.md:60`: - Cycloheptane and cyclooctane show increasing strain as ring size increases beyond cyclohexane
