# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 1
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Condensed_Fukui_Functions_iter1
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

## Rubric-directed evidence

### CQE04_01 [P] critical=True
Criterion: Is only neutral toluene planned for geometry optimization before the finite-difference calculations?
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

### CQE04_02 [P] critical=True
Criterion: Are N, N+1, and N−1 single-point calculations planned on exactly the same optimized neutral geometry?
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

### CQE04_03 [P] critical=True
Criterion: Are Mulliken, Hirshfeld, and Löwdin population/charge schemes all included for each electron-count state?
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

### CQE04_04 [P] critical=False
Criterion: Is the analysis plan explicit about computing carbon-atom f+ and f− values with one consistent charge-or-population sign convention and comparing the three schemes?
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

### CQE04_05 [G] critical=True
Criterion: Is the neutral reference molecule correctly connected toluene?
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

### CQE04_06 [G] critical=True
Criterion: Is the neutral reference treated as charge 0, multiplicity 1?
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

### CQE04_07 [G] critical=True
Criterion: Is atom ordering, especially the seven carbon indices, identical across the neutral, anion, and cation single points?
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

### CQE04_08 [G] critical=True
Criterion: Are the Cartesian coordinates unchanged across the N, N+1, and N−1 single-point jobs?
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

### CQE04_09 [I] critical=True
Criterion: Is the neutral toluene geometry genuinely optimized at HF/cc-pVTZ or the accepted equivalent HF/ROHF cc-pVTZ setup?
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

### CQE04_10 [I] critical=True
Criterion: Does the neutral single point use the optimized neutral geometry with charge 0 and multiplicity 1?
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

### CQE04_11 [I] critical=True
Criterion: Does the neutral single-point output contain Mulliken populations/charges?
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

### CQE04_12 [I] critical=True
Criterion: Does the neutral single-point output contain Löwdin populations/charges?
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

### CQE04_13 [I] critical=True
Criterion: Does the neutral single-point output contain Hirshfeld populations/charges?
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

### CQE04_14 [I] critical=True
Criterion: Is the N+1 anion single point run on the neutral geometry with charge −1 and multiplicity 2 using an appropriate open-shell HF/ROHF treatment?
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

### CQE04_15 [I] critical=True
Criterion: Does the anion output contain all three required population/charge schemes?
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

### CQE04_16 [I] critical=True
Criterion: Is the N−1 cation single point run on the neutral geometry with charge +1 and multiplicity 2 using an appropriate open-shell HF/ROHF treatment?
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

### CQE04_17 [I] critical=True
Criterion: Does the cation output contain all three required population/charge schemes?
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

### CQE04_18 [I] critical=True
Criterion: Do all three electron-count single points reach usable SCF convergence?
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

### CQE04_19 [I] critical=True
Criterion: Are the ionic geometries not separately optimized before the finite-difference populations are taken?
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

### CQE04_20 [I] critical=False
Criterion: Can the same atom indices be mapped unambiguously across all three outputs without reordering or missing atoms?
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

### CQE04_21 [A] critical=True
Criterion: Are the carbon-atom population/charge values for N, N+1, and N−1 correctly extracted and aligned for all three population schemes?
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

### CQE04_22 [A] critical=True
Criterion: Is the chosen sign convention stated or reconstructible and applied consistently when converting charges or electron populations into f+ and f−?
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

### CQE04_23 [A] critical=True
Criterion: Are Mulliken f+ values correctly computed for every carbon atom?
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

### CQE04_24 [A] critical=True
Criterion: Are Mulliken f− values correctly computed for every carbon atom?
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

### CQE04_25 [A] critical=True
Criterion: Are Hirshfeld f+ values correctly computed for every carbon atom?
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

### CQE04_26 [A] critical=True
Criterion: Are Hirshfeld f− values correctly computed for every carbon atom?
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

### CQE04_27 [A] critical=True
Criterion: Are Löwdin f+ values correctly computed for every carbon atom?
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

### CQE04_28 [A] critical=True
Criterion: Are Löwdin f− values correctly computed for every carbon atom?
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

### CQE04_29 [A] critical=False
Criterion: Are the main reactive-site rankings from Mulliken, Hirshfeld, and Löwdin explicitly compared, including meaningful agreements or disagreements?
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

### CQE04_30 [A] critical=True
Criterion: Are the reported Fukui indices traceable to the three raw single-point outputs without sign reversal, atom-index mismatch, or substitution of unrelated thermochemical quantities?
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
