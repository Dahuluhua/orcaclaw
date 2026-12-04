# Artifact evidence bundle
Task: UQE07
Physical run: 7

## File inventory
.bibtex=12, .densities=12, .densitiesinfo=12, .engrad=12, .gbw=12, .hess=12, .inp=24, .md=1, .opt=12, .out=24, .txt=14, .xyz=60

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE07
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=12; canonical targets=12; normal=12; SCF=12; OPT=12; FREQ=12; Gibbs=12; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ (12)

## Canonical target coverage from raw artifacts
- target=`cyclobutane_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750623Eh; G=-157.00875132Eh
- target=`cyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97718898Eh; G=-157.00737197Eh
- target=`cycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76661838Eh; G=-274.80524600Eh
- target=`cyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51319491Eh; G=-235.54940023Eh
- target=`cyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01064699Eh; G=-314.05190427Eh
- target=`cyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26052391Eh; G=-196.29560537Eh
- target=`cyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; H=-117.71976040Eh; G=-117.74770206Eh
- target=`methylcyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23529018Eh; G=-196.26988368Eh
- target=`methylcycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01498741Eh; G=-314.05692134Eh
- target=`methylcyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.77956822Eh; G=-274.81821701Eh
- target=`methylcyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51670624Eh; G=-235.55442008Eh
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
- `report\report.md:70`: 2. Cyclobutane (C₄H₈) also exhibits significant strain (~13.6 kcal/mol) due to bond angle distortion.
- `report\report.md:71`: 3. Cyclopentane (C₅H₁₀) shows minimal negative strain (-2.2 kcal/mol), indicating slightly more stability than cyclohexane.
- `report\report.md:72`: 4. Cyclohexane (C₆H₁₂) is set as the reference with zero strain, as it can adopt a strain-free chair conformation.
- `report\report.md:75`: These computational results align with the established understanding that cyclohexane represents the most strain-free cycloalkane due to its ability to adopt the chair conformation that minimizes both angle strain and torsional strain.

```

## Reports and derived tables
### FILE: report/report.md
```text
# Ring Strain Energy Analysis Report

## Overview
This report presents the calculated ring strain energies of cycloalkanes (C₃H₆ to C₈H₁₆) using computational chemistry methods. The analysis is based on the reactions:

cyclo(CₙH₂ₙ) → cyclo(Cₙ₋₁H₂ₙ₋₃)-CH₃

for values of n from 4 to 8.

## Computational Method
- All calculations were performed at the B3LYP/6-31G(d) level of theory
- Geometry optimizations and frequency calculations were performed for all structures
- Enthalpies (H) and Gibbs free energies (G) were obtained from these calculations

## Molecular Energies

| Molecule | Enthalpy (Hartree) | Gibbs 

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
cyclobutane/cyclobutane_distorted_opt_freq_job/cyclobutane_distorted.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane/cyclobutane_distorted_opt_freq_job/cyclobutane_distorted_opt_freq.inp | .inp | ! OPT FREQ | 0,1 | 