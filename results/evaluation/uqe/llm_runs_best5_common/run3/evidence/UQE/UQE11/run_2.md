# Artifact evidence bundle
Task: UQE11
Physical run: 2

## File inventory
.bibtex=3, .cis=3, .densities=3, .densitiesinfo=3, .gbw=3, .inp=3, .md=1, .out=12, .txt=5, .xyz=6

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE11
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=0; FREQ=0; Gibbs=0; TDDFT=3; fosc(P2)=3.
Methods observed: ! SP RI-wB2PLYP def2-mSVP AutoAux (3)

## Canonical target coverage from raw artifacts
- target=`2`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C14H11N3; S1/T1/gap=2.134/1.786/0.34799999999999986eV; S1_fosc(P2)=0.000000000 state=4-1A rawline=16429
- target=`3`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C13H10N2; S1/T1/gap=1.698/1.442/0.256eV; S1_fosc(P2)=0.016122214 state=5-1A rawline=13300
- target=`5`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C18H13N5; S1/T1/gap=3.196/2.898/0.29800000000000004eV; S1_fosc(P2)=0.000000000 state=5-1A rawline=26798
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
- `tddft_results.md:13`: - Method: TDDFT single-point calculation
- `tddft_results.md:15`: - All molecules are neutral with singlet ground state
- `tddft_results.md:16`: - Both singlet and triplet excited states were calculated
- `tddft_results.md:17`: - The oscillator strength values correspond to fosc(P2) in the output

```

## Reports and derived tables
### FILE: 2_tddft/2_tddft.property.txt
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
              C     -7


[section truncated: 3 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
2/2.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 28/C14H11N3
2_tddft/2_tddft.inp | .inp | ! SP RI-wB2PLYP def2-mSVP AutoAux | 0,1 | N | N | N | N | N |  |  |  | 
2_tddft/2_tddft.out | .out |  |  | Y | Y | N | N | N | -702.0050355417