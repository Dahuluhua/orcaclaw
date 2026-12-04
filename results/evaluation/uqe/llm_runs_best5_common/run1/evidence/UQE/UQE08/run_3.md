# Artifact evidence bundle
Task: UQE08
Physical run: 3

## File inventory
.bibtex=13, .densities=13, .densitiesinfo=13, .engrad=13, .gbw=13, .hess=13, .inp=13, .md=1, .opt=13, .out=26, .txt=15, .xyz=63

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE08
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=13; canonical targets=13; normal=13; SCF=13; OPT=13; FREQ=13; Gibbs=13; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G(d) (13)

## Canonical target coverage from raw artifacts
- target=`cyclobutane_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750620Eh; G=-157.00875126Eh
- target=`cyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97718898Eh; G=-157.00737196Eh
- target=`cycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76661838Eh; G=-274.80524599Eh
- target=`cyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51319492Eh; G=-235.54940025Eh
- target=`cyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01064700Eh; G=-314.05190426Eh
- target=`cyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26052391Eh; G=-196.29560537Eh
- target=`cyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; H=-117.71976041Eh; G=-117.74770206Eh
- target=`methylcyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23529260Eh; G=-196.26989270Eh
- target=`methylcycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.02115681Eh; G=-314.06284948Eh
- target=`methylcyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76906039Eh; G=-274.80836012Eh
- target=`methylcyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C9H18; H=-353.26531930Eh; G=-353.30943151Eh
- target=`methylcyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51668408Eh; G=-235.55421954Eh
- target=`methylcyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97713515Eh; G=-157.00924504Eh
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
- `report.md:43`: ### Relative Ring Strain Energies
- `report.md:44`: Setting cyclohexane (n=6) as the zero strain reference:
- `report.md:56`: The results show that cyclopropane and cyclobutane have the highest ring strain energies, consistent with their small ring sizes and high bond angle distortions. Cyclopentane appears to be slightly more stable than cyclohexane in this model, while cycloheptane
- `report.md:58`: The pattern of ring strain energies follows a non-monotonic trend:

```

## Reports and derived tables
### FILE: report.md
```text
# Ring Strain Energies of Cycloalkanes

## Introduction
This report presents the calculation of ring strain energies for cycloalkanes of sizes 3-8 using density functional theory. The calculations were performed at the B3LYP/6-31G(d) level of theory with frequency calculations to obtain accurate thermochemical data.

## Methodology
The ring strain energies were calculated based on the isodesmic reaction:
cyclo(CnH2n) → cyclo(Cn-1H2n−3)-CH3

The enthalpy (ΔH) and Gibbs free energy (ΔG) changes for these reactions were calculated for n=4 to 8. Cyclohexane was chosen as the reference point for zero strain energy, and 

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
cyclobutane/cyclobutane_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane/cyclobutane_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane_OPT_FREQ/cyclobutane.inp | .inp | ! OPT FREQ B3LYP 