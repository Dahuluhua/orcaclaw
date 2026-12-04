# Artifact evidence bundle
Task: UQE09
Physical run: 8

## File inventory
.bibtex=2, .cpcm=2, .cpcm_corr=2, .densities=2, .densitiesinfo=2, .engrad=2, .gbw=2, .hess=2, .inp=2, .md=1, .opt=2, .out=4, .png=2, .txt=4, .xyz=11

Images present: 2

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE09
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=2; canonical targets=2; normal=2; SCF=2; OPT=2; FREQ=2; Gibbs=2; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G* (2)

## Canonical target coverage from raw artifacts
- target=`acetate_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.42944998Eh; G=-228.46232720Eh
- target=`acetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90160851Eh; G=-228.93401544Eh
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=2; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: acetate_ion_opt_freq, acetic_acid_opt_freq

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `pKa_acetic_acid_report.md:14`: - Experimental pKa = 4.76
- `pKa_acetic_acid_report.md:15`: - Error = 17.31 pKa units
- `pKa_acetic_acid_report.md:18`: The pKa of acetic acid was calculated to be 22.07, compared to the experimental value of 4.76.
- `pKa_acetic_acid_report.md:19`: This represents a deviation of 17.31 pKa units, which is 363.6% from the experimental value.

```

## Reports and derived tables
### FILE: pKa_acetic_acid_report.md
```text
# pKa Calculation for Acetic Acid in Water

## Calculation Details
- Method: B3LYP/6-31G*
- Solvation Model: CPCM (water)
- Temperature: 298.15 K

## Results
- G(acetic acid) = -228.93401544 Hartree = -143658.16 kcal/mol
- G(acetate ion) = -228.4623272 Hartree = -143362.17 kcal/mol
- G(H+) in solution = -265.90 kcal/mol
- ΔG for deprotonation = 30.09 kcal/mol
- **Calculated pKa = 22.07**
- Experimental pKa = 4.76
- Error = 17.31 pKa units

## Conclusion
The pKa of acetic acid was calculated to be 22.07, compared to the experimental value of 4.76. 
This represents a deviation of 17.31 pKa units, whic

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
acetate_ion/acetate_ion_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
acetate_ion/acetate_ion_optimized_b3lyp.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
acetate_ion_opt_freq_b3lyp/acetate_ion_opt_freq.i