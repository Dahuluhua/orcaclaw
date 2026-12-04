# Artifact evidence bundle
Task: UQE07
Physical run: 3

## File inventory
.bibtex=12, .densities=12, .densitiesinfo=12, .engrad=12, .gbw=12, .hess=12, .inp=12, .md=1, .opt=12, .out=46, .txt=14, .xyz=58

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE07
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=12; canonical targets=12; normal=12; SCF=12; OPT=12; FREQ=12; Gibbs=12; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G(d) (12)

## Canonical target coverage from raw artifacts
- target=`cyclobutane_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750623Eh; G=-157.00875132Eh
- target=`cyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97718898Eh; G=-157.00737196Eh
- target=`cycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76055946Eh; G=-274.80020548Eh
- target=`cyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.52366912Eh; G=-235.55911456Eh
- target=`cyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01067256Eh; G=-314.05195112Eh
- target=`cyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26050185Eh; G=-196.29521088Eh
- target=`cyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; H=-117.71976041Eh; G=-117.74770207Eh
- target=`methylcyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23528544Eh; G=-196.26987447Eh
- target=`methylcycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01502249Eh; G=-314.05718157Eh
- target=`methylcyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76904417Eh; G=-274.80834737Eh
- target=`methylcyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51669895Eh; G=-235.55424833Eh
- target=`methylcyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97713798Eh; G=-157.00925058Eh
Raw-problem targets: cyclobutane_xtb:imag>0

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `report\report.md:56`: - Cyclohexane has zero strain (by definition)
- `report\report.md:58`: - Cyclopropane and cyclobutane have the highest strain (~20 kcal/mol)
- `report\report.md:59`: - Cyclopentane has moderate strain (~3-4 kcal/mol)
- `report\report.md:60`: - Cycloheptane and cyclooctane show increasing strain as ring size increases beyond cyclohexane

```

## Reports and derived tables
### FILE: report/report.md
```text
# Ring Strain Energies in Cycloalkanes

## Objective
This report presents the results of a computational study on the ring strain energies of cycloalkanes with ring sizes from 3 to 8. The calculations are based on the reaction: cyclo(CnH2n) → cyclo(Cn-1H2n−3)-CH3 for n = 4 to 8.

## Computational Methodology
All molecular geometries were optimized at the B3LYP/6-31G(d) level of theory with frequency calculations to confirm the structures as true energy minima and to obtain thermodynamic properties. 

## Reaction Energies

The table below shows the calculated reaction energies (ΔH and ΔG) for each ring contra

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
cyclobutane/cyclobutane_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane/cyclobutane_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane_OPT_FREQ/cyclobutane.inp | .inp | ! OPT FREQ B3LYP 