# Artifact evidence bundle
Task: UQE10
Physical run: 5

## File inventory
.bibtex=10, .cpcm=10, .cpcm_corr=10, .densities=10, .densitiesinfo=10, .engrad=10, .gbw=10, .grd=10, .hess=10, .inp=10, .md=1, .opt=10, .out=30, .txt=12, .xyz=44

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE10
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=10; canonical targets=10; normal=10; SCF=10; OPT=10; FREQ=10; Gibbs=10; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G* TightSCF (10)

## Canonical target coverage from raw artifacts
- target=`acetate_ion_distorted`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43852461Eh; G=-228.47065691Eh
- target=`acetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43947940Eh; G=-228.46983079Eh
- target=`acetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90116281Eh; G=-228.93357969Eh
- target=`chloroacetate_ion_distorted`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2ClO2; H=-687.98037731Eh; G=-688.01551707Eh
- target=`chloroacetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H2ClO2; H=-687.97786490Eh; G=-688.01128526Eh
- target=`chloroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3ClO2; H=-688.43125949Eh; G=-688.46673515Eh
- target=`chlorofluoroacetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2HClFO2; H=-787.18410618Eh; G=-787.22094173Eh
- target=`chlorofluoroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2ClFO2; H=-787.62943092Eh; G=-787.66671423Eh
- target=`fluoroacetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2FO2; H=-327.64089894Eh; G=-327.67463146Eh
- target=`fluoroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3FO2; H=-328.09453442Eh; G=-328.12863423Eh
Raw-problem targets: chloroacetate_ion_initial:imag>0

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `pka_calculation_report.md:40`: - Effect of adding Cl: Δ(pKa) = -1.90
- `pka_calculation_report.md:41`: - Predicted effect of adding both F and Cl: Δ(pKa) = -6.08
- `pka_calculation_report.md:44`: Based on our B3LYP/6-31G* calculations with PCM water solvation and calibration using known carboxylic acids, the predicted pKa of chlorofluoroacetic acid is **-1.32**.
- `pka_calculation_report.md:46`: The halogen substituents significantly increase the acidity of the carboxylic acid group, with fluorine having a slightly stronger effect than chlorine. The combined effect of both halogens results in a highly acidic compound, with a predicted pKa of -1.32, wh

```

## Reports and derived tables
### FILE: pka_calculation_report.md
```text
# pKa Calculation for Chlorofluoroacetic Acid

## Computational Details
- Method: B3LYP/6-31G*
- Solvation: PCM water model
- All structures optimized and verified as true minima (no imaginary frequencies)

## Thermodynamic Data (in Hartree)

| Molecule | Gibbs Free Energy (Hartree) |
|----------|----------------------------|
| Acetic acid | -228.933580 |
| Acetate ion | -228.470660 |
| Fluoroacetic acid | -328.128630 |
| Fluoroacetate ion | -327.674630 |
| Chloroacetic acid | -688.466740 |
| Chloroacetate ion | -688.015520 |
| Chlorofluoroacetic acid | -787.666710 |
| Chlorofluoroacetate ion | -787

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
acetate_ion_optfreq/acetate_ion_distorted.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
acetate_ion_optfreq/acetate_ion_distorted_optfreq.inp | .inp | ! OPT FREQ B3LYP 6-31G* TightSCF | -1,1 | N | N | N | N | N |  |  |  | 
a