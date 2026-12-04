# Artifact evidence bundle
Task: UQE03
Physical run: 4

## File inventory
.bibtex=3, .densities=3, .densitiesinfo=3, .engrad=3, .gbw=3, .hess=3, .inp=3, .md=16, .opt=3, .out=9, .png=3, .py=3, .txt=8, .xyz=16

Images present: 3

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE03
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=3; FREQ=3; Gibbs=3; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ HF def2-SVP (3)

## Canonical target coverage from raw artifacts
- target=`chlorine_trifluoride_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; dipole=0.998271583D; PG=C2v; charges=M:4/sum=-0.0000000,L:4/sum=0.000001,H:4/sum=0.000034; coord=Cl#1 CN=3 lig=F3 r=1.577-1.679A angles90/109/120/180=2/0/0/1
- target=`cr_hexacarbonyl_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.749200/2.043500/10.792700eV; dipole=0.001477303D; PG=C1; charges=M:13/sum=0.0000000,L:13/sum=0.000000,H:13/sum=0.000039; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`fluorophosphoric_acid_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.321700/9.639500/15.961200eV; dipole=3.193313504D; PG=C1; charges=M:6/sum=-1.0000000,L:6/sum=-0.999999,H:6/sum=-0.999976; coord=P#2 CN=4 lig=F1,O3 r=1.465-1.632A angles90/109/120/180=1/5/2/0
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: chlorine_trifluoride, cr_hexacarbonyl, fluorophosphoric_acid

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:121`: Index Element       Charge
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:130`: Hirshfeld Atomic Charges:
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:131`: Index Element       Charge
- `fluorophosphoric_acid_opt_freq_hf\optimization_report.txt:141`: Optimization did not converge for: slurm-227293.out

```

## Reports and derived tables
### FILE: chlorine_trifluoride_opt_freq_hf/chlorine_trifluoride_final_report.md
```text
# Chlorine Trifluoride - Computational Analysis Report

## Section 1: Computational Method
Hartree-Fock (HF) with def2-SVP basis set in gas phase using ORCA.

## Section 2: Molecular Properties
Key: TOTAL SCF ENERGY
Value: 
Total Energy       :       -757.09369886931552 Eh          -20601.56691 eV

Components:
Nuclear Repulsion  :        199.00930611909737 Eh            5415.31853 eV
Electronic Energy  :       -956.10300498841286 Eh          -26016.88544 eV
One Electron Energy:      -1446.28636266701051 Eh          -39355.45272 eV
Two Electron Energy:     


[section truncated: 6 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
chlorine_trifluoride/chlorine_trifluoride_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 4/ClF3
chlorine_trifluoride/chlorine_trifluoride_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 4/ClF3
chlorine_trifluoride_opt_freq