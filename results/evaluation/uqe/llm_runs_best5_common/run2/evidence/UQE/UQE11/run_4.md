# Artifact evidence bundle
Task: UQE11
Physical run: 4

## File inventory
.bibtex=3, .cis=3, .densities=3, .densitiesinfo=3, .gbw=3, .inp=6, .md=2, .nto=60, .out=9, .txt=5, .xyz=6

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE11
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=0; FREQ=0; Gibbs=0; TDDFT=3; fosc(P2)=3.
Methods observed: ! SP RI-wB2PLYP def2-mSVP AutoAux (3)

## Canonical target coverage from raw artifacts
- target=`2`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C14H11N3; S1/T1/gap=2.134/1.786/0.34799999999999986eV; S1_fosc(P2)=0.081889739 state=1-1A rawline=17481
- target=`3`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C13H10N2; S1/T1/gap=1.698/1.442/0.256eV; S1_fosc(P2)=0.130418947 state=1-1A rawline=14361
- target=`5`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C18H13N5; S1/T1/gap=3.196/2.898/0.29800000000000004eV; S1_fosc(P2)=0.014643531 state=1-1A rawline=28004
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `results\final_excited_state_report.md:3`: ## Summary of TDDFT Calculations (RI-wB2PLYP/def2-mSVP)
- `results\final_excited_state_report.md:5`: | Molecule | S1 Energy (eV) | T1 Energy (eV) | S1-T1 Energy Gap (eV) | Oscillator Strength (S1) |
- `results\final_excited_state_report.md:15`: - Both singlet and triplet excited states were calculated
- `results\final_excited_state_report.md:16`: - Oscillator strength values correspond to fosc(P2) in the output

```

## Reports and derived tables
### FILE: mol2_tddft_job/mol2_tddft.property.txt
```text
*************************************************
******************* ORCA 6.0.1 ******************
*************************************************
$Calculation_Status
   &GeometryIndex 1
   &ListStatus       OUT
   &VERSION [&Type "String"] "6.0.1"
   &PROGNAME [&Type "String"] "ProgCIS"
   &STATUS [&Type "String"] "NORMAL TERMINATION"
$End
$Geometry
   &GeometryIndex 1
   &ListStatus       OUT
   &NATOMS [&Type "Integer"] 28
   &NCORELESSECP [&Type "Integer"] 0
   &NGHOSTATOMS [&Type "Integer"] 0
   &CartesianCoordinates [&Type "Coordinates", &Dim(28,4), &Units "Bohr"] 
            


[section truncated: 3 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
mol2_tddft_job/2.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 28/C14H11N3
mol2_tddft_job/mol2_tddft.inp | .inp | ! SP RI-wB2PLYP def2-mSVP AutoAux | 0,1 | N | N | N | N | N |  |  |  | 
mol2_tddft_job/mol2_tddft.out | .out |  |  | Y 