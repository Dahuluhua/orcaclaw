---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE04", "run_id": "1", "display_digest": "2d99ea97135145a4ecad33b40755fb552ddc55fb2289ef6a2d58e5b3aa454c97", "source_bundle_digest": "15ec1117d6d0c1399778fe2f82d15bae49bfc0dae78b3894396e96d5e51d632e", "source_index_digest": "f350583007df84a9ce406cd4b6a7d351987c082ee24b3b079d9376f577da2f73"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 1
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Condensed_Fukui_Functions_iter1
Indexed calculations=5; normal terminations=5; logical jobs=4; scientific artifacts=49
Artifact extensions: .engrad=2, .gbw=5, .hess=2, .inp=5, .md=1, .opt=2, .out=13, .txt=7, .xyz=12

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
toluene_anion_sp | 1/1 | NORMAL | ! ROHF cc-pVTZ Hirshfeld | -1/2 | -269.723056005482// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY |
toluene_cation_sp | 1/1 | NORMAL | ! ROHF cc-pVTZ Hirshfeld | 1/2 | -269.539560736152// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY |
toluene_neutral_opt | 2/2 | NORMAL | ! HF cc-pVTZ TightSCF Opt NumFreq | 0/1 | -269.830180503263/-269.68892071/-269.72363525 | -13.3;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
toluene_neutral_sp | 1/1 | NORMAL | ! HF cc-pVTZ Hirshfeld | 0/1 | -269.830186997369// | ;0 | DIPOLE;POPULATIONS |

## High-value scientific sidecars
- toluene_fukui/toluene_anion_sp/toluene_neutral_opt.xyz | bytes=1194
- toluene_fukui/toluene_cation_sp/toluene_neutral_opt.xyz | bytes=1194
- toluene_fukui/Toluene_Fukui_Report.md | bytes=8995
- toluene_fukui/toluene_initial.xyz | bytes=604
- toluene_fukui/toluene_neutral_opt/toluene_distorted.xyz | bytes=480
- toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.hess | bytes=95253
- toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.out
...CONTENT_TRUNCATED...
kui/toluene_neutral_opt/toluene_neutral_opt_trj.xyz | bytes=3870
- toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.hess | bytes=95253
- toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.xyz | bytes=1197
- toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2_trj.xyz | bytes=3885
- toluene_fukui/toluene_neutral_opt/toluene_xtb.xyz | bytes=1242
- toluene_fukui/toluene_neutral_sp/toluene_neutral_opt.xyz | bytes=1194
- toluene_fukui/toluene_xtb.xyz | bytes=1242

## Scientific evidence sections

### E001 — Neutral-toluene reference optimization plan for finite-difference calculations
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2887 ::
L2882:  -0.000000884  0.012083549  0.022392411  0.027638749  0.028173865
L2883: Length of the computed step             ....  0.002427439
L2884: The final length of the inter
...CONTENT_TRUNCATED...
0      NO
L2902:           RMS gradient        0.0000567824            0.0001000000      YES
L2903:           MAX gradient        0.0003270512            0.0003000000      NO
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/tol
...CONTENT_TRUNCATED...
05 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014

### E002 — Common neutral-geometry planning for N, N+1, and N−1 single-point calculations
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2887 ::
L2882:  -0.000000884  0.012083549  0.022392411  0.027638749  0.028173865
L2883: Length of the computed step             ....  0.002427439
L2884: The final length of the inte
...CONTENT_TRUNCATED...
NO
L2902:           RMS gradient        0.0000567824            0.0001000000      YES
L2903:           MAX gradient        0.0003270512            0.0003000000      NO
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_sp/tolu
...CONTENT_TRUNCATED...
5 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014

### E003 — Mulliken, Hirshfeld, and Löwdin population-analysis coverage across electron-count states
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2887 ::
L2882:  -0.000000884  0.012083549  0.022392411  0.027638749  0.028173865
L2883: Length of the computed step             ....  0.002427439
L2884: The final length of the int
...CONTENT_TRUNCATED...
NO
L2902:           RMS gradient        0.0000567824            0.0001000000      YES
L2903:           MAX gradient        0.0003270512            0.0003000000      NO
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_sp/tol
...CONTENT_TRUNCATED...
| +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014

