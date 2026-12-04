# Compact forensic evidence index: UQE09
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=4; canonical targets=4; normal=4; SCF=4; OPT=4; FREQ=4; Gibbs=4; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G* (4)

## Canonical target coverage from raw artifacts
- target=`acetate_distorted`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H3O2; H=-228.43180349Eh; G=-228.46218911Eh
- target=`acetate_distorted2`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43181731Eh; G=-228.46220634Eh
- target=`acetate_xtb`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.43181296Eh; G=-228.46220057Eh
- target=`acetic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90160851Eh; G=-228.93401544Eh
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
- `acetic_acid_pKa_report.md:26`: - ΔG° = G°(A⁻) + G°(H⁺) - G°(HA) = 0.04800910 Hartree = 30.13 kcal/mol
- `acetic_acid_pKa_report.md:27`: - pKa = ΔG°/(2.303·RT) = 30.13/1.364 = 22.09
- `acetic_acid_pKa_report.md:30`: The calculated pKa of acetic acid in water at the B3LYP/6-31G* level of theory with CPCM solvation is **22.09**.
- `acetic_acid_pKa_report.md:33`: - The experimental pKa of acetic acid is approximately 4.76.
