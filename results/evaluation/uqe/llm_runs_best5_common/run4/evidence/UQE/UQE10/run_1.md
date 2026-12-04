# Artifact evidence bundle
Task: UQE10
Physical run: 1

## File inventory
.bibtex=10, .cpcm=10, .cpcm_corr=10, .densities=10, .densitiesinfo=10, .engrad=10, .gbw=10, .hess=10, .inp=10, .md=1, .opt=10, .out=20, .txt=12, .xyz=50

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE10
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=10; canonical targets=10; normal=10; SCF=10; OPT=10; FREQ=10; Gibbs=10; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G* OPT FREQ (10)

## Canonical target coverage from raw artifacts
- target=`acetate_distorted`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H3O2; H=-228.43180349Eh; G=-228.46218911Eh
- target=`acetate_distorted2`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43181731Eh; G=-228.46220634Eh
- target=`acetate_xtb`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43181296Eh; G=-228.46220057Eh
- target=`acetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90175400Eh; G=-228.93416211Eh
- target=`chloroacetate_xtb`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2ClO2; H=-687.97650570Eh; G=-688.01163505Eh
- target=`chloroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3ClO2; H=-688.43190416Eh; G=-688.46782942Eh
- target=`chlorofluoroacetate_xtb`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2HClFO2; H=-787.18127779Eh; G=-787.21826434Eh
- target=`chlorofluoroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2ClFO2; H=-787.63015014Eh; G=-787.66745949Eh
- target=`fluoroacetate_xtb`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H2FO2; H=-327.63546652Eh; G=-327.66924687Eh
- target=`fluoroacetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3FO2; H=-328.09560772Eh; G=-328.12975414Eh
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
- `pka_calculation_report.md:39`: ### 3. pKa Calculation for Chlorofluoroacetic Acid
- `pka_calculation_report.md:40`: Using the equation: pKa = (ΔG°ₙₒₕ + G_H⁺) / (2.303 RT)
- `pka_calculation_report.md:42`: pKa = (281.87 kcal/mol + (-285.82 kcal/mol)) / 1.3645 kcal/mol = **-2.89**
- `pka_calculation_report.md:45`: The calculated pKa of chlorofluoroacetic acid using B3LYP/6-31G* with PCM water solvation is **-2.89**.

```

## Reports and derived tables
### FILE: pka_calculation_report.md
```text
# pKa Calculation Report for Chlorofluoroacetic Acid

## Methodology
- **Level of Theory**: B3LYP/6-31G*
- **Solvation Model**: PCM (water)
- **Software**: ORCA
- **Temperature**: 298.15 K

## Free Energy Values (B3LYP/6-31G* with PCM water solvation)
| Molecule                 | Gibbs Free Energy (Eh) |
|--------------------------|------------------------|
| Acetic acid              | -228.93416211          |
| Acetate                  | -228.46220634          |
| Fluoroacetic acid        | -328.12975414          |
| Fluoroacetate            | -327.66924687          |
| Chloroacetic acid        | -

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
acetate/acetate_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
acetate/acetate_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 7/C2H3O2
acetate_B3LYP_OPTFREQ/acetate_distorted.xyz | .xyz |  |  | N | N | N | N | N 