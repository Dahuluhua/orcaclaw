# Artifact evidence bundle
Task: UQE08
Physical run: 4

## File inventory
.bibtex=12, .densities=12, .densitiesinfo=12, .engrad=12, .gbw=12, .hess=12, .inp=12, .md=1, .opt=12, .out=46, .png=7, .txt=14, .xyz=60

Images present: 7

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE08
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=12; canonical targets=12; normal=12; SCF=12; OPT=12; FREQ=12; Gibbs=12; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G(d) (12)

## Canonical target coverage from raw artifacts
- target=`cyclobutane_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750623Eh; G=-157.00875133Eh
- target=`cyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97718898Eh; G=-157.00737197Eh
- target=`cycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76661840Eh; G=-274.80524601Eh
- target=`cyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51319492Eh; G=-235.54940024Eh
- target=`cyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01064700Eh; G=-314.05190429Eh
- target=`cyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26052391Eh; G=-196.29560537Eh
- target=`cyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; H=-117.71976040Eh; G=-117.74770206Eh
- target=`methylcyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23529021Eh; G=-196.26988373Eh
- target=`methylcycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01498741Eh; G=-314.05692134Eh
- target=`methylcyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.77956823Eh; G=-274.81821701Eh
- target=`methylcyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51670624Eh; G=-235.55442023Eh
- target=`methylcyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97713515Eh; G=-157.00924504Eh
Raw-problem targets: cyclobutane_xtb:imag>0

## Delivery/report coverage
Image artifacts=7; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: cyclobutane_ball_stick, cycloheptane_ball_stick, cyclohexane_ball_stick, cyclooctane_ball_stick, cyclopentane_ball_stick, cyclopropane_ball_stick, ring_strain_vs_size

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `results\report.md:56`: - Cyclopentane appears slightly "under‐strained" relative to cyclohexane in this scheme (negative Δ), an artifact of the methyl‐substitution model.
- `results\report.md:57`: - Cycloheptane and cyclooctane regain moderate strain.
- `results\report.md:58`: - The plot confirms a minimum at n=6, validating cyclohexane as a near strain‐free reference.
- `results\report.md:63`: Using DFT reaction energies for successive cycloalkane → methylcycloalkane transformations, we have mapped relative ring strain across ring sizes 3–8. Cyclohexane serves as a convenient zero‐point; cyclopropane and cyclobutane are most strained, with strain de

```

## Reports and derived tables
### FILE: results/report.md
```text
# Ring Strain Analysis of Cycloalkanes via Reaction Energies

## Introduction  
Ring strain is a major factor governing the stability and reactivity of cycloalkanes. In this study, we estimate relative ring strain energies of cyclopropane through cyclooctane by computing reaction enthalpies (ΔH) and free energies (ΔG) for the formal transformation  
```
cyclo‑(CₙH₂ₙ) → methylcyclo‑(Cₙ₋₁H₂ₙ₋₃)
```  
using B3LYP/6‑31G(d) enthalpies and free energies. Cyclohexane is taken as a zero‐strain reference.

---

## Methodology  
•  Energies (enthalpy H and Gibbs free energy G) in hartree were obtained from DFT freque

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
cyclobutane/cyclobutane_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane/cyclobutane_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane_B3LYP_OPT_FREQ/cyclobutane_distorted.xyz | .xyz |  