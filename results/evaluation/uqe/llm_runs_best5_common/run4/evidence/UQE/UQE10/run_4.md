# Artifact evidence bundle
Task: UQE10
Physical run: 4

## File inventory
.bibtex=9, .cpcm=9, .cpcm_corr=9, .densities=9, .densitiesinfo=9, .engrad=9, .gbw=9, .hess=9, .inp=9, .md=1, .opt=9, .out=18, .txt=11, .xyz=41

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE10
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=9; canonical targets=9; normal=9; SCF=9; OPT=9; FREQ=9; Gibbs=9; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G* (9)

## Canonical target coverage from raw artifacts
- target=`acetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43086933Eh; G=-228.46374327Eh
- target=`acetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90175400Eh; G=-228.93416211Eh
- target=`chloroacetate_ion_distorted`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2ClO2; H=-687.97651092Eh; G=-688.01164310Eh
- target=`chloroacetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H2ClO2; H=-687.97299797Eh; G=-688.00648445Eh
- target=`chloroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3ClO2; H=-688.43188220Eh; G=-688.46791927Eh
- target=`chlorofluoroacetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2HClFO2; H=-787.18125775Eh; G=-787.21830074Eh
- target=`chlorofluoroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2ClFO2; H=-787.63015485Eh; G=-787.66752444Eh
- target=`fluoroacetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2FO2; H=-327.63548982Eh; G=-327.66919173Eh
- target=`fluoroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3FO2; H=-328.09559975Eh; G=-328.12969669Eh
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
- `pKa_calculation_results.md:31`: - pKa = 0.2382 * ΔG + -65.7207
- `pKa_calculation_results.md:34`: ## Validation of Calibration
- `pKa_calculation_results.md:35`: Prediction of known pKa values using average G_H+ approach:
- `pKa_calculation_results.md:40`: ## Predicted pKa of Chlorofluoroacetic Acid

```

## Reports and derived tables
### FILE: pKa_calculation_results.md
```text
# pKa Calculation Results for Chlorofluoroacetic Acid

## Computational Details
- DFT Method: B3LYP/6-31G*
- Solvation Model: CPCM (Water)

## Gibbs Free Energies (Hartree)
- Acetic acid: -228.93416211
- Acetate ion: -228.46374327
- Fluoroacetic acid: -328.12969669
- Fluoroacetate ion: -327.66919173
- Chloroacetic acid: -688.46791927
- Chloroacetate ion: -688.0116431
- Chlorofluoroacetic acid: -787.66752444
- Chlorofluoroacetate ion: -787.21830074

## Deprotonation Free Energies (without H+, in kcal/mol)
- Acetic acid: 295.19
- Fluoroacetic acid: 288.97
- Chloroacetic acid: 286.32
- Chlorofluoroace

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
molecules/acetate_ion_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
molecules/acetate_ion_opt_freq/acetate_ion_opt_freq.inp | .inp | ! OPT FREQ B3LYP 6-31G* | -1,1 | N | N | N | N | N |  |  |  | 
molecules/acetate_io