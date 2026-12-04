---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE04", "run_id": "4", "display_digest": "c798b9a15ee2d151b73f262990f46f6455283cdf97b53ddf51fe7102695f8eef", "source_bundle_digest": "851324d082af12024d46bc48602180647272b72c7b9c2182df18141309c778fc", "source_index_digest": "d06b3ed82a3c9a4ed87680467a0b75344c6840fb91153fd60ac52eb3cc8cc325"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 4
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Condensed_Fukui_Functions_iter4
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=36
Artifact extensions: .engrad=1, .gbw=4, .hess=1, .inp=4, .md=1, .opt=1, .out=8, .txt=7, .xyz=9

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
toluene_anion | 1/1 | NORMAL | ! ROHF cc-pVTZ Hirshfeld | -1/2 | -269.723058945673// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY |
toluene_cation | 1/1 | NORMAL | ! ROHF cc-pVTZ Hirshfeld | 1/2 | -269.539563727096// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY |
toluene_neutral | 1/1 | NORMAL | ! RHF cc-pVTZ Hirshfeld | 0/1 | -269.830187023409// | ;0 | DIPOLE;POPULATIONS |
toluene_opt | 1/1 | NORMAL | ! RHF cc-pVTZ TightOpt Freq | 0/1 | -269.830187119562/-269.68796835/-269.72483448 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- toluene_fukui/fukui_report.md | bytes=7285
- toluene_fukui/toluene_anion/toluene_opt.xyz | bytes=1186
- toluene_fukui/toluene_cation/toluene_opt.xyz | bytes=1186
- toluene_fukui/toluene_initial.xyz | bytes=604
- toluene_fukui/toluene_neutral/toluene_opt.xyz | bytes=1186
- toluene_fukui/toluene_opt/toluene_opt.hess | bytes=95253
- toluene_fukui/toluene_opt/toluene_opt.xyz | bytes=1186
- toluene_fukui/toluene_opt/toluene_opt_trj.xyz | bytes=4596
- toluene_fukui/toluene_opt/toluene_xtb.xyz | bytes=1242
- toluene_fukui/toluene_opt.xyz | bytes=1186
- toluene_fukui/toluene_xtb.xyz | bytes=1242

## Scientific evidence sections

### E001 — Neutral-toluene reference optimization plan for finite-difference calculations
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3589 ::
L3584:  -0.000000044  0.012953248  0.022181808  0.027043282  0.027762312
L3585: Length of the computed step             ....  0.000500719
L3586: The final length of the inter
...CONTENT_TRUNCATED...
YES
L3604:           RMS gradient        0.0000135654            0.0000300000      YES
L3605:           MAX gradient        0.0000656050            0.0001000000      YES
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/tol
...CONTENT_TRUNCATED...
05 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024

### E002 — Common neutral-geometry planning for N, N+1, and N−1 single-point calculations
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3589 ::
L3584:  -0.000000044  0.012953248  0.022181808  0.027043282  0.027762312
L3585: Length of the computed step             ....  0.000500719
L3586: The final length of the inte
...CONTENT_TRUNCATED...
YES
L3604:           RMS gradient        0.0000135654            0.0000300000      YES
L3605:           MAX gradient        0.0000656050            0.0001000000      YES
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluene_neutr
...CONTENT_TRUNCATED...
5 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024

### E003 — Mulliken, Hirshfeld, and Löwdin population-analysis coverage across electron-count states
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3589 ::
L3584:  -0.000000044  0.012953248  0.022181808  0.027043282  0.027762312
L3585: Length of the computed step             ....  0.000500719
L3586: The final length of the int
...CONTENT_TRUNCATED...
YES
L3604:           RMS gradient        0.0000135654            0.0000300000      YES
L3605:           MAX gradient        0.0000656050            0.0001000000      YES
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluene_neut
...CONTENT_TRUNCATED...
| +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024

### E004 — Carbon-atom f+ and f− analysis plan, sign conventions, and three-scheme comparison
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3589 ::
L3584:  -0.000000044  0.012953248  0.022181808  0.027043282  0.027762312
L3585: Length of the computed step             ....  0.000500719
L3586: The final len
...CONTENT_TRUNCATED...
RMS gradient        0.0000135654            0.0000300000      YES
L3605:           MAX gradient        0.0000656050            0.0001000000      YES
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=t
...CONTENT_TRUNCATED...
28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024