### E004 — Carbon-atom f+ and f− analysis plan, sign conventions, and three-scheme comparison
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2887 ::
L2882:  -0.000000884  0.012083549  0.022392411  0.027638749  0.028173865
L2883: Length of the computed step             ....  0.002427439
L2884: The final len
...CONTENT_TRUNCATED...
RMS gradient        0.0000567824            0.0001000000      YES
L2903:           MAX gradient        0.0003270512            0.0003000000      NO
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=t
...CONTENT_TRUNCATED...
28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014

### E005 — Neutral toluene connectivity and reference-molecule identity
- [geometry] job=toluene_neutral_opt.out.v006 toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.out.v006.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=80ab7a2f222ce9d0397a6
...CONTENT_TRUNCATED...
06200 -0.17253300
L19: H -1.71978400 -2.28075100 -0.13422900
L20: H -3.13977000 -0.28035200 0.06236900
L21: H -2.08950500 1.93948400 0.22327100
L22: H 0.34390400 2.15465100 0.18475400
- [geometry] job=toluene_neutral_opt toluene_fukui/toluene_anion_sp/toluene_neutral_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_anion_sp/toluene_neutral_opt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=ff68a43bde15c3dd2846f801a36cefcc6
...CONTENT_TRUNCATED...
06218 -0.17253320
L19: H -1.71978402 -2.28075081 -0.13422890
L20: H -3.13976996 -0.28035220 0.06236919
L21: H -2.08950485 1.93948392 0.22327122
L22: H 0.34390362 2.15465106 0.18475360

### E006 — Charge 0 and singlet multiplicity specifications for the neutral toluene reference
- [geometry] job=toluene_neutral_opt.out.v006 toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.out.v006.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=80ab7a2f222ce9d0397a6
...CONTENT_TRUNCATED...
06200 -0.17253300
L19: H -1.71978400 -2.28075100 -0.13422900
L20: H -3.13977000 -0.28035200 0.06236900
L21: H -2.08950500 1.93948400 0.22327100
L22: H 0.34390400 2.15465100 0.18475400
- [geometry] job=toluene_neutral_opt toluene_fukui/toluene_anion_sp/toluene_neutral_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_anion_sp/toluene_neutral_opt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=ff68a43bde15c3dd2846f801a36cefcc6
...CONTENT_TRUNCATED...
06218 -0.17253320
L19: H -1.71978402 -2.28075081 -0.13422890
L20: H -3.13976996 -0.28035220 0.06236919
L21: H -2.08950485 1.93948392 0.22327122
L22: H 0.34390362 2.15465106 0.18475360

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
- [geometry] job=toluene_neutral_opt.out.v006 toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.out.v006.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=80ab7a2
...CONTENT_TRUNCATED...
300
L19: H -1.71978400 -2.28075100 -0.13422900
L20: H -3.13977000 -0.28035200 0.06236900
L21: H -2.08950500 1.93948400 0.22327100
L22: H 0.34390400 2.15465100 0.18475400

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
- [geometry] job=toluene_neutral_opt.out.v006 toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.out.v006.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=80ab7a2f222ce9d
...CONTENT_TRUNCATED...
-0.17253300
L19: H -1.71978400 -2.28075100 -0.13422900
L20: H -3.13977000 -0.28035200 0.06236900
L21: H -2.08950500 1.93948400 0.22327100
L22: H 0.34390400 2.15465100 0.18475400

### E009 — Neutral-toluene geometry-optimization evidence and HF/ROHF cc-pVTZ settings
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui
...CONTENT_TRUNCATED...
+0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730
...CONTENT_TRUNCATED...
5228 | +0.034053 | +0.124267 | +0.075014
- [structured] job=toluene_neutral_sp normal=True toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.out#atomic_populations@L1195:64 ::
L58: RAW_L1246: FINAL SINGLE POINT ENERGY      -269.830186997369
L59: RAW_L1247: -------------------------   --------------------
L60: RAW_L1248: 
L61: RAW_L1249: 
L62: R
...CONTENT_TRUNCATED...
c polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1269: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1270: Static polarizability (Quad./Quad.)     ...  NO

