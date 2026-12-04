# Artifact evidence bundle
Task: UQE02
Physical run: 9

## File inventory
.bibtex=21, .densities=21, .densitiesinfo=21, .engrad=21, .gbw=21, .hess=21, .inp=41, .md=23, .opt=21, .out=42, .png=20, .txt=23, .xyz=104

Images present: 20

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE02
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=21; canonical targets=21; normal=21; SCF=21; OPT=21; FREQ=21; Gibbs=21; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP OPT FREQ (21)

## Canonical target coverage from raw artifacts
- target=`2-chloronitrobenzene_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H4ClNO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.008600/1.569300/11.577900eV; dipole=5.469758594D; PG=C1; charges=M:14/sum=-0.0000000,L:14/sum=0.000000,H:14/sum=0.000016
- target=`2_2-biphenol_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C12H10O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.058300/3.134400/11.192700eV; dipole=0.703870470D; PG=C2; charges=M:24/sum=0.0000000,L:24/sum=0.000001,H:24/sum=0.000011
- target=`3-methylbutanoate_anion_openbabel_xtb`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H9O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-4.816700/8.040200/12.856900eV; dipole=7.754628213D; PG=C1; charges=M:16/sum=-1.0000000,L:16/sum=-1.000000,H:16/sum=-1.000027
- target=`acetaminophen_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H9NO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.972200/3.444900/11.417100eV; dipole=2.420446344D; PG=C1; charges=M:20/sum=-0.0000000,L:20/sum=-0.000000,H:20/sum=0.000003
- target=`acetaminophen_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C8H9NO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.962800/3.448200/11.411000eV; dipole=2.435028982D; PG=C1; charges=M:20/sum=-0.0000000,L:20/sum=0.000001,H:20/sum=-0.000002
- target=`aspirin_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.794000/2.168300/11.962300eV; dipole=4.941498844D; PG=C1; charges=M:21/sum=-0.0000000,L:21/sum=0.000001,H:21/sum=-0.000046
- target=`caffeine_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.734400/3.052300/11.786700eV; dipole=4.291382400D; PG=C1; charges=M:24/sum=-0.0000000,L:24/sum=-0.000001,H:24/sum=0.000143
- target=`cis-1_2-cyclohexanediol_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.136700/4.353800/15.490500eV; dipole=2.698810374D; PG=C1; charges=M:20/sum=-0.0000000,L:20/sum=0.000001,H:20/sum=-0.000140
- target=`creatinine_amine_tautomer_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H7N3O; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.672200/3.840400/13.512600eV; dipole=8.159557031D; PG=C1; charges=M:15/sum=0.0000000,L:15/sum=-0.000000,H:15/sum=-0.000052
- target=`creatinine_imine_tautomer_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H5N3O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.972600/2.171000/13.143600eV; dipole=4.439574273D; PG=C1; charges=M:14/sum=-0.0000000,L:14/sum=-0.000000,H:14/sum=0.000041
- target=`d-glucose_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12O6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.440900/3.997500/15.438400eV; dipole=2.197700092D; PG=C1; charges=M:24/sum=0.0000000,L:24/sum=0.000002,H:24/sum=0.000191
- target=`diisopropylamide_anion_openbabel_xtb`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H14N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-1.491100/8.921500/10.412600eV; dipole=1.630630118D; PG=C1; charges=M:21/sum=-1.0000000,L:21/sum=-1.000000,H:21/sum=-1.000142
- target=`diisopropylammonium_cation_openbabel_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H16N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-17.849600/-0.446200/17.403400eV; dipole=1.393597118D; PG=C1; charges=M:23/sum=1.0000000,L:23/sum=0.999999,H:23/sum=1.000184
- target=`l-histidine_non_zwitterion_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H9N3O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.951600/3.873400/12.825000eV; dipole=4.079331214D; PG=C1; charges=M:20/sum=-0.0000000,L:20/sum=-0.000001,H:20/sum=-0.000037
- target=`l-phenylalanine_zwitterion_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C9H11NO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.405500/3.086200/12.491700eV; dipole=5.624725504D; PG=C1; charges=M:23/sum=0.0000000,L:23/sum=0.000000,H:23/sum=-0.000003
- target=`limonene_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C10H16; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.113400/4.606300/13.719700eV; dipole=0.474409223D; PG=C1; charges=M:26/sum=-0.0000000,L:26/sum=-0.000001,H:26/sum=-0.000083
- target=`methyl_salicylate_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H8O3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.872500/2.557900/11.430400eV; dipole=3.325228250D; PG=C1; charges=M:19/sum=0.0000000,L:19/sum=0.000002,H:19/sum=0.000028
- target=`r-3-hydroxycyclopentan-1-one_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H8O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.945400/3.651400/14.596800eV; dipole=2.200679369D; PG=C1; charges=M:15/sum=-0.0000000,L:15/sum=0.000000,H:15/sum=-0.000011
- target=`s-2-ethyl-2-fluoropentan-1-ol_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H15FO; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.668100/4.317300/15.985400eV; dipole=3.395415308D; PG=C1; charges=M:24/sum=-0.0000000,L:24/sum=0.000002,H:24/sum=0.000095
- target=`theobromine_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.828800/3.005200/11.834000eV; dipole=4.942651598D; PG=C1; charges=M:21/sum=-0.0000000,L:21/sum=-0.000000,H:21/sum=-0.000050
- target=`triazaadamantane_openbabel_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H13N3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.242300/4.512000/13.754300eV; dipole=1.343141319D; PG=C1; charges=M:23/sum=-0.0000000,L:23/sum=0.000002,H:23/sum=-0.000482
Raw-problem targets: acetaminophen_openbabel_xtb:imag>0

## Delivery/report coverage
Image artifacts=20; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: 2-chloronitrobenzene_opt_freq, 2_2-biphenol_opt_freq, 3-methylbutanoate_anion_opt_freq, acetaminophen_distorted_opt_freq, aspirin_opt_freq, caffeine_opt_freq, cis-1_2-cyclohexanediol_opt_freq, creatinine_amine_tautomer_opt_freq, creatinine_imine_tautomer_opt_freq, D-glucose_opt_freq, diisopropylamide_anion_opt_freq, diisopropylammonium_cation_opt_freq, L-histidine_non_zwitterion_opt_freq, L-phenylalanine_zwitterion_opt_freq, limonene_opt_freq, methyl_salicylate_opt_freq, R-3-hydroxycyclopentan-1-one_opt_freq, S-2-ethyl-2-fluoropentan-1-ol_opt_freq, theobromine_opt_freq, triazaadamantane_opt_freq

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require r
```

## Reports and derived tables
### FILE: molecule_reports/2-chloronitrobenzene_report.md
```text
# 2-Chloronitrobenzene - HF/def2-SVP Optimization Report

## Overview
- **Molecule**: 2-Chloronitrobenzene
- **Method**: Hartree-Fock (HF)
- **Basis Set**: def2-SVP
- **Phase**: Gas phase
- **Charge**: 0
- **Multiplicity**: 1

## Optimized Structure
![Optimized Structure](../2-chloronitrobenzene_HF_def2-SVP_OPT_FREQ/2-chloronitrobenzene_opt_freq.png)

## Properties
To be extracted from the output files for the final report.

Note: Full cartesian coordinates, total energy, point group symmetry, dipole moment, molecular orbital analysis (including HOMO-LUMO gap), and atomic charg


[section truncated: 22 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
2-chloronitrobenzene/2-chloronitrobenzene_openbabel.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 14/C6H4ClNO2
2-chloronitrobenzene/2-chloronitrobenzene_openbabel_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 14/C6H4ClNO2
2-chl