---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE04", "run_id": "3", "display_digest": "3291dc72e17ade121384b0e2dba81885e3cf4e87b71b194265dcf1e37b320f10", "source_bundle_digest": "4abf2ca8e79b7d5f75079771ed904ef254c13674b64670ac4f25b72c58e9df53", "source_index_digest": "8fb4c61ff257b319b8840a938088eae32144a0d894c8db2ea328962f96eebaa6"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 3
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Condensed_Fukui_Functions_iter3
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=33
Artifact extensions: .engrad=1, .gbw=4, .hess=1, .inp=4, .json=1, .md=1, .opt=1, .out=8, .txt=5, .xyz=7

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
toluene_anion | 1/1 | NORMAL | ! HF ROHF cc-pVTZ TightSCF SP SlowConv Mulliken Loewdin Hirshfeld | -1/2 | -269.723059103000// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY |
toluene_cation | 1/1 | NORMAL | ! HF ROHF cc-pVTZ TightSCF SP SlowConv Mulliken Loewdin Hirshfeld | 1/2 | -269.539563485139// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY |
toluene_neutral | 1/1 | NORMAL | ! HF cc-pVTZ TightSCF SP Mulliken Loewdin Hirshfeld | 0/1 | -269.830187120423// | ;0 | DIPOLE;POPULATIONS |
toluene_opt_HF | 1/1 | NORMAL | ! HF cc-pVTZ TightSCF TightOpt Opt Freq XYZFile | 0/1 | -269.830187120322/-269.68796955/-269.72485946 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- toluene_anion/toluene_opt_HF.xyz | bytes=1189
- toluene_cation/toluene_opt_HF.xyz | bytes=1189
- toluene_fukui_report.md | bytes=8648
- toluene_neutral/toluene_opt_HF.xyz | bytes=1189
- toluene_opt_HF/toluene.xyz | bytes=604
- toluene_opt_HF/toluene_opt_HF.hess | bytes=95253
- toluene_opt_HF/toluene_opt_HF.xyz | bytes=1189
- toluene_opt_HF/toluene_opt_HF_trj.xyz | bytes=4614
- toluene_opt_HF/toluene_xtb.xyz | bytes=1242

## Scientific evidence sections

### E001 — Neutral-toluene reference optimization plan for finite-difference calculations
- [derived] job= toluene_fukui_report.md:22 ::
L17: |---------|--------|--------------|-----------|-------------|
L18: | Neutral | 0 | 1 | 50 | Reference (N) |
L19: | Cation | +1 | 2 | 49 | N−1 electrons |
L20: | Anion |
...CONTENT_TRUNCATED...
\              /
L35:             C3 -------- C2
L36:            /              \
L37:     H --- C4              C1 --- C0 --- H
L38:            \              /      |
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/t
...CONTENT_TRUNCATED...
49 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133

### E002 — Common neutral-geometry planning for N, N+1, and N−1 single-point calculations
- [derived] job= toluene_fukui_report.md:24 ::
L19: | Cation | +1 | 2 | 49 | N−1 electrons |
L20: | Anion | −1 | 2 | 51 | N+1 electrons |
L21: 
L22: ### Fukui Function Definitions (Charge-Based)
L23: 
L24: - **f⁺(A)** =
...CONTENT_TRUNCATED...
\
L37:     H --- C4              C1 --- C0 --- H
L38:            \              /      |
L39:             C5 -------- C6       H
L40:            /              \
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256=37f003
...CONTENT_TRUNCATED...
9 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133

### E003 — Mulliken, Hirshfeld, and Löwdin population-analysis coverage across electron-count states
- [derived] job= toluene_fukui_report.md:22 ::
L17: |---------|--------|--------------|-----------|-------------|
L18: | Neutral | 0 | 1 | 50 | Reference (N) |
L19: | Cation | +1 | 2 | 49 | N−1 electrons |
L20: | Anion
...CONTENT_TRUNCATED...
\              /
L35:             C3 -------- C2
L36:            /              \
L37:     H --- C4              C1 --- C0 --- H
L38:            \              /      |
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256=37f00
...CONTENT_TRUNCATED...
| +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133

