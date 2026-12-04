# Artifact evidence bundle
Task: UQE03
Physical run: 9

## File inventory
.bibtex=5, .carthess=2, .densities=5, .densitiesinfo=5, .engrad=5, .gbw=5, .hess=3, .inp=5, .opt=5, .out=14, .png=3, .py=3, .txt=13, .xyz=20

Images present: 3

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE03
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=5; canonical targets=3; normal=5; SCF=5; OPT=3; FREQ=3; Gibbs=3; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP OPT FREQ (3); ! HF def2-SVP OPT FREQ TIGHTSCF TIGHTOPT SCFCONV8 (2)

## Canonical target coverage from raw artifacts
- target=`clf3_xtb`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=1; imag=0; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-13.548800/1.467900/15.016700eV; dipole=1.427723204D; PG=C1; charges=M:4/sum=0.0000000,L:4/sum=0.000001,H:4/sum=-0.000080; coord=Cl#2 CN=1 lig=F1 r=1.614-1.614A angles90/109/120/180=0/0/0/0
- target=`cr_hexacarbonyl_xtb`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=1; imag=0; formula=C6H6CrO6; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-9.856900/1.924200/11.781100eV; dipole=3.181231824D; PG=C1; charges=M:19/sum=-0.0000000,L:19/sum=0.000002,H:19/sum=0.000090; coord=Cr#1 CN=10 lig=C6,O4 r=2.014-2.883A angles90/109/120/180=9/10/9/1
- target=`fluorophosphoric_acid_deprotonated_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.321700/9.639400/15.961100eV; dipole=3.193177289D; PG=C1; charges=M:6/sum=-1.0000000,L:6/sum=-1.000001,H:6/sum=-1.000013; coord=P#2 CN=4 lig=F1,O3 r=1.465-1.632A angles90/109/120/180=1/5/2/0
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: ClF3_optimized_structure, Cr_hexacarbonyl_optimized_structure, Fluorophosphoric_acid_optimized_structure

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `reports\fluorophosphoric_acid_report.txt:35`: ### Mulliken Atomic Charges
- `reports\fluorophosphoric_acid_report.txt:45`: ### Löwdin Atomic Charges
- `reports\fluorophosphoric_acid_report.txt:55`: ### Hirshfeld Atomic Charges
- `reports\fluorophosphoric_acid_report.txt:65`: *Note: An image of the optimized structure is available at: Fluorophosphoric_acid_HF_OPT_FREQ/Fluorophosphoric_acid_optimized_structure.png*

```

## Reports and derived tables
### FILE: ClF3_HF_OPT_FREQ_retry/optimization_report.txt
```text
Optimization Report
====================

Optimization did not converge for: slurm-227350.out

Optimization converged for: ClF3.out

Cartesian Coordinates (Å):
Element            X            Y            Z
------------------------------------------
F      1.213313     0.811983    -0.044064
Cl     1.695404    -0.719808     0.118722
F      5.436755    -0.597945     0.072318
F      5.067099     0.673131    -0.093536

Total SCF Energy: -757.11851647279627 Hartree
Point Group: C1
Dipole Moment: 1.427723204 Debye

Orbital Energies:
 NO          OCC       E (Eh)
----------------------


[section truncated: 5 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
ClF3/ClF3_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 4/ClF3
ClF3/ClF3_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 4/ClF3
ClF3_HF_OPT_FREQ/ClF3.inp | .inp | ! HF def2-SVP OPT FREQ | 0,1 | N | N | N | N | N |  |  |  