### E010 — Neutral single-point geometry provenance, charge 0, and singlet multiplicity settings
- [orca_input] job=toluene_neutral_sp normal=True toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp:3 ::
L1: # Toluene neutral (N electrons) single-point for Fukui function calculation
L2: # RHF/cc-pVTZ with Mulliken, Hirshfeld, and Loewdin population analyses
L3: # Note: Using RHF (not ROHF) because neutral toluene is closed-shell
L4: 
L5: ! HF cc-pVTZ Hirshfeld
L6: 
L7: %pal
L8:     nprocs 4
L9: end
L10: 
L11: %maxcore 4000
L12: 
- [orca_input] job=toluene_neutral_opt normal=True toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.inp:1 ::
L1: # Toluene neutral geometry optimization with frequency analysis
L2: # RHF/cc-pVTZ level of theory (auto-selected for closed-shell)
L3: 
L4: ! HF cc-pVTZ TightSCF Opt NumFreq
L5: 
L6: %pal
L7:     nprocs 4
L8: end
L9: 
L10: %maxcore 4000

### E011 — Neutral-toluene Mulliken populations and charges
- [orca_input] job=toluene_neutral_sp normal=True toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp:3 ::
L1: # Toluene neutral (N electrons) single-point for Fukui function calculation
L2: # RHF/cc-pVTZ with Mulliken, Hirshfeld, and Loewdin population analyses
L3: # Note: Using RHF (not ROHF) because neutral toluene is closed-shell
L4: 
L5: ! HF cc-pVTZ Hirshfeld
L6: 
L7: %pal
L8:     nprocs 4
L9: end
L10: 
L11: %maxcore 4000
L12: 
- [orca_input] job=toluene_neutral_opt normal=True toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.inp:1 ::
L1: # Toluene neutral geometry optimization with frequency analysis
L2: # RHF/cc-pVTZ level of theory (auto-selected for closed-shell)
L3: 
L4: ! HF cc-pVTZ TightSCF Opt NumFreq
L5: 
L6: %pal
L7:     nprocs 4
L8: end
L9: 
L10: %maxcore 4000

### E012 — Neutral-toluene Löwdin populations and charges
- [orca_input] job=toluene_neutral_sp normal=True toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp:3 ::
L1: # Toluene neutral (N electrons) single-point for Fukui function calculation
L2: # RHF/cc-pVTZ with Mulliken, Hirshfeld, and Loewdin population analyses
L3: # Note: Using RHF (not ROHF) because neutral toluene is closed-shell
L4: 
L5: ! HF cc-pVTZ Hirshfeld
L6: 
L7: %pal
L8:     nprocs 4
L9: end
L10: 
L11: %maxcore 4000
L12: 
- [orca_input] job=toluene_neutral_opt normal=True toluene_fukui/toluene_neutral_opt/toluene_neutral_opt.inp:1 ::
L1: # Toluene neutral geometry optimization with frequency analysis
L2: # RHF/cc-pVTZ level of theory (auto-selected for closed-shell)
L3: 
L4: ! HF cc-pVTZ TightSCF Opt NumFreq
L5: 
L6: %pal
L7:     nprocs 4
L8: end
L9: 
L10: %maxcore 4000

### E013 — Neutral-toluene Hirshfeld populations and charges
- [orca_input] job=toluene_neutral_opt normal=True toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.inp:5 ::
L3: # Purpose: Eliminate small imaginary frequency from methyl rotation
L4: 
L5: ! HF cc-pVTZ TightSCF Opt NumFreq
L6: 
L7: %pal
L8:     nprocs 4
L9: end
L10: 
L11: %maxcore 4000
L12: 
L13: * xyzfile 0 1 toluene_distorted.xyz
- [orca_input] job=toluene_neutral_sp normal=True toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp:3 ::
L1: # Toluene neutral (N electrons) single-point for Fukui function calculation
L2: # RHF/cc-pVTZ with Mulliken, Hirshfeld, and Loewdin population analyses
L3: # Note: Using RHF (not ROHF) because neutral toluene is closed-shell
L4: 
L5: ! HF cc-pVTZ Hirshfeld
L6: 
L7: %pal
L8:     nprocs 4
L9: end
L10: 
L11: %maxcore 4000
L12: 

