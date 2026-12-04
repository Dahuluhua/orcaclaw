# Artifact evidence bundle
Task: UQE10
Physical run: 6

## File inventory
.0=11, .bas0=1, .bas1=1, .bas2=1, .bas3=1, .bas4=1, .bas5=1, .bibtex=9, .carthess=1, .cpcm=9, .cpcm_corr=9, .densities=9, .densitiesinfo=9, .engrad=9, .gbw=9, .hess=8, .hostnames=1, .inp=9, .opt=9, .out=21, .tmp=91, .txt=11, .xyz=41

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE10
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=9; canonical targets=9; normal=9; SCF=9; OPT=9; FREQ=8; Gibbs=8; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G* CPCM(Water) (8); ! OPT B3LYP 6-31G* CPCM(Water) (1)

## Canonical target coverage from raw artifacts
- target=`acetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.42944998Eh; G=-228.46232720Eh
- target=`acetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90160851Eh; G=-228.93401544Eh
- target=`chloroacetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2ClO2; H=-687.97520581Eh; G=-688.01028899Eh
- target=`chloroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3ClO2; H=-688.43171699Eh; G=-688.46763055Eh
- target=`chlorofluoroacetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2HClFO2; H=-787.18002242Eh; G=-787.21699482Eh
- target=`chlorofluoroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2ClFO2; H=-787.63075005Eh; G=-787.66794756Eh
- target=`fluoroacetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2FO2; H=-327.63409847Eh; G=-327.66787851Eh
- target=`fluoroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3FO2; H=-328.09543279Eh; G=-328.12958016Eh
- target=`h2plus`; records=1; q/m=1/2; normal=1; OPT=1; FREQ=0; imag=NA; formula=H2
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

```

## Reports and derived tables
[no matching evidence files]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
acetate_ion/acetate_ion_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
acetate_ion_optfreq/acetate_ion_optfreq.inp | .inp | ! OPT FREQ B3LYP 6-31G* CPCM(Water) | -1,1 | N | N | N | N | N |  |  |  | 
acetate_ion_optfre