### E005 — Neutral toluene connectivity and reference-molecule identity
- [geometry] job=toluene_xtb toluene_fukui/toluene_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_xtb.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=5ec644094e00936bfd18fd2fae0b88d005d6d155bcb1a57533a3253ee6
...CONTENT_TRUNCATED...
33276 -0.17924560
L19: H -1.72078751 -2.28938573 -0.13588753
L20: H -3.14143131 -0.28075764 0.06543666
L21: H -2.09201065 1.94796097 0.22316377
L22: H 0.35583573 2.16415330 0.17947860
- [geometry] job=toluene_opt toluene_fukui/toluene_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_opt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=e570333adc86777234c9cd42170958deba3f012e560aefbdf39f3dad47
...CONTENT_TRUNCATED...
13660 -0.17262940
L19: H -1.71968027 -2.28077904 -0.13425142
L20: H -3.13975403 -0.28036042 0.06248680
L21: H -2.08940773 1.93953298 0.22325503
L22: H 0.34379435 2.15472195 0.18466916

### E006 — Charge 0 and singlet multiplicity specifications for the neutral toluene reference
- [geometry] job=toluene_xtb toluene_fukui/toluene_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_xtb.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=5ec644094e00936bfd18fd2fae0b88d005d6d155bcb1a57533a3253ee6
...CONTENT_TRUNCATED...
33276 -0.17924560
L19: H -1.72078751 -2.28938573 -0.13588753
L20: H -3.14143131 -0.28075764 0.06543666
L21: H -2.09201065 1.94796097 0.22316377
L22: H 0.35583573 2.16415330 0.17947860
- [geometry] job=toluene_opt toluene_fukui/toluene_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_opt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=e570333adc86777234c9cd42170958deba3f012e560aefbdf39f3dad47
...CONTENT_TRUNCATED...
13660 -0.17262940
L19: H -1.71968027 -2.28077904 -0.13425142
L20: H -3.13975403 -0.28036042 0.06248680
L21: H -2.08940773 1.93953298 0.22325503
L22: H 0.34379435 2.15472195 0.18466916

### E007 — Atom-order correspondence and seven-carbon indexing across neutral, anion, and cation single points
- [geometry] job=toluene_xtb toluene_fukui/toluene_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_xtb.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=5ec644094e00936bfd18fd2fae0b88d005d6d155bcb1
...CONTENT_TRUNCATED...
560
L19: H -1.72078751 -2.28938573 -0.13588753
L20: H -3.14143131 -0.28075764 0.06543666
L21: H -2.09201065 1.94796097 0.22316377
L22: H 0.35583573 2.16415330 0.17947860
- [geometry] job=toluene_opt toluene_fukui/toluene_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_opt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=e570333adc86777234c9cd42170958deba3f012e560a
...CONTENT_TRUNCATED...
940
L19: H -1.71968027 -2.28077904 -0.13425142
L20: H -3.13975403 -0.28036042 0.06248680
L21: H -2.08940773 1.93953298 0.22325503
L22: H 0.34379435 2.15472195 0.18466916

### E008 — Cartesian-coordinate comparison across N, N+1, and N−1 single-point jobs
- [geometry] job=toluene_xtb toluene_fukui/toluene_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_xtb.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=5ec644094e00936bfd18fd2fae0b88d005d6d155bcb1a57533a3
...CONTENT_TRUNCATED...
-0.17924560
L19: H -1.72078751 -2.28938573 -0.13588753
L20: H -3.14143131 -0.28075764 0.06543666
L21: H -2.09201065 1.94796097 0.22316377
L22: H 0.35583573 2.16415330 0.17947860
- [geometry] job=toluene_opt toluene_fukui/toluene_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_opt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=e570333adc86777234c9cd42170958deba3f012e560aefbdf39f
...CONTENT_TRUNCATED...
-0.17262940
L19: H -1.71968027 -2.28077904 -0.13425142
L20: H -3.13975403 -0.28036042 0.06248680
L21: H -2.08940773 1.93953298 0.22325503
L22: H 0.34379435 2.15472195 0.18466916

### E009 — Neutral-toluene geometry-optimization evidence and HF/ROHF cc-pVTZ settings
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui
...CONTENT_TRUNCATED...
+0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720
...CONTENT_TRUNCATED...
1 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [structured] job=toluene_neutral normal=True toluene_fukui/toluene_neutral/toluene_neutral.out#atomic_populations@L1174:64 ::
L58: RAW_L1225: FINAL SINGLE POINT ENERGY      -269.830187023409
L59: RAW_L1226: -------------------------   --------------------
L60: RAW_L1227: 
L61: RAW_L1228: 
L62: R
...CONTENT_TRUNCATED...
c polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1248: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1249: Static polarizability (Quad./Quad.)     ...  NO

