# Artifact evidence bundle
Task: UQE03
Physical run: 2

## File inventory
.bibtex=3, .densities=3, .densitiesinfo=3, .engrad=3, .gbw=3, .hess=3, .inp=3, .md=3, .opt=3, .out=6, .png=3, .py=2, .txt=10, .xyz=16

Images present: 3

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE03
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=3; FREQ=3; Gibbs=3; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ HF def2-SVP (3)

## Canonical target coverage from raw artifacts
- target=`chlorine_trifluoride_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.604100/1.261100/15.865200eV; dipole=0.998271584D; PG=C2v; charges=M:4/sum=-0.0000000,L:4/sum=0.000001,H:4/sum=0.000034; coord=Cl#1 CN=3 lig=F3 r=1.577-1.679A angles90/109/120/180=2/0/0/1
- target=`chromium_hexacarbonyl_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.749200/2.043500/10.792700eV; dipole=0.001530929D; PG=C1; charges=M:13/sum=-0.0000000,L:13/sum=0.000002,H:13/sum=0.000225; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`fluorophosphoric_acid_deprotonated_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.321500/9.640400/15.961900eV; dipole=3.193191570D; PG=C1; charges=M:6/sum=-1.0000000,L:6/sum=-1.000000,H:6/sum=-1.000002; coord=P#2 CN=4 lig=F1,O3 r=1.465-1.632A angles90/109/120/180=1/5/2/0
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: chlorine_trifluoride_optimized, chromium_hexacarbonyl_optimized, fluorophosphoric_acid_optimized

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `reports\Fluorophosphoric_Acid_report.md:20`: ## Atomic Charges
- `reports\Fluorophosphoric_Acid_report.md:21`: ### Mulliken Charges
- `reports\Fluorophosphoric_Acid_report.md:29`: ### Löwdin Charges
- `reports\Fluorophosphoric_Acid_report.md:37`: ### Hirshfeld Charges

```

## Reports and derived tables
### FILE: chlorine_trifluoride_HF_OPT_FREQ/chlorine_trifluoride_xyz_for_report.txt
```text
4
Coordinates from ORCA-job chlorine_trifluoride E -757.093698869316
  Cl         -0.00000000013864      0.00000034301429     -0.02181958014425
  F           1.67590496445877     -0.00000018411042      0.08625928118670
  F          -1.67590496506178     -0.00000018411042      0.08625927991266
  F           0.00000000074165      0.00000002520656      1.55536583904489

```

### FILE: chlorine_trifluoride_HF_OPT_FREQ/optimization_report.txt
```text
Optimization Report
====================

Optimization did not converge for: slurm-226442.out

Optimization con


[section truncated: 6 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
chlorine_trifluoride/chlorine_trifluoride_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 4/ClF3
chlorine_trifluoride/chlorine_trifluoride_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 4/ClF3
chlorine_trifluoride_HF_OPT_F