### E004 — Carbon-atom f+ and f− analysis plan, sign conventions, and three-scheme comparison
- [derived] job= toluene_fukui_report.md:22 ::
L17: |---------|--------|--------------|-----------|-------------|
L18: | Neutral | 0 | 1 | 50 | Reference (N) |
L19: | Cation | +1 | 2 | 49 | N−1 electrons |
...CONTENT_TRUNCATED...
/
L35:             C3 -------- C2
L36:            /              \
L37:     H --- C4              C1 --- C0 --- H
L38:            \              /      |
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=t
...CONTENT_TRUNCATED...
28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133

### E005 — Neutral toluene connectivity and reference-molecule identity
- [geometry] job=toluene_xtb toluene_opt_HF/toluene_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF/toluene_xtb.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=90bdc998aa50f89963fd2bf05724b748174f964e8f16f71cb83261a46
...CONTENT_TRUNCATED...
4001 0.37167443
L19: H -1.76283052 2.24540728 0.26727905
L20: H -3.14219599 0.24000275 -0.14387944
L21: H -2.05066298 -1.95280160 -0.44967713
L22: H 0.39796246 -2.13664390 -0.34462857
- [geometry] job=toluene toluene_opt_HF/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=6f04dcd4d344039047757d019bf7626f395cdc0f90a9636be8262f654fac4
...CONTENT_TRUNCATED...
2300 0.38723800
L19: H -1.77470400 2.25820200 0.27448900
L20: H -3.15351100 0.24112900 -0.14593400
L21: H -2.06428800 -1.96556500 -0.44683200
L22: H 0.39549500 -2.16310200 -0.33745700

### E006 — Charge 0 and singlet multiplicity specifications for the neutral toluene reference
- [geometry] job=toluene_xtb toluene_opt_HF/toluene_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF/toluene_xtb.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=90bdc998aa50f89963fd2bf05724b748174f964e8f16f71cb83261a46
...CONTENT_TRUNCATED...
4001 0.37167443
L19: H -1.76283052 2.24540728 0.26727905
L20: H -3.14219599 0.24000275 -0.14387944
L21: H -2.05066298 -1.95280160 -0.44967713
L22: H 0.39796246 -2.13664390 -0.34462857
- [geometry] job=toluene toluene_opt_HF/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=6f04dcd4d344039047757d019bf7626f395cdc0f90a9636be8262f654fac4
...CONTENT_TRUNCATED...
2300 0.38723800
L19: H -1.77470400 2.25820200 0.27448900
L20: H -3.15351100 0.24112900 -0.14593400
L21: H -2.06428800 -1.96556500 -0.44683200
L22: H 0.39549500 -2.16310200 -0.33745700

### E007 — Atom-order correspondence and seven-carbon indexing across neutral, anion, and cation single points
- [geometry] job=toluene_xtb toluene_opt_HF/toluene_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF/toluene_xtb.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=90bdc998aa50f89963fd2bf05724b748174f964e8f1
...CONTENT_TRUNCATED...
3
L19: H -1.76283052 2.24540728 0.26727905
L20: H -3.14219599 0.24000275 -0.14387944
L21: H -2.05066298 -1.95280160 -0.44967713
L22: H 0.39796246 -2.13664390 -0.34462857
- [geometry] job=toluene toluene_opt_HF/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=6f04dcd4d344039047757d019bf7626f395cdc0f90a9636
...CONTENT_TRUNCATED...
0
L19: H -1.77470400 2.25820200 0.27448900
L20: H -3.15351100 0.24112900 -0.14593400
L21: H -2.06428800 -1.96556500 -0.44683200
L22: H 0.39549500 -2.16310200 -0.33745700

