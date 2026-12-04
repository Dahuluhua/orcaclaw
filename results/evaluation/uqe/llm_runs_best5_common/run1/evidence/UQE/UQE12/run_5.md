# Artifact evidence bundle
Task: UQE12
Physical run: 5

## File inventory
.bibtex=6, .cis=6, .densities=6, .densitiesinfo=6, .gbw=6, .ges=6, .inp=6, .md=1, .out=34, .txt=10, .xyz=6

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE12
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=6; canonical targets=3; normal=6; SCF=6; OPT=0; FREQ=0; Gibbs=0; TDDFT=6; fosc(P2)=6.
Methods observed: ! SP RI-wB2PLYP def2-mSVP AutoAux (6)

## Canonical target coverage from raw artifacts
- target=`2`; records=2; q/m=0/1; normal=2; OPT=0; FREQ=0; imag=NA; formula=C14H11N3; S1/T1/gap=2.135//eV; S1_fosc(P2)=0.081770927 state=1-1A rawline=16251
- target=`3`; records=2; q/m=0/1; normal=2; OPT=0; FREQ=0; imag=NA; formula=C13H10N2; S1/T1/gap=1.698/1.442/0.256eV; S1_fosc(P2)=0.130413227 state=1-1A rawline=13380
- target=`5`; records=2; q/m=0/1; normal=2; OPT=0; FREQ=0; imag=NA; formula=C18H13N5; S1/T1/gap=3.196//eV; S1_fosc(P2)=0.014658010 state=1-1A rawline=26588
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
- `tddft_results_summary.md:1`: # TDDFT Calculation Results
- `tddft_results_summary.md:5`: - **Calculation Type**: Single-point TDDFT
- `tddft_results_summary.md:10`: | Structure | S1 Energy (eV) | T1 Energy (eV) | S1-T1 Gap (eV) | Oscillator Strength to S1 |

```

## Reports and derived tables
### FILE: 2_TDDFT/2_TDDFT.property.txt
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


[section truncated: 7 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
2/2.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 28/C14H11N3
2_TDDFT/2_TDDFT.inp | .inp | ! SP RI-wB2PLYP def2-mSVP AutoAux | 0,1 | N | N | N | N | N |  |  |  | 
2_TDDFT/2_TDDFT.out | .out |  |  | Y | Y | N | N | N | -702.0050062642