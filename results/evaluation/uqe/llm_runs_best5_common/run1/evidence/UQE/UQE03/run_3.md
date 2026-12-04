# Artifact evidence bundle
Task: UQE03
Physical run: 3

## File inventory
.bibtex=4, .densities=4, .densitiesinfo=4, .engrad=4, .gbw=4, .hess=4, .inp=4, .md=21, .opt=4, .out=8, .png=3, .py=6, .txt=12, .xyz=19

Images present: 3

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE03
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=4; canonical targets=4; normal=4; SCF=4; OPT=4; FREQ=4; Gibbs=4; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ HF def2-SVP (4)

## Canonical target coverage from raw artifacts
- target=`chlorine_trifluoride_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.603000/1.261700/15.864700eV; dipole=0.999090139D; PG=Cs; charges=M:4/sum=-0.0000000,L:4/sum=0.000000,H:4/sum=-0.000002; coord=Cl#2 CN=3 lig=F3 r=1.577-1.679A angles90/109/120/180=2/0/0/1
- target=`chlorine_trifluoride_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=2; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-13.505100/0.140900/13.646000eV; dipole=0.000227395D; PG=D3h; charges=M:4/sum=0.0000000,L:4/sum=0.000001,H:4/sum=0.000049; coord=Cl#2 CN=3 lig=F3 r=1.703-1.703A angles90/109/120/180=0/3/3/0
- target=`chromium_hexacarbonyl_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.749500/2.043500/10.793000eV; dipole=0.001799481D; PG=C1; charges=M:13/sum=0.0000000,L:13/sum=0.000001,H:13/sum=-0.000034; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`fluorophosphoric_acid_deprotonated_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.321400/9.640000/15.961400eV; dipole=3.193368837D; PG=C1; charges=M:6/sum=-1.0000000,L:6/sum=-1.000000,H:6/sum=-0.999977; coord=P#2 CN=4 lig=F1,O3 r=1.465-1.632A angles90/109/120/180=1/5/2/0
Raw-problem targets: chlorine_trifluoride_xtb:imag>0

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: chlorine_trifluoride_distorted_HF_opt_freq, chromium_hexacarbonyl_HF_opt_freq, fluorophosphoric_acid_HF_opt_freq

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:203`: Key: HIRSHFELD ANALYSIS
- `fluorophosphoric_acid\fluorophosphoric_acid_report.md:208`: ATOM     CHARGE      SPIN
- `fluorophosphoric_acid\optimization_report.txt:1`: Optimization Report
- `optimization_report.txt:1`: Optimization Report

```

## Reports and derived tables
### FILE: chlorine_trifluoride/chlorine_trifluoride_distorted_HF_opt_freq/optimization_report.txt
```text
Optimization Report
====================

Optimization did not converge for: slurm-226466.out

Optimization converged for: chlorine_trifluoride_distorted_HF_opt_freq.out

Cartesian Coordinates (Å):
Element            X            Y            Z
------------------------------------------
F      0.916649     0.482495     0.490507
Cl     2.289345    -0.189468    -0.204829
F      3.112652     0.745431     0.762586
F      3.775173    -0.733202    -0.767472

Total SCF Energy: -757.09369881220414 Hartree
Point Group: Cs
Dipole Moment: 0.99909013


[section truncated: 12 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
chlorine_trifluoride/chlorine_trifluoride_distorted_HF_opt_freq/chlorine_trifluoride_distorted.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 4/ClF3
chlorine_trifluoride/chlorine_trifluoride_distorted_HF_opt_freq/chlorine_trifluoride_