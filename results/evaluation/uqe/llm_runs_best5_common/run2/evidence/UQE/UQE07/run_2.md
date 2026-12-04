# Artifact evidence bundle
Task: UQE07
Physical run: 2

## File inventory
.bibtex=11, .densities=11, .densitiesinfo=11, .engrad=11, .gbw=11, .hess=11, .inp=11, .md=2, .opt=11, .out=32, .txt=13, .xyz=44

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE07
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=11; canonical targets=11; normal=11; SCF=11; OPT=11; FREQ=11; Gibbs=11; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G(d) (11)

## Canonical target coverage from raw artifacts
- target=`cyclobutane_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750588Eh; G=-157.00875190Eh
- target=`cyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97719101Eh; G=-157.00671964Eh
- target=`cycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76056827Eh; G=-274.79974877Eh
- target=`cyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.52364561Eh; G=-235.55908496Eh
- target=`cyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01339019Eh; G=-314.05417626Eh
- target=`cyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26049950Eh; G=-196.29503294Eh
- target=`methylcyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23527570Eh; G=-196.26987035Eh
- target=`methylcycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.02117351Eh; G=-314.06287101Eh
- target=`methylcyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.77587934Eh; G=-274.81439009Eh
- target=`methylcyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51668671Eh; G=-235.55428898Eh
- target=`methylcyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97713034Eh; G=-157.00924107Eh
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
- `report\report.md:55`: The trend reflects the well-known ring strain patterns of cycloalkanes where:
- `report\report.md:60`: The calculated energies support cyclohexane's special stability with its strain-free chair conformation, as indicated by its minimum strain value in the cyclooctane-referenced results.
- `report\report.md:64`: The computed ring strain energies using DFT calculations (B3LYP/6-31G(d)) provide a good model for understanding the relative stability of cycloalkanes. The results demonstrate that cyclohexane has the lowest strain energy, confirming its special stability obs
- `report\report.md:68`: *Note: All calculations were performed using ORCA with the B3LYP/6-31G(d) level of theory. The enthalpy and Gibbs free energy values were obtained from frequency calculations at 298.15 K.*

```

## Reports and derived tables
### FILE: report/report.md
```text
# Ring Strain Energies of Cycloalkanes

## Introduction
This report presents the calculated ring strain energies for cycloalkanes from n=3 to n=8, based on the reaction energies for the conversion: cyclo(CnH2n) → cyclo(Cn-1H2n−3)-CH3. All calculations were performed at the B3LYP/6-31G(d) level of theory with full geometry optimization and frequency calculations.

## Computational Methods
- All structures were optimized using B3LYP/6-31G(d) with frequency calculations
- Ring strain energies were calculated using isodesmic reactions
- Two reference points were considered: cyclooctane (n=8) and cyclohexane (n=6

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
cyclobutane/cyclobutane_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane_distorted_optfreq_job/cyclobutane_distorted.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane_distorted_optfreq_job/c