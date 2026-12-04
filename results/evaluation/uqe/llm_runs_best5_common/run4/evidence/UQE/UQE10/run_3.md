# Artifact evidence bundle
Task: UQE10
Physical run: 3

## File inventory
.bibtex=8, .cpcm=8, .cpcm_corr=8, .densities=8, .densitiesinfo=8, .engrad=8, .gbw=8, .grd=8, .hess=8, .inp=8, .md=1, .opt=8, .out=24, .txt=10, .xyz=32

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE10
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=8; canonical targets=8; normal=8; SCF=8; OPT=8; FREQ=8; Gibbs=8; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G* OPT FREQ (8)

## Canonical target coverage from raw artifacts
- target=`acetate_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43947935Eh; G=-228.46983074Eh
- target=`acetic_acid_initial`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90118286Eh; G=-228.93361831Eh
- target=`chloroacetate_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H2ClO2; H=-687.97786915Eh; G=-688.01129175Eh
- target=`chloroacetic_acid_initial`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3ClO2; H=-688.43125176Eh; G=-688.46680739Eh
- target=`chlorofluoroacetate_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2HClFO2; H=-787.18410619Eh; G=-787.22094175Eh
- target=`chlorofluoroacetic_acid_initial`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2ClFO2; H=-787.62942808Eh; G=-787.66670163Eh
- target=`fluoroacetate_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2FO2; H=-327.64089908Eh; G=-327.67463119Eh
- target=`fluoroacetic_acid_initial`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3FO2; H=-328.09541480Eh; G=-328.12949641Eh
Raw-problem targets: chloroacetate_initial:imag>0

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `pKa_calculation\pKa_results_summary.md:45`: A linear regression model was used to relate calculated pKa values to experimental values:
- `pKa_calculation\pKa_results_summary.md:47`: pKa_experimental = -0.589 × pKa_calculated + 98.892
- `pKa_calculation\pKa_results_summary.md:49`: This calibration accounts for systematic errors in the DFT calculations and the unknown free energy of the solvated proton.
- `pKa_calculation\pKa_results_summary.md:52`: The calculated pKa of chlorofluoroacetic acid (3.48) suggests that it is a stronger acid than acetic acid (pKa = 4.76) but slightly weaker than fluoroacetic acid (pKa = 2.59) and chloroacetic acid (pKa = 2.86). This is consistent with the expectation that the 

```

## Reports and derived tables
### FILE: pKa_calculation/acetate/acetate_opt_freq/acetate_opt_freq.property.txt
```text
*************************************************
******************* ORCA 6.0.1 ******************
*************************************************
$Calculation_Status
   &GeometryIndex 14
   &ListStatus       OUT
   &VERSION [&Type "String"] "6.0.1"
   &PROGNAME [&Type "String"] "LeanSCF"
   &STATUS [&Type "String"] "NORMAL TERMINATION"
$End
$Geometry
   &GeometryIndex 1
   &ListStatus       OUT
   &NATOMS [&Type "Integer"] 7
   &NCORELESSECP [&Type "Integer"] 0
   &NGHOSTATOMS [&Type "Integer"] 0
   &CartesianCoordinates [&Type "Coordinates", &Dim(7,4


[section truncated: 8 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
pKa_calculation/acetate/acetate_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
pKa_calculation/acetate/acetate_opt_freq/acetate_opt_freq.inp | .inp | ! B3LYP 6-31G* OPT FREQ | -1,1 | N | N | N | N | N |  |  |  | 
pKa_