### E008 — Cartesian-coordinate comparison across N, N+1, and N−1 single-point jobs
- [geometry] job=toluene_xtb toluene_opt_HF/toluene_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF/toluene_xtb.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=90bdc998aa50f89963fd2bf05724b748174f964e8f16f71cb83
...CONTENT_TRUNCATED...
.37167443
L19: H -1.76283052 2.24540728 0.26727905
L20: H -3.14219599 0.24000275 -0.14387944
L21: H -2.05066298 -1.95280160 -0.44967713
L22: H 0.39796246 -2.13664390 -0.34462857
- [geometry] job=toluene toluene_opt_HF/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=6f04dcd4d344039047757d019bf7626f395cdc0f90a9636be8262f6
...CONTENT_TRUNCATED...
.38723800
L19: H -1.77470400 2.25820200 0.27448900
L20: H -3.15351100 0.24112900 -0.14593400
L21: H -2.06428800 -1.96556500 -0.44683200
L22: H 0.39549500 -2.16310200 -0.33745700

### E009 — Neutral-toluene geometry-optimization evidence and HF/ROHF cc-pVTZ settings
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutr
...CONTENT_TRUNCATED...
+0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653
...CONTENT_TRUNCATED...
C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [structured] job=toluene_neutral normal=True toluene_neutral/toluene_neutral.out#atomic_populations@L1179:64 ::
L58: RAW_L1230: FINAL SINGLE POINT ENERGY      -269.830187120423
L59: RAW_L1231: -------------------------   --------------------
L60: RAW_L1232: 
L61: RAW_L1233: 
L62: R
...CONTENT_TRUNCATED...
c polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1253: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1254: Static polarizability (Quad./Quad.)     ...  NO

### E010 — Neutral single-point geometry provenance, charge 0, and singlet multiplicity settings
- [orca_input] job=toluene_neutral normal=True toluene_neutral/toluene_neutral.inp:13 ::
L11: %maxcore 4000
L12: 
L13: * xyzfile 0 1 toluene_opt_HF.xyz
- [orca_input] job=toluene_opt_HF normal=True toluene_opt_HF/toluene_opt_HF.inp:4 ::
L2: # Ground state closed-shell optimization to minimum
L3: 
L4: ! HF cc-pVTZ TightSCF TightOpt Opt Freq XYZFile
L5: 
L6: %pal
L7:   nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: * xyzfile 0 1 toluene_xtb.xyz

### E011 — Neutral-toluene Mulliken populations and charges
- [orca_input] job=toluene_neutral normal=True toluene_neutral/toluene_neutral.inp:13 ::
L11: %maxcore 4000
L12: 
L13: * xyzfile 0 1 toluene_opt_HF.xyz
- [orca_input] job=toluene_opt_HF normal=True toluene_opt_HF/toluene_opt_HF.inp:4 ::
L2: # Ground state closed-shell optimization to minimum
L3: 
L4: ! HF cc-pVTZ TightSCF TightOpt Opt Freq XYZFile
L5: 
L6: %pal
L7:   nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: * xyzfile 0 1 toluene_xtb.xyz

### E012 — Neutral-toluene Löwdin populations and charges
- [orca_input] job=toluene_neutral normal=True toluene_neutral/toluene_neutral.inp:13 ::
L11: %maxcore 4000
L12: 
L13: * xyzfile 0 1 toluene_opt_HF.xyz
- [orca_input] job=toluene_opt_HF normal=True toluene_opt_HF/toluene_opt_HF.inp:4 ::
L2: # Ground state closed-shell optimization to minimum
L3: 
L4: ! HF cc-pVTZ TightSCF TightOpt Opt Freq XYZFile
L5: 
L6: %pal
L7:   nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: * xyzfile 0 1 toluene_xtb.xyz

