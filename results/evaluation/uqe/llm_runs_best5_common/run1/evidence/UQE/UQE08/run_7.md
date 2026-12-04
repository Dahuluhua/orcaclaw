# Artifact evidence bundle
Task: UQE08
Physical run: 7

## File inventory
.bibtex=12, .densities=12, .densitiesinfo=12, .engrad=12, .gbw=12, .hess=12, .inp=12, .md=1, .opt=12, .out=46, .png=1, .txt=14, .xyz=60

Images present: 1

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE08
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=12; canonical targets=12; normal=12; SCF=12; OPT=12; FREQ=12; Gibbs=12; TDDFT=0; fosc(P2)=0.
Methods observed: !OPT FREQ (12)

## Canonical target coverage from raw artifacts
- target=`cyclobutane_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750620Eh; G=-157.00875126Eh
- target=`cyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97718898Eh; G=-157.00737197Eh
- target=`cycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76661836Eh; G=-274.80524593Eh
- target=`cyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51319492Eh; G=-235.54940022Eh
- target=`cyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01064703Eh; G=-314.05190433Eh
- target=`cyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26052391Eh; G=-196.29560537Eh
- target=`cyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; H=-117.71976040Eh; G=-117.74770206Eh
- target=`methylcyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23529018Eh; G=-196.26988368Eh
- target=`methylcycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01498741Eh; G=-314.05692134Eh
- target=`methylcyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.77956824Eh; G=-274.81821703Eh
- target=`methylcyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51670625Eh; G=-235.55442030Eh
- target=`methylcyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97713515Eh; G=-157.00924504Eh
Raw-problem targets: cyclobutane_xtb:imag>0

## Delivery/report coverage
Image artifacts=1; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: ring_strain_plot

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `report.md:13`: ## 2. Relative Ring Strain Energies (Cyclohexane as Reference)
- `report.md:16`: | Ring Size (n) | Ring Strain ΔH (kcal/mol) | Ring Strain ΔG (kcal/mol) |
- `report.md:24`: ## 3. Ring Strain Energies vs. Ring Size
- `report.md:26`: ![Relative Ring Strain Energies](ring_strain_plot.png)

```

## Reports and derived tables
### FILE: report.md
```text
# Reaction Energies and Ring Strain Energies

## 1. Reaction Energies (ΔH and ΔG)

| Reaction | ΔH (kcal/mol) | ΔG (kcal/mol) |
|----------|---------------|---------------|
| Cyclobutane → Methylcyclopropane | 0.23 | -0.31 |
| Cyclopentane → Methylcyclobutane | 15.83 | 16.14 |
| Cyclohexane → Methylcyclopentane | -2.20 | -3.15 |
| Cycloheptane → Methylcyclohexane | -8.13 | -8.14 |
| Cyclooctane → Methylcycloheptane | -2.72 | -3.15 |

## 2. Relative Ring Strain Energies (Cyclohexane as Reference) 
(Reference Δ = 0)

| Ring Size (n) | Ring Strain ΔH (kcal/mol) | Ring Strain ΔG (kcal/mol) |
|--------------|-----------

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
cyclobutane/cyclobutane_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane/cyclobutane_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane_distorted_optfreq/cyclobutane_distorted.xyz | .xyz 