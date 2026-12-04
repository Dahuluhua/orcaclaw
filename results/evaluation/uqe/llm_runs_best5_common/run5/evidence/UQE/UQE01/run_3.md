# Artifact evidence bundle
Task: UQE01
Physical run: 3

## File inventory
.bibtex=3, .densities=3, .densitiesinfo=3, .engrad=3, .gbw=3, .hess=3, .inp=3, .md=23, .opt=3, .out=6, .png=3, .txt=5, .xyz=12

Images present: 3

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE01
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=3; FREQ=3; Gibbs=3; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP OPT FREQ (3)

## Canonical target coverage from raw artifacts
- target=`acetylsalicylic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.514900/2.184700/11.699600eV; dipole=2.303676683D; PG=C1; charges=M:21/sum=-0.0000000,L:21/sum=0.000003,H:21/sum=0.000026
- target=`caffeine_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.718800/3.091700/11.810500eV; dipole=4.333415740D; PG=C1; charges=M:24/sum=-0.0000000,L:24/sum=0.000001,H:24/sum=-0.000006
- target=`theobromine_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.828300/3.005100/11.833400eV; dipole=4.943465633D; PG=C1; charges=M:21/sum=0.0000000,L:21/sum=-0.000001,H:21/sum=-0.000094
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: acetylsalicylic_acid_HF_OPTFREQ_geometry, caffeine_HF_OPTFREQ_geometry, theobromine_HF_OPTFREQ_geometry

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `theobromine_HF_OPTFREQ\theobromine_report.md:37`: Multiplicity       :   1
- `theobromine_HF_OPTFREQ\theobromine_report.md:7808`: * MULLIKEN POPULATION ANALYSIS *
- `theobromine_HF_OPTFREQ\theobromine_report.md:7813`: Key: MULLIKEN ATOMIC CHARGES
- `theobromine_HF_OPTFREQ\theobromine_report.md:7835`: Sum of atomic charges:    0.0000000

```

## Reports and derived tables
### FILE: acetylsalicylic_acid_HF_OPTFREQ/acetylsalicylic_acid_energy.md
```text
Key: TOTAL SCF ENERGY
Value: 
Total Energy       :       -644.47944566225544 Eh          -17537.17729 eV

Components:
Nuclear Repulsion  :        791.44979524084158 Eh           21536.44382 eV
Electronic Energy  :      -1435.92924090309702 Eh          -39073.62111 eV
One Electron Energy:      -2452.16969041576522 Eh          -66726.92961 eV
Two Electron Energy:       1016.24044951266819 Eh           27653.30850 eV

Virial components:
Potential Energy   :      -1286.85574335475394 Eh          -35017.12501 eV
Kinetic Energy     :        642.37629769249838 Eh       


[section truncated: 8 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
acetylsalicylic_acid_HF_OPTFREQ/acetylsalicylic_acid_HF_OPTFREQ.inp | .inp | ! HF def2-SVP OPT FREQ | 0,1 | N | N | N | N | N |  |  |  | 
acetylsalicylic_acid_HF_OPTFREQ/acetylsalicylic_acid_HF_OPTFREQ.out | .out |  |  | Y | Y | Y | Y 