### E013 — Neutral-toluene Hirshfeld populations and charges
- [orca_input] job=toluene_neutral normal=True toluene_neutral/toluene_neutral.inp:13 ::
L11: %maxcore 4000
L12: 
L13: * xyzfile 0 1 toluene_opt_HF.xyz
- [orca_input] job=toluene_opt_HF normal=True toluene_opt_HF/toluene_opt_HF.inp:4 ::
L2: # Ground state closed-shell optimization to minimum
L3: 
L4: ! HF cc-pVTZ TightSCF TightOpt Opt Freq XYZFile
L5: 
L6: %pal
L7:   nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: * xyzfile 0 1 toluene_xtb.xyz

### E014 — N+1 anion single-point geometry provenance, charge −1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_anion normal=True toluene_anion/toluene_anion.inp:13 ::
L11: %maxcore 4000
L12: 
L13: * xyzfile -1 2 toluene_opt_HF.xyz
- [orca_input] job=toluene_opt_HF normal=True toluene_opt_HF/toluene_opt_HF.inp:4 ::
L2: # Ground state closed-shell optimization to minimum
L3: 
L4: ! HF cc-pVTZ TightSCF TightOpt Opt Freq XYZFile
L5: 
L6: %pal
L7:   nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: * xyzfile 0 1 toluene_xtb.xyz

### E015 — Anion Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_anion normal=True toluene_anion/toluene_anion.inp:13 ::
L11: %maxcore 4000
L12: 
L13: * xyzfile -1 2 toluene_opt_HF.xyz
- [orca_input] job=toluene_opt_HF normal=True toluene_opt_HF/toluene_opt_HF.inp:4 ::
L2: # Ground state closed-shell optimization to minimum
L3: 
L4: ! HF cc-pVTZ TightSCF TightOpt Opt Freq XYZFile
L5: 
L6: %pal
L7:   nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: * xyzfile 0 1 toluene_xtb.xyz

### E016 — N−1 cation single-point geometry provenance, charge +1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_cation normal=True toluene_cation/toluene_cation.inp:13 ::
L11: %maxcore 4000
L12: 
L13: * xyzfile 1 2 toluene_opt_HF.xyz
- [orca_input] job=toluene_opt_HF normal=True toluene_opt_HF/toluene_opt_HF.inp:4 ::
L2: # Ground state closed-shell optimization to minimum
L3: 
L4: ! HF cc-pVTZ TightSCF TightOpt Opt Freq XYZFile
L5: 
L6: %pal
L7:   nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: * xyzfile 0 1 toluene_xtb.xyz

### E017 — Cation Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_cation normal=True toluene_cation/toluene_cation.inp:13 ::
L11: %maxcore 4000
L12: 
L13: * xyzfile 1 2 toluene_opt_HF.xyz
- [orca_input] job=toluene_opt_HF normal=True toluene_opt_HF/toluene_opt_HF.inp:4 ::
L2: # Ground state closed-shell optimization to minimum
L3: 
L4: ! HF cc-pVTZ TightSCF TightOpt Opt Freq XYZFile
L5: 
L6: %pal
L7:   nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: * xyzfile 0 1 toluene_xtb.xyz

### E018 — SCF convergence evidence across all three electron-count single points
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_
...CONTENT_TRUNCATED...
+0.044649 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [structured] job=toluene_anion normal=True toluene_anion/toluene_anion.out#atomic_populations@L1602:64 ::
L58: RAW_L1653: FINAL SINGLE POINT ENERGY      -269.723059103000
L59: RAW_L1654: -------------------------   --------------------
L60: RAW_L1655: 
L61: RAW_L1656: 
L62: RAW_L1657:
...CONTENT_TRUNCATED...
1675: Static polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1676: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1677: Static polarizability (Quad./Quad.)     ...  NO