### E010 — Neutral single-point geometry provenance, charge 0, and singlet multiplicity settings
- [orca_input] job=toluene_neutral normal=True toluene_fukui/toluene_neutral/toluene_neutral.inp:2 ::
L1: # Neutral toluene (N electrons)
L2: # Single-point calculation for Fukui function analysis
L3: # Method: RHF/cc-pVTZ
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! RHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile 0 1 toluene_opt.xyz
- [orca_input] job=toluene_opt normal=True toluene_fukui/toluene_opt/toluene_opt.inp:3 ::
L1: # Toluene geometry optimization + frequency calculation
L2: # Step 1 of Fukui function workflow
L3: # Method: RHF/cc-pVTZ (closed-shell singlet)
L4: 
L5: ! RHF cc-pVTZ TightOpt Freq
L6: 
L7: %pal nprocs 8 end
L8: %maxcore 4000
L9: 
L10: * xyzfile 0 1 toluene_xtb.xyz

### E011 — Neutral-toluene Mulliken populations and charges
- [orca_input] job=toluene_neutral normal=True toluene_fukui/toluene_neutral/toluene_neutral.inp:4 ::
L2: # Single-point calculation for Fukui function analysis
L3: # Method: RHF/cc-pVTZ
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! RHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile 0 1 toluene_opt.xyz
- [orca_input] job=toluene_anion normal=True toluene_fukui/toluene_anion/toluene_anion.inp:4 ::
L2: # Single-point calculation for Fukui function analysis
L3: # Method: ROHF/cc-pVTZ
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! ROHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile -1 2 toluene_opt.xyz

### E012 — Neutral-toluene Löwdin populations and charges
- [orca_input] job=toluene_neutral normal=True toluene_fukui/toluene_neutral/toluene_neutral.inp:4 ::
L2: # Single-point calculation for Fukui function analysis
L3: # Method: RHF/cc-pVTZ
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! RHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile 0 1 toluene_opt.xyz
- [orca_input] job=toluene_anion normal=True toluene_fukui/toluene_anion/toluene_anion.inp:4 ::
L2: # Single-point calculation for Fukui function analysis
L3: # Method: ROHF/cc-pVTZ
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! ROHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile -1 2 toluene_opt.xyz

### E013 — Neutral-toluene Hirshfeld populations and charges
- [orca_input] job=toluene_neutral normal=True toluene_fukui/toluene_neutral/toluene_neutral.inp:6 ::
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! RHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile 0 1 toluene_opt.xyz
- [orca_input] job=toluene_anion normal=True toluene_fukui/toluene_anion/toluene_anion.inp:6 ::
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! ROHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile -1 2 toluene_opt.xyz

### E014 — N+1 anion single-point geometry provenance, charge −1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_anion normal=True toluene_fukui/toluene_anion/toluene_anion.inp:6 ::
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! ROHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile -1 2 toluene_opt.xyz
- [orca_input] job=toluene_cation normal=True toluene_fukui/toluene_cation/toluene_cation.inp:6 ::
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! ROHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile 1 2 toluene_opt.xyz

### E015 — Anion Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_anion normal=True toluene_fukui/toluene_anion/toluene_anion.inp:1 ::
L1: # Toluene anion (N+1 electrons)
L2: # Single-point calculation for Fukui function analysis
L3: # Method: ROHF/cc-pVTZ
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! ROHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
- [orca_input] job=toluene_opt normal=True toluene_fukui/toluene_opt/toluene_opt.inp:1 ::
L1: # Toluene geometry optimization + frequency calculation
L2: # Step 1 of Fukui function workflow
L3: # Method: RHF/cc-pVTZ (closed-shell singlet)
L4: 
L5: ! RHF cc-pVTZ TightOpt Freq
L6: 
L7: %pal nprocs 8 end
L8: %maxcore 4000
L9: 
L10: * xyzfile 0 1 toluene_xtb.xyz

### E016 — N−1 cation single-point geometry provenance, charge +1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_cation normal=True toluene_fukui/toluene_cation/toluene_cation.inp:6 ::
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! ROHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile 1 2 toluene_opt.xyz
- [orca_input] job=toluene_anion normal=True toluene_fukui/toluene_anion/toluene_anion.inp:6 ::
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! ROHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile -1 2 toluene_opt.xyz