### E014 — N+1 anion single-point geometry provenance, charge −1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_anion_sp normal=True toluene_fukui/toluene_anion_sp/toluene_anion_sp.inp:4 ::
L2: # ROHF/cc-pVTZ with Mulliken, Hirshfeld, and Loewdin population analyses
L3: 
L4: ! ROHF cc-pVTZ Hirshfeld
L5: 
L6: %pal
L7:     nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: %scf
L13:     HFTyp ROHF
L14: end
L15: 
L16: %output
L17:     Print[ P_Mulliken ] 1
L18:     Print[ P_AtCharges_M ] 1
- [orca_input] job=toluene_neutral_opt normal=True toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.inp:5 ::
L3: # Purpose: Eliminate small imaginary frequency from methyl rotation
L4: 
L5: ! HF cc-pVTZ TightSCF Opt NumFreq
L6: 
L7: %pal
L8:     nprocs 4
L9: end
L10: 
L11: %maxcore 4000
L12: 
L13: * xyzfile 0 1 toluene_distorted.xyz

### E015 — Anion Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_anion_sp normal=True toluene_fukui/toluene_anion_sp/toluene_anion_sp.inp:1 ::
L1: # Toluene anion (N+1 electrons) single-point for Fukui function calculation
L2: # ROHF/cc-pVTZ with Mulliken, Hirshfeld, and Loewdin population analyses
L3: 
L4: ! ROHF cc-pVTZ Hirshfeld
L5: 
L6: %pal
L7:     nprocs 4
L8: end
L9: 
L10: %maxcore 4000
- [orca_input] job=toluene_neutral_opt normal=True toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.inp:3 ::
L1: # Toluene neutral re-optimization from distorted geometry
L2: # RHF/cc-pVTZ with numerical frequencies
L3: # Purpose: Eliminate small imaginary frequency from methyl rotation
L4: 
L5: ! HF cc-pVTZ TightSCF Opt NumFreq
L6: 
L7: %pal
L8:     nprocs 4
L9: end
L10: 
L11: %maxcore 4000
L12: 

### E016 — N−1 cation single-point geometry provenance, charge +1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_cation_sp normal=True toluene_fukui/toluene_cation_sp/toluene_cation_sp.inp:4 ::
L2: # ROHF/cc-pVTZ with Mulliken, Hirshfeld, and Loewdin population analyses
L3: 
L4: ! ROHF cc-pVTZ Hirshfeld
L5: 
L6: %pal
L7:     nprocs 4
L8: end
L9: 
L10: %maxcore 4000
L11: 
L12: %scf
L13:     HFTyp ROHF
L14: end
L15: 
L16: %output
L17:     Print[ P_Mulliken ] 1
L18:     Print[ P_AtCharges_M ] 1
- [orca_input] job=toluene_neutral_opt normal=True toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.inp:5 ::
L3: # Purpose: Eliminate small imaginary frequency from methyl rotation
L4: 
L5: ! HF cc-pVTZ TightSCF Opt NumFreq
L6: 
L7: %pal
L8:     nprocs 4
L9: end
L10: 
L11: %maxcore 4000
L12: 
L13: * xyzfile 0 1 toluene_distorted.xyz

### E017 — Cation Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_cation_sp normal=True toluene_fukui/toluene_cation_sp/toluene_cation_sp.inp:1 ::
L1: # Toluene cation (N-1 electrons) single-point for Fukui function calculation
L2: # ROHF/cc-pVTZ with Mulliken, Hirshfeld, and Loewdin population analyses
L3: 
L4: ! ROHF cc-pVTZ Hirshfeld
L5: 
L6: %pal
L7:     nprocs 4
L8: end
L9: 
L10: %maxcore 4000
- [orca_input] job=toluene_neutral_opt normal=True toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.inp:3 ::
L1: # Toluene neutral re-optimization from distorted geometry
L2: # RHF/cc-pVTZ with numerical frequencies
L3: # Purpose: Eliminate small imaginary frequency from methyl rotation
L4: 
L5: ! HF cc-pVTZ TightSCF Opt NumFreq
L6: 
L7: %pal
L8:     nprocs 4
L9: end
L10: 
L11: %maxcore 4000
L12: 