### E019 — Ionic-geometry treatment and optimization history before finite-difference population analysis
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/
...CONTENT_TRUNCATED...
9 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [structured] job=toluene_anion normal=True toluene_anion/toluene_anion.out#atomic_populations@L1602:64 ::
L58: RAW_L1653: FINAL SINGLE POINT ENERGY      -269.723059103000
L59: RAW_L1654: -------------------------   --------------------
L60: RAW_L1655: 
L61: RAW_L1656: 
L62: RAW_
...CONTENT_TRUNCATED...
atic polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1676: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1677: Static polarizability (Quad./Quad.)     ...  NO

### E020 — Atom-index mapping and atom-list completeness across the three outputs
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256=37f0
...CONTENT_TRUNCATED...
| +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [structured] job=toluene_anion normal=True toluene_anion/toluene_anion.out#atomic_populations@L1602:64 ::
L58: RAW_L1653: FINAL SINGLE POINT ENERGY      -269.723059103000
L59: RAW_L1654: -------------------------   --------------------
L60: RAW_L1655: 
L61: RAW_L1656: 
L62: RA
...CONTENT_TRUNCATED...
ic polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1676: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1677: Static polarizability (Quad./Quad.)     ...  NO

### E021 — Carbon population and charge extraction and alignment across N, N+1, N−1 and the three population schemes
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256
...CONTENT_TRUNCATED...
178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:24 ::
L19: | Cation | +1 | 2 | 49 | N−1 electrons |
L20: | Anion | −1 | 2 | 51 | N+1 electrons |
L21: 
L22: ### Fukui Function Definitions (Charge-Based)
L23: 
L24: - **f⁺(
...CONTENT_TRUNCATED...
\
L37:     H --- C4              C1 --- C0 --- H
L38:            \              /      |
L39:             C5 -------- C6       H
L40:            /              \

### E022 — Charge and electron-population sign conventions in f+ and f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluen
...CONTENT_TRUNCATED...
189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:25 ::
L20: | Anion | −1 | 2 | 51 | N+1 electrons |
L21: 
L22: ### Fukui Function Definitions (Charge-Based)
L23: 
L24: - **f⁺(A)** = q_A(N) − q_A(N+1) → Susceptibility t
...CONTENT_TRUNCATED...
C1 --- C0 --- H
L38:            \              /      |
L39:             C5 -------- C6       H
L40:            /              \
L41:           H                H

### E023 — Carbon-by-carbon Mulliken f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256=37f0035ddc344927
...CONTENT_TRUNCATED...
| +0.044649 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:47 ::
L42: ```
L43: 
L44: | Index | Position | Description |
L45: |-------|----------|-------------|
L46: | C0 | Methyl | −CH₃ group |
L47: | C1 | Ipso | Ring carbon attached to methyl |
L4
...CONTENT_TRUNCATED...
|
L61: |------|----------|-------------------|--------------------|--------------|
L62: | C0 | Methyl | +0.0239 | +0.0384 | +0.0312 |
L63: | C1 | Ipso | -0.0791 | +0.0948 | +0.0078 |

### E024 — Carbon-by-carbon Mulliken f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256=37f0035ddc344927
...CONTENT_TRUNCATED...
| +0.044649 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:47 ::
L42: ```
L43: 
L44: | Index | Position | Description |
L45: |-------|----------|-------------|
L46: | C0 | Methyl | −CH₃ group |
L47: | C1 | Ipso | Ring carbon attached to methyl |
L4
...CONTENT_TRUNCATED...
|
L61: |------|----------|-------------------|--------------------|--------------|
L62: | C0 | Methyl | +0.0239 | +0.0384 | +0.0312 |
L63: | C1 | Ipso | -0.0791 | +0.0948 | +0.0078 |

### E025 — Carbon-by-carbon Hirshfeld f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256=37f0035ddc34492
...CONTENT_TRUNCATED...
+0.044649 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:47 ::
L42: ```
L43: 
L44: | Index | Position | Description |
L45: |-------|----------|-------------|
L46: | C0 | Methyl | −CH₃ group |
L47: | C1 | Ipso | Ring carbon attached to methyl |
L
...CONTENT_TRUNCATED...
|
L61: |------|----------|-------------------|--------------------|--------------|
L62: | C0 | Methyl | +0.0239 | +0.0384 | +0.0312 |
L63: | C1 | Ipso | -0.0791 | +0.0948 | +0.0078 |

### E026 — Carbon-by-carbon Hirshfeld f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256=37f0035ddc34492
...CONTENT_TRUNCATED...
+0.044649 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:47 ::
L42: ```
L43: 
L44: | Index | Position | Description |
L45: |-------|----------|-------------|
L46: | C0 | Methyl | −CH₃ group |
L47: | C1 | Ipso | Ring carbon attached to methyl |
L
...CONTENT_TRUNCATED...
|
L61: |------|----------|-------------------|--------------------|--------------|
L62: | C0 | Methyl | +0.0239 | +0.0384 | +0.0312 |
L63: | C1 | Ipso | -0.0791 | +0.0948 | +0.0078 |

### E027 — Carbon-by-carbon Löwdin f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256=37f0035ddc344927
...CONTENT_TRUNCATED...
| +0.044649 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:47 ::
L42: ```
L43: 
L44: | Index | Position | Description |
L45: |-------|----------|-------------|
L46: | C0 | Methyl | −CH₃ group |
L47: | C1 | Ipso | Ring carbon attached to methyl |
L4
...CONTENT_TRUNCATED...
|
L61: |------|----------|-------------------|--------------------|--------------|
L62: | C0 | Methyl | +0.0239 | +0.0384 | +0.0312 |
L63: | C1 | Ipso | -0.0791 | +0.0948 | +0.0078 |

### E028 — Carbon-by-carbon Löwdin f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha256=37f0035ddc344927
...CONTENT_TRUNCATED...
| +0.044649 | +0.178189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:47 ::
L42: ```
L43: 
L44: | Index | Position | Description |
L45: |-------|----------|-------------|
L46: | C0 | Methyl | −CH₃ group |
L47: | C1 | Ipso | Ring carbon attached to methyl |
L4
...CONTENT_TRUNCATED...
|
L61: |------|----------|-------------------|--------------------|--------------|
L62: | C0 | Methyl | +0.0239 | +0.0384 | +0.0312 |
L63: | C1 | Ipso | -0.0791 | +0.0948 | +0.0078 |

### E029 — Reactive-site rankings and cross-scheme comparison of Mulliken, Hirshfeld, and Löwdin indices
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; output_sha
...CONTENT_TRUNCATED...
189
L28: Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:22 ::
L17: |---------|--------|--------------|-----------|-------------|
L18: | Neutral | 0 | 1 | 50 | Reference (N) |
L19: | Cation | +1 | 2 | 49 | N−1 electrons |
L20:
...CONTENT_TRUNCATED...
/
L35:             C3 -------- C2
L36:            /              \
L37:     H --- C4              C1 --- C0 --- H
L38:            \              /      |

### E030 — Fukui-index provenance, sign handling, atom mapping, and source-quantity identification
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_neutral/toluene_neutral.inp; output=toluene_neutral/toluene_neutral.out; o
...CONTENT_TRUNCATED...
Hirshfeld | C5 | -0.030308 | -0.162118 | +0.035653 | +0.131810 | +0.065961
L29: Hirshfeld | C6 | -0.041024 | -0.165303 | +0.034109 | +0.124279 | +0.075133
- [derived] job= toluene_fukui_report.md:22 ::
L17: |---------|--------|--------------|-----------|-------------|
L18: | Neutral | 0 | 1 | 50 | Reference (N) |
L19: | Cation | +1 | 2 | 49 | N−1 electro
...CONTENT_TRUNCATED...
/
L35:             C3 -------- C2
L36:            /              \
L37:     H --- C4              C1 --- C0 --- H
L38:            \              /      |

## Agent-delivered final report excerpt
No assistant report text was found.
