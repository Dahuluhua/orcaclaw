# Artifact evidence bundle
Task: UQE09
Physical run: 7

## File inventory
.bibtex=2, .cpcm=2, .cpcm_corr=2, .densities=2, .densitiesinfo=2, .engrad=2, .gbw=2, .hess=2, .inp=2, .opt=2, .out=4, .txt=4, .xyz=7

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE09
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=2; canonical targets=2; normal=2; SCF=2; OPT=2; FREQ=2; Gibbs=2; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G* OPT FREQ CPCM(Water) (2)

## Canonical target coverage from raw artifacts
- target=`acetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.42944998Eh; G=-228.46232720Eh
- target=`acetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90160851Eh; G=-228.93401544Eh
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
acetate_ion_opt_freq/acetate_ion_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
acetate_ion_opt_freq/acetate_ion_opt_freq.inp | .inp | ! B3LYP 6-31G* OPT FREQ CPCM(Water) | -1,1 | N | N | N | N | N |  |  |  | 
acetate