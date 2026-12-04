# Artifact evidence bundle
Task: UQE08
Physical run: 2

## File inventory
.bibtex=12, .densities=12, .densitiesinfo=12, .engrad=12, .gbw=12, .hess=12, .inp=12, .md=1, .opt=12, .out=24, .txt=14, .xyz=47

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE08
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=12; canonical targets=12; normal=12; SCF=12; OPT=12; FREQ=12; Gibbs=12; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G(d) (12)

## Canonical target coverage from raw artifacts
- target=`c3h5_ch3_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97713515Eh; G=-157.00924504Eh
- target=`c3h6_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; H=-117.71976041Eh; G=-117.74770206Eh
- target=`c4h7_ch3_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23529018Eh; G=-196.26988368Eh
- target=`c4h8_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750623Eh; G=-157.00875133Eh
- target=`c4h8_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97718898Eh; G=-157.00737197Eh
- target=`c5h10_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26052391Eh; G=-196.29560537Eh
- target=`c5h9_ch3_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51670625Eh; G=-235.55442040Eh
- target=`c6h11_ch3_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.77956824Eh; G=-274.81821702Eh
- target=`c6h12_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51319490Eh; G=-235.54940021Eh
- target=`c7h13_ch3_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01498741Eh; G=-314.05692134Eh
- target=`c7h14_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76661839Eh; G=-274.80524601Eh
- target=`c8h16_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01064701Eh; G=-314.05190428Eh
Raw-problem targets: c4h8_xtb:imag>0

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `report.md:30`: | 7 | Cycloheptane   |                          –0.77  |                              1.50  |
- `report.md:31`: | 8 | Cyclooctane    |                           4.36  |                              8.76  |
- `report.md:35`: The ring strain energies follow the expected trend, with the smallest rings (cyclopropane and cyclobutane) showing the highest strain energies due to bond angle distortion. Cyclohexane is used as the reference point (zero strain) due to its chair conformation 
- `report.md:37`: The reaction energies provide insight into the relative stability of different ring sizes. The highly positive reaction energy for cyclopentane → cyclobutylmethane indicates the energetic preference for the 5-membered ring over the strained 4-membered ring plu

```

## Reports and derived tables
### FILE: report.md
```text
# Ring Strain Energies in Cycloalkanes

## Overview
This report presents the thermodynamic analysis of cycloalkane ring strain energies. The calculations were performed at the B3LYP/6-31G(d) level of theory for cycloalkanes ranging from 3 to 8 carbon atoms (cyclopropane to cyclooctane).

## Methodology
1. Optimized geometries of cycloalkanes (C₃H₆ to C₈H₁₆) and corresponding cycloalkylmethanes (C₃H₅CH₃ to C₇H₁₃CH₃) at B3LYP/6-31G(d) level
2. Calculated reaction energies for: cyclo(CₙH₂ₙ) → cyclo(Cₙ₋₁H₂ₙ₋₃)–CH₃ (n = 4–8)
3. Determined ring strain energies using cyclohexane as the reference (zero strain) point

## Re

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
C3H5_CH3/C3H5_CH3.inp | .inp | ! OPT FREQ B3LYP 6-31G(d) | 0,1 | N | N | N | N | N |  |  |  | 
C3H5_CH3/C3H5_CH3.out | .out |  |  | Y | Y | Y | Y | N | -157.092712488969 | -156.97713515 | -157.00924504 | 
C3H5_CH3/C3H5_CH3.xyz | .xyz |