### E018 — SCF convergence evidence across all three electron-count single points
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_ne
...CONTENT_TRUNCATED...
+0.044605 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066
...CONTENT_TRUNCATED...
53 | +0.124267 | +0.075014
- [structured] job=toluene_anion_sp normal=True toluene_fukui/toluene_anion_sp/toluene_anion_sp.out#atomic_populations@L1603:64 ::
L58: RAW_L1654: FINAL SINGLE POINT ENERGY      -269.723056005482
L59: RAW_L1655: -------------------------   --------------------
L60: RAW_L1656: 
L61: RAW_L1657: 
L62: RAW_L1658:
...CONTENT_TRUNCATED...
1676: Static polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1677: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1678: Static polarizability (Quad./Quad.)     ...  NO

### E019 — Ionic-geometry treatment and optimization history before finite-difference population analysis
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/to
...CONTENT_TRUNCATED...
5 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.1
...CONTENT_TRUNCATED...
5228 | +0.034053 | +0.124267 | +0.075014
- [structured] job=toluene_anion_sp normal=True toluene_fukui/toluene_anion_sp/toluene_anion_sp.out#atomic_populations@L1603:64 ::
L58: RAW_L1654: FINAL SINGLE POINT ENERGY      -269.723056005482
L59: RAW_L1655: -------------------------   --------------------
L60: RAW_L1656: 
L61: RAW_L1657: 
L62: RAW_
...CONTENT_TRUNCATED...
atic polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1677: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1678: Static polarizability (Quad./Quad.)     ...  NO

### E020 — Atom-index mapping and atom-list completeness across the three outputs
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_sp/to
...CONTENT_TRUNCATED...
| +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730
...CONTENT_TRUNCATED...
0.165228 | +0.034053 | +0.124267 | +0.075014
- [structured] job=toluene_anion_sp normal=True toluene_fukui/toluene_anion_sp/toluene_anion_sp.out#atomic_populations@L1603:64 ::
L58: RAW_L1654: FINAL SINGLE POINT ENERGY      -269.723056005482
L59: RAW_L1655: -------------------------   --------------------
L60: RAW_L1656: 
L61: RAW_L1657: 
L62: RA
...CONTENT_TRUNCATED...
ic polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1677: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1678: Static polarizability (Quad./Quad.)     ...  NO

### E021 — Carbon population and charge extraction and alignment across N, N+1, N−1 and the three population schemes
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_
...CONTENT_TRUNCATED...
178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2887 ::
L2882:  -0.000000884  0.012083549  0.022392411  0.027638749  0.028173865
L2883: Length of the computed step             ....  0.002427439
L2884: The final length of t
...CONTENT_TRUNCATED...
O
L2902:           RMS gradient        0.0000567824            0.0001000000      YES
L2903:           MAX gradient        0.0003270512            0.0003000000      NO

### E022 — Charge and electron-population sign conventions in f+ and f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluen
...CONTENT_TRUNCATED...
234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2887 ::
L2882:  -0.000000884  0.012083549  0.022392411  0.027638749  0.028173865
L2883: Length of the computed step             ....  0.002427439
L2884: The final length o
...CONTENT_TRUNCATED...
2902:           RMS gradient        0.0000567824            0.0001000000      YES
L2903:           MAX gradient        0.0003270512            0.0003000000      NO

### E023 — Carbon-by-carbon Mulliken f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_sp/toluene_neutra
...CONTENT_TRUNCATED...
| +0.044605 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2883 ::
L2878: Forming the augmented Hessian           .... done
L2879: Diagonalizing the augmented Hessian     .... done
L2880: Last element of RFO vector              ....  0.999997054
L288
...CONTENT_TRUNCATED...
--------.
L2898:           ----------------------|Geometry convergence|-------------------------
L2899:           Item                value                   Tolerance       Converged