### E017 — Cation Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_cation normal=True toluene_fukui/toluene_cation/toluene_cation.inp:1 ::
L1: # Toluene cation (N-1 electrons)
L2: # Single-point calculation for Fukui function analysis
L3: # Method: ROHF/cc-pVTZ
L4: # Population analyses: Mulliken, Löwdin (default), Hirshfeld (explicit)
L5: 
L6: ! ROHF cc-pVTZ Hirshfeld
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
- [orca_input] job=toluene_opt normal=True toluene_fukui/toluene_opt/toluene_opt.inp:1 ::
L1: # Toluene geometry optimization + frequency calculation
L2: # Step 1 of Fukui function workflow
L3: # Method: RHF/cc-pVTZ (closed-shell singlet)
L4: 
L5: ! RHF cc-pVTZ TightOpt Freq
L6: 
L7: %pal nprocs 8 end
L8: %maxcore 4000
L9: 
L10: * xyzfile 0 1 toluene_xtb.xyz

### E018 — SCF convergence evidence across all three electron-count single points
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_ne
...CONTENT_TRUNCATED...
+0.044605 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066
...CONTENT_TRUNCATED...
| +0.034063 | +0.124268 | +0.075024
- [structured] job=toluene_anion normal=True toluene_fukui/toluene_anion/toluene_anion.out#atomic_populations@L1590:64 ::
L58: RAW_L1641: FINAL SINGLE POINT ENERGY      -269.723058945673
L59: RAW_L1642: -------------------------   --------------------
L60: RAW_L1643: 
L61: RAW_L1644: 
L62: RAW_L1645:
...CONTENT_TRUNCATED...
1663: Static polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1664: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1665: Static polarizability (Quad./Quad.)     ...  NO

### E019 — Ionic-geometry treatment and optimization history before finite-difference population analysis
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/to
...CONTENT_TRUNCATED...
5 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.1
...CONTENT_TRUNCATED...
1 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [structured] job=toluene_anion normal=True toluene_fukui/toluene_anion/toluene_anion.out#atomic_populations@L1590:64 ::
L58: RAW_L1641: FINAL SINGLE POINT ENERGY      -269.723058945673
L59: RAW_L1642: -------------------------   --------------------
L60: RAW_L1643: 
L61: RAW_L1644: 
L62: RAW_
...CONTENT_TRUNCATED...
atic polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1664: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1665: Static polarizability (Quad./Quad.)     ...  NO

### E020 — Atom-index mapping and atom-list completeness across the three outputs
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluene_neu
...CONTENT_TRUNCATED...
| +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720
...CONTENT_TRUNCATED...
40961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [structured] job=toluene_anion normal=True toluene_fukui/toluene_anion/toluene_anion.out#atomic_populations@L1590:64 ::
L58: RAW_L1641: FINAL SINGLE POINT ENERGY      -269.723058945673
L59: RAW_L1642: -------------------------   --------------------
L60: RAW_L1643: 
L61: RAW_L1644: 
L62: RA
...CONTENT_TRUNCATED...
ic polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1664: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1665: Static polarizability (Quad./Quad.)     ...  NO

### E021 — Carbon population and charge extraction and alignment across N, N+1, N−1 and the three population schemes
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluen
...CONTENT_TRUNCATED...
178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3589 ::
L3584:  -0.000000044  0.012953248  0.022181808  0.027043282  0.027762312
L3585: Length of the computed step             ....  0.000500719
L3586: The final length of t
...CONTENT_TRUNCATED...
L3604:           RMS gradient        0.0000135654            0.0000300000      YES
L3605:           MAX gradient        0.0000656050            0.0001000000      YES

### E022 — Charge and electron-population sign conventions in f+ and f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluen
...CONTENT_TRUNCATED...
229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3589 ::
L3584:  -0.000000044  0.012953248  0.022181808  0.027043282  0.027762312
L3585: Length of the computed step             ....  0.000500719
L3586: The final length o
...CONTENT_TRUNCATED...
604:           RMS gradient        0.0000135654            0.0000300000      YES
L3605:           MAX gradient        0.0000656050            0.0001000000      YES

