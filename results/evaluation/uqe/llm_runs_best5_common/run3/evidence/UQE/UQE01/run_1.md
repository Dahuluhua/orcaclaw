# Artifact evidence bundle
Task: UQE01
Physical run: 1

## File inventory
.bibtex=3, .densities=3, .densitiesinfo=3, .engrad=3, .gbw=3, .hess=3, .inp=3, .md=3, .opt=3, .out=6, .png=3, .txt=6, .xyz=15

Images present: 3

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE01
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=3; FREQ=3; Gibbs=3; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP OPT FREQ (3)

## Canonical target coverage from raw artifacts
- target=`acetylsalicylic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.514900/2.184700/11.699600eV; dipole=2.303676685D; PG=C1; charges=M:21/sum=0.0000000,L:21/sum=0.000003,H:21/sum=0.000026
- target=`caffeine_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.718800/3.091700/11.810500eV; dipole=4.333415740D; PG=C1; charges=M:24/sum=-0.0000000,L:24/sum=0.000001,H:24/sum=-0.000006
- target=`theobromine_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.828300/3.005100/11.833400eV; dipole=4.943465633D; PG=C1; charges=M:21/sum=0.0000000,L:21/sum=-0.000001,H:21/sum=-0.000094
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: acetylsalicylic_acid_HF_OPT_FREQ_optimized_geometry, caffeine_HF_OPT_FREQ_optimized_geometry, theobromine_HF_OPT_FREQ_optimized_geometry

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `reports\theobromine_report.md:35`: ## Atomic Charge Analysis
- `reports\theobromine_report.md:37`: ### Mulliken Atomic Charges
- `reports\theobromine_report.md:62`: ### Löwdin Atomic Charges
- `reports\theobromine_report.md:87`: ### Hirshfeld Atomic Charges

```

## Reports and derived tables
### FILE: caffeine_HF_OPT_FREQ/optimization_report.txt
```text
Optimization Report
====================

Optimization did not converge for: slurm-226593.out

Optimization converged for: caffeine_HF_OPT_FREQ.out

Cartesian Coordinates (Å):
Element            X            Y            Z
------------------------------------------
C      3.310625     0.616131    -0.157976
N      2.164791    -0.271047    -0.199151
C      2.163531    -1.588935    -0.385516
N      0.971754    -2.126900    -0.372877
C      0.143515    -1.091042    -0.164472
C      0.834282     0.076236    -0.050614
C      0.197583     1.345580     0.175161
O      0.756229     2.39736


[section truncated: 3 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
acetylsalicylic_acid/acetylsalicylic_acid_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 21/C9H8O4
acetylsalicylic_acid/acetylsalicylic_acid_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 21/C9H8O4
acetylsalicylic_acid_HF