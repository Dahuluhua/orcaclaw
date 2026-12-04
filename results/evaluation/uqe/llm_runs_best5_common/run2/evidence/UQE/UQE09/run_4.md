# Artifact evidence bundle
Task: UQE09
Physical run: 4

## File inventory
.bibtex=5, .cpcm=5, .cpcm_corr=5, .densities=5, .densitiesinfo=5, .engrad=5, .gbw=5, .hess=5, .inp=5, .md=1, .opt=5, .out=10, .txt=7, .xyz=24

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE09
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=5; canonical targets=5; normal=5; SCF=5; OPT=5; FREQ=5; Gibbs=5; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G* (5)

## Canonical target coverage from raw artifacts
- target=`acetate_distorted`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H3O2; H=-228.43181493Eh; G=-228.46220467Eh
- target=`acetate_distorted2`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43180568Eh; G=-228.46219106Eh
- target=`acetate_distorted3`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43089790Eh; G=-228.46317825Eh
- target=`acetate_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43179958Eh; G=-228.46218393Eh
- target=`acetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90176130Eh; G=-228.93414747Eh
Raw-problem targets: acetate_distorted:imag>0

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `pKa_calculation_report.md:35`: - **Experimental pKa**: 4.76
- `pKa_calculation_report.md:39`: The significant difference between calculated and experimental pKa values is common in computational chemistry and can be attributed to:
- `pKa_calculation_report.md:49`: - Using an isodesmic reaction approach with a reference acid of known pKa
- `pKa_calculation_report.md:53`: The pKa calculation of acetic acid using B3LYP/6-31G* with CPCM solvation yields a value of 21.72, which overestimates the experimental value of 4.76. This is consistent with known limitations of computational approaches to acid dissociation calculations.

```

## Reports and derived tables
### FILE: pKa_calculation_report.md
```text
# Calculation of pKa for Acetic Acid in Water

## Methodology
- **Level of Theory**: B3LYP/6-31G*
- **Solvation Model**: CPCM (water)
- **Method**: Thermodynamic Cycle Approach
- **Temperature**: 298.15 K

## Computational Strategy
1. Optimized geometry of acetic acid (CH₃COOH) with charge=0, multiplicity=1
2. Optimized geometry of acetate ion (CH₃COO⁻) with charge=-1, multiplicity=1
3. Calculated the Gibbs free energy difference for the deprotonation reaction
4. Applied standard corrections for the free energy of the proton in solution

## Results

### Optimized Structures
Both molecules were succe

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
acetate/acetate_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
acetate_B3LYP_OPT_FREQ/acetate_distorted.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
acetate_B3LYP_OPT_FREQ/acetate_opt_freq.inp | .inp | ! O