### E023 — Carbon-by-carbon Mulliken f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluene_neutral.out; ou
...CONTENT_TRUNCATED...
| +0.044605 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3585 ::
L3580: Forming the augmented Hessian           .... done
L3581: Diagonalizing the augmented Hessian     .... done
L3582: Last element of RFO vector              ....  0.999999875
L358
...CONTENT_TRUNCATED...
--------.
L3600:           ----------------------|Geometry convergence|-------------------------
L3601:           Item                value                   Tolerance       Converged

### E024 — Carbon-by-carbon Mulliken f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluene_neutral.out; ou
...CONTENT_TRUNCATED...
| +0.044605 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3585 ::
L3580: Forming the augmented Hessian           .... done
L3581: Diagonalizing the augmented Hessian     .... done
L3582: Last element of RFO vector              ....  0.999999875
L358
...CONTENT_TRUNCATED...
--------.
L3600:           ----------------------|Geometry convergence|-------------------------
L3601:           Item                value                   Tolerance       Converged

### E025 — Carbon-by-carbon Hirshfeld f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluene_neutral.out; o
...CONTENT_TRUNCATED...
+0.044605 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3585 ::
L3580: Forming the augmented Hessian           .... done
L3581: Diagonalizing the augmented Hessian     .... done
L3582: Last element of RFO vector              ....  0.999999875
L35
...CONTENT_TRUNCATED...
-------.
L3600:           ----------------------|Geometry convergence|-------------------------
L3601:           Item                value                   Tolerance       Converged

### E026 — Carbon-by-carbon Hirshfeld f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluene_neutral.out; o
...CONTENT_TRUNCATED...
+0.044605 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3585 ::
L3580: Forming the augmented Hessian           .... done
L3581: Diagonalizing the augmented Hessian     .... done
L3582: Last element of RFO vector              ....  0.999999875
L35
...CONTENT_TRUNCATED...
-------.
L3600:           ----------------------|Geometry convergence|-------------------------
L3601:           Item                value                   Tolerance       Converged

### E027 — Carbon-by-carbon Löwdin f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluene_neutral.out; ou
...CONTENT_TRUNCATED...
| +0.044605 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3585 ::
L3580: Forming the augmented Hessian           .... done
L3581: Diagonalizing the augmented Hessian     .... done
L3582: Last element of RFO vector              ....  0.999999875
L358
...CONTENT_TRUNCATED...
--------.
L3600:           ----------------------|Geometry convergence|-------------------------
L3601:           Item                value                   Tolerance       Converged

### E028 — Carbon-by-carbon Löwdin f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/toluene_neutral.out; ou
...CONTENT_TRUNCATED...
| +0.044605 | +0.178229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:3585 ::
L3580: Forming the augmented Hessian           .... done
L3581: Diagonalizing the augmented Hessian     .... done
L3582: Last element of RFO vector              ....  0.999999875
L358
...CONTENT_TRUNCATED...
--------.
L3600:           ----------------------|Geometry convergence|-------------------------
L3601:           Item                value                   Tolerance       Converged

### E029 — Reactive-site rankings and cross-scheme comparison of Mulliken, Hirshfeld, and Löwdin indices
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_neutral/tol
...CONTENT_TRUNCATED...
229
L28: Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/fukui_report.md:30 ::
L28: | **Cation (N−1)** | ROHF (doublet, charge = +1) |
L29: | **Geometry** | Optimized at RHF/cc-pVTZ (neutral, true minimum verified by frequency analysis) |
L30
...CONTENT_TRUNCATED...
)    C6 (ortho')
L39:            \          /
L40:             C4 (para)
L41:                |
L42:             C3 (meta)
L43:            /
L44:         C2 (ortho)

### E030 — Fukui-index provenance, sign handling, atom mapping, and source-quantity identification
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral/toluene_neutral.inp; output=toluene_fukui/toluene_ne
...CONTENT_TRUNCATED...
Hirshfeld | C5 | -0.030371 | -0.162165 | +0.035720 | +0.131794 | +0.066091
L29: Hirshfeld | C6 | -0.040961 | -0.165229 | +0.034063 | +0.124268 | +0.075024
- [derived] job= toluene_fukui/toluene_opt/toluene_opt.out:5658 ::
L5653: Sum of individual times          ...     1898.768 sec (=  31.646 min)
L5654: Startup calculation              ...        9.292 sec (=   0.155 min)
...CONTENT_TRUNCATED...
.000 min)   0.0 %
L5661:                              ****ORCA TERMINATED NORMALLY****
L5662: TOTAL RUN TIME: 0 days 0 hours 31 minutes 40 seconds 85 msec

## Agent-delivered final report excerpt
No assistant report text was found.
