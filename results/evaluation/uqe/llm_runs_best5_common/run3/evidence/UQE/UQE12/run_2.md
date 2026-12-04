# Artifact evidence bundle
Task: UQE12
Physical run: 2

## File inventory
.bas0=3, .bas1=3, .bas2=3, .bas3=3, .bas4=3, .bas5=3, .bibtex=3, .cis=3, .densities=3, .densitiesinfo=3, .gbw=3, .inp=3, .md=1, .out=27, .tmp=3, .txt=5, .xyz=6

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE12
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=0; FREQ=0; Gibbs=0; TDDFT=3; fosc(P2)=3.
Methods observed: ! SP B3LYP def2-mSVP (3)

## Canonical target coverage from raw artifacts
- target=`2`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C14H11N3; S1/T1/gap=1.795/1.428/0.367eV; S1_fosc(P2)=0.068692668 state=1-1A rawline=15240
- target=`3`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C13H10N2; S1/T1/gap=1.466/1.117/0.349eV; S1_fosc(P2)=0.092578953 state=1-1A rawline=12179
- target=`5`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C18H13N5; S1/T1/gap=2.741/2.404/0.3370000000000002eV; S1_fosc(P2)=0.016901596 state=1-1A rawline=25564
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
- `tddft_results_report.md:10`: | Molecule | S1 Energy (eV) | T1 Energy (eV) | S1-T1 Energy Gap (eV) | Oscillator Strength to S1 |
- `tddft_results_report.md:20`: 1. Molecule 3 has the lowest S1 excitation energy (1.466 eV), followed by Molecule 2 (1.795 eV) and Molecule 5 (2.741 eV).
- `tddft_results_report.md:21`: 2. All three molecules show similar S1-T1 energy gaps in the range of 0.337-0.367 eV.
- `tddft_results_report.md:22`: 3. Molecule 2 has the highest oscillator strength (0.02236), indicating it would have the strongest absorption among the three.

```

## Reports and derived tables
### FILE: 2_TDDFT/2_tddft.property.txt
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
2_TDDFT/2_tddft.inp | .inp | ! SP B3LYP def2-mSVP | 0,1 | N | N | N | N | N |  |  |  | 
2_TDDFT/2_tddft.out | .out |  |  | Y | Y | N | N | N | -703.809150582454 |  |  | 
2