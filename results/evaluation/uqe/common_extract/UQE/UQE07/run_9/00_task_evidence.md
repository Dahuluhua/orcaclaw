# Deterministic artifact evidence: UQE07

This file is an index of observed facts. It does not assign scores and does not infer missing success.
Unique ORCA records: 11. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.

## Coverage from unique raw outputs

| fact | observed records |
|---|---:|
| normal termination | 11/11 |
| SCF convergence marker | 11/11 |
| geometry optimization convergence | 11/11 |
| frequency block | 11/11 |
| final energy | 11/11 |
| enthalpy | 11/11 |
| Gibbs free energy | 11/11 |
| MO table | 11/11 |
| Mulliken charges | 11/11 |
| Loewdin charges | 11/11 |
| Hirshfeld charges | 11/11 |
| TDDFT excited states | 0/11 |
| fosc(P2) table | 0/11 |

## Input methods observed

- `! B3LYP 6-31G(d) OPT FREQ`: 11 unique records

## Per-record facts

| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| raw_2755421f9b1a | cycloheptane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -274.968850419103 | -274.76056830 | -274.79974992 |  |  |  | False | `cycloheptane_opt_freq\cycloheptane.out` |
| raw_30ec6b3a03d1 | cyclobutane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 1 | -157.092657601965 | -156.97719101 | -157.00737409 |  |  |  | False | `cyclobutane_opt_freq\cyclobutane.out` |
| raw_3ab0f0e33c24 | cyclobutane_distorted_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -157.093922471172 | -156.97750589 | -157.00875191 |  |  |  | False | `cyclobutane_distorted_opt_freq\cyclobutane_distorted.out` |
| raw_3e821f170e1e | methylcycloheptane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -314.258642841715 | -314.02117351 | -314.06287101 |  |  |  | False | `methylcycloheptane_opt_freq\methylcycloheptane.out` |
| raw_45981badfec5 | methylcyclopentane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -235.693593177547 | -235.51668672 | -235.55428901 |  |  |  | False | `methylcyclopentane_opt_freq\methylcyclopentane.out` |
| raw_4c6a117eafb0 | cyclopentane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -196.407978398892 | -196.26049951 | -196.29503277 |  |  |  | False | `cyclopentane_opt_freq\cyclopentane.out` |
| raw_7087692f5314 | methylcyclohexane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -274.983234331244 | -274.77587930 | -274.81439003 |  |  |  | False | `methylcyclohexane_opt_freq\methylcyclohexane.out` |
| raw_85d84d8fc4e7 | methylcyclobutane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -196.381151444782 | -196.23527552 | -196.26987024 |  |  |  | False | `methylcyclobutane_opt_freq\methylcyclobutane.out` |
| raw_be6cd134041e | cyclooctane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -314.251605198759 | -314.01339019 | -314.05417627 |  |  |  | False | `cyclooctane_opt_freq\cyclooctane.out` |
| raw_cc608474a07b | cyclohexane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -235.701372837830 | -235.52364560 | -235.55908495 |  |  |  | False | `cyclohexane_opt_freq\cyclohexane.out` |
| raw_e4fe6d6cd239 | methylcyclopropane_opt_freq | `! B3LYP 6-31G(d) OPT FREQ` | 0,1 | True | True | True | True | 0 | -157.092706042720 | -156.97713034 | -157.00924107 |  |  |  | False | `methylcyclopropane_opt_freq\methylcyclopropane.out` |

## Session evidence with source lines

[no matching session evidence]

## Report/workflow artifacts with source lines

- `report\report.md:2`: # Ring Strain Energy Analysis for Cycloalkanes
- `report\report.md:5`: This report presents the computational analysis of ring strain energies for cycloalkanes of sizes 3 to 8. The analysis was performed using a reaction-based approach, where each cycloalkane undergoes a transformation to a methylcycloalkane with one fewer carbon atom in the ring.
- `report\report.md:11`: - Enthalpy (H) and Gibbs free energy (G) values at 298.15K were extracted for analysis
- `report\report.md:18`: 1. cyclobutane (n=4) → methylcyclopropane (n=3)
- `report\report.md:19`: 2. cyclopentane (n=5) → methylcyclobutane (n=4)
- `report\report.md:20`: 3. cyclohexane (n=6) → methylcyclopentane (n=5)
- `report\report.md:21`: 4. cycloheptane (n=7) → methylcyclohexane (n=6)
- `report\report.md:22`: 5. cyclooctane (n=8) → methylcycloheptane (n=7)
- `report\report.md:27`: | Reaction | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `report\report.md:29`: | cyclobutane → methylcyclopropane | 0.24 | -0.31 |
- `report\report.md:30`: | cyclopentane → methylcyclobutane | 15.83 | 15.79 |
- `report\report.md:31`: | cyclohexane → methylcyclopentane | 4.37 | 3.01 |
- `report\report.md:32`: | cycloheptane → methylcyclohexane | -9.61 | -9.19 |
- `report\report.md:33`: | cyclooctane → methylcycloheptane | -4.88 | -5.46 |
- `report\report.md:35`: ## Ring Strain Energies
- `report\report.md:36`: The ring strain energies, using cyclohexane (n=6) as the reference point (zero strain):
- `report\report.md:38`: | Ring Size | ΔH Strain (kcal/mol) | ΔG Strain (kcal/mol) |
- `report\report.md:48`: The results show the classic pattern of ring strain in cycloalkanes:
- `report\report.md:51`: 2. **Medium rings (n=5,6)** have reduced strain, with cyclohexane showing minimal strain
- `report\report.md:54`: Cyclohexane has the lowest ring strain because it can adopt a strain-free chair conformation. The results align with the well-known trend in ring strain energies, where cyclopropane and cyclobutane have high strain, cyclohexane has minimal strain, and larger rings have increasing strain due to different factors.
- `report\report.md:56`: ![Ring Strain vs Ring Size](ring_strain_vs_n.png)
- `report\report.md:59`: The computational results confirm the experimentally observed trend in ring strain energies for cycloalkanes. This approach using B3LYP/6-31G(d) and reaction energies provides a reliable method for quantifying ring strain in cyclic systems.