### E024 — Carbon-by-carbon Mulliken f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_sp/toluene_neutra
...CONTENT_TRUNCATED...
| +0.044605 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2883 ::
L2878: Forming the augmented Hessian           .... done
L2879: Diagonalizing the augmented Hessian     .... done
L2880: Last element of RFO vector              ....  0.999997054
L288
...CONTENT_TRUNCATED...
--------.
L2898:           ----------------------|Geometry convergence|-------------------------
L2899:           Item                value                   Tolerance       Converged

### E025 — Carbon-by-carbon Hirshfeld f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_sp/toluene_neutr
...CONTENT_TRUNCATED...
+0.044605 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2883 ::
L2878: Forming the augmented Hessian           .... done
L2879: Diagonalizing the augmented Hessian     .... done
L2880: Last element of RFO vector              ....  0.999997054
L28
...CONTENT_TRUNCATED...
-------.
L2898:           ----------------------|Geometry convergence|-------------------------
L2899:           Item                value                   Tolerance       Converged

### E026 — Carbon-by-carbon Hirshfeld f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_sp/toluene_neutr
...CONTENT_TRUNCATED...
+0.044605 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2883 ::
L2878: Forming the augmented Hessian           .... done
L2879: Diagonalizing the augmented Hessian     .... done
L2880: Last element of RFO vector              ....  0.999997054
L28
...CONTENT_TRUNCATED...
-------.
L2898:           ----------------------|Geometry convergence|-------------------------
L2899:           Item                value                   Tolerance       Converged

### E027 — Carbon-by-carbon Löwdin f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_sp/toluene_neutra
...CONTENT_TRUNCATED...
| +0.044605 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2883 ::
L2878: Forming the augmented Hessian           .... done
L2879: Diagonalizing the augmented Hessian     .... done
L2880: Last element of RFO vector              ....  0.999997054
L288
...CONTENT_TRUNCATED...
--------.
L2898:           ----------------------|Geometry convergence|-------------------------
L2899:           Item                value                   Tolerance       Converged

### E028 — Carbon-by-carbon Löwdin f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutral_sp/toluene_neutra
...CONTENT_TRUNCATED...
| +0.044605 | +0.178234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:2883 ::
L2878: Forming the augmented Hessian           .... done
L2879: Diagonalizing the augmented Hessian     .... done
L2880: Last element of RFO vector              ....  0.999997054
L288
...CONTENT_TRUNCATED...
--------.
L2898:           ----------------------|Geometry convergence|-------------------------
L2899:           Item                value                   Tolerance       Converged

### E029 — Reactive-site rankings and cross-scheme comparison of Mulliken, Hirshfeld, and Löwdin indices
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/toluene_neutr
...CONTENT_TRUNCATED...
234
L28: Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:4921 ::
L4916: Startup calculation              ...       10.326 sec (=   0.172 min)   0.2 %
L4917: SCF iterations                   ...      289.070 sec (=   4.818 min)
...CONTENT_TRUNCATED...
c (= 105.445 min)  93.0 %
L4922:                              ****ORCA TERMINATED NORMALLY****
L4923: TOTAL RUN TIME: 0 days 1 hours 52 minutes 27 seconds 446 msec

### E030 — Fukui-index provenance, sign handling, atom mapping, and source-quantity identification
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_fukui/toluene_neutral_sp/toluene_neutral_sp.inp; output=toluene_fukui/tolu
...CONTENT_TRUNCATED...
Hirshfeld | C5 | -0.030371 | -0.162164 | +0.035730 | +0.131793 | +0.066101
L29: Hirshfeld | C6 | -0.040961 | -0.165228 | +0.034053 | +0.124267 | +0.075014
- [derived] job= toluene_fukui/toluene_neutral_opt/toluene_neutral_opt_v2.out:4921 ::
L4916: Startup calculation              ...       10.326 sec (=   0.172 min)   0.2 %
L4917: SCF iterations                   ...      289.070 sec (=   4.8
...CONTENT_TRUNCATED...
445 min)  93.0 %
L4922:                              ****ORCA TERMINATED NORMALLY****
L4923: TOTAL RUN TIME: 0 days 1 hours 52 minutes 27 seconds 446 msec

## Agent-delivered final report excerpt
No assistant report text was found.
