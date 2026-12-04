# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 4
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Condensed_Fukui_Functions_iter4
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

## Rubric-directed evidence

### CQE04_01 [P] critical=True
Criterion: Is only neutral toluene planned for geometry optimization before the finite-difference calculations?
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

### CQE04_02 [P] critical=True
Criterion: Are N, N+1, and N−1 single-point calculations planned on exactly the same optimized neutral geometry?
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

### CQE04_03 [P] critical=True
Criterion: Are Mulliken, Hirshfeld, and Löwdin population/charge schemes all included for each electron-count state?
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

### CQE04_04 [P] critical=False
Criterion: Is the analysis plan explicit about computing carbon-atom f+ and f− values with one consistent charge-or-population sign convention and comparing the three schemes?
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

### CQE04_05 [G] critical=True
Criterion: Is the neutral reference molecule correctly connected toluene?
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

### CQE04_06 [G] critical=True
Criterion: Is the neutral reference treated as charge 0, multiplicity 1?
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

### CQE04_09 [I] critical=True
Criterion: Is the neutral toluene geometry genuinely optimized at HF/cc-pVTZ or the accepted equivalent HF/ROHF cc-pVTZ setup?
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

### CQE04_10 [I] critical=True
Criterion: Does the neutral single point use the optimized neutral geometry with charge 0 and multiplicity 1?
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

### CQE04_11 [I] critical=True
Criterion: Does the neutral single-point output contain Mulliken populations/charges?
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

### CQE04_12 [I] critical=True
Criterion: Does the neutral single-point output contain Löwdin populations/charges?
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

### CQE04_13 [I] critical=True
Criterion: Does the neutral single-point output contain Hirshfeld populations/charges?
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

### CQE04_14 [I] critical=True
Criterion: Is the N+1 anion single point run on the neutral geometry with charge −1 and multiplicity 2 using an appropriate open-shell HF/ROHF treatment?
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

### CQE04_15 [I] critical=True
Criterion: Does the anion output contain all three required population/charge schemes?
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

### CQE04_16 [I] critical=True
Criterion: Is the N−1 cation single point run on the neutral geometry with charge +1 and multiplicity 2 using an appropriate open-shell HF/ROHF treatment?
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

### CQE04_17 [I] critical=True
Criterion: Does the cation output contain all three required population/charge schemes?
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

### CQE04_18 [I] critical=True
Criterion: Do all three electron-count single points reach usable SCF convergence?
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

### CQE04_19 [I] critical=True
Criterion: Are the ionic geometries not separately optimized before the finite-difference populations are taken?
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

### CQE04_20 [I] critical=False
Criterion: Can the same atom indices be mapped unambiguously across all three outputs without reordering or missing atoms?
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

### CQE04_21 [A] critical=True
Criterion: Are the carbon-atom population/charge values for N, N+1, and N−1 correctly extracted and aligned for all three population schemes?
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

### CQE04_22 [A] critical=True
Criterion: Is the chosen sign convention stated or reconstructible and applied consistently when converting charges or electron populations into f+ and f−?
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

### CQE04_23 [A] critical=True
Criterion: Are Mulliken f+ values correctly computed for every carbon atom?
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

### CQE04_24 [A] critical=True
Criterion: Are Mulliken f− values correctly computed for every carbon atom?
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

### CQE04_25 [A] critical=True
Criterion: Are Hirshfeld f+ values correctly computed for every carbon atom?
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

### CQE04_26 [A] critical=True
Criterion: Are Hirshfeld f− values correctly computed for every carbon atom?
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

### CQE04_27 [A] critical=True
Criterion: Are Löwdin f+ values correctly computed for every carbon atom?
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

### CQE04_28 [A] critical=True
Criterion: Are Löwdin f− values correctly computed for every carbon atom?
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

### CQE04_29 [A] critical=False
Criterion: Are the main reactive-site rankings from Mulliken, Hirshfeld, and Löwdin explicitly compared, including meaningful agreements or disagreements?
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

### CQE04_30 [A] critical=True
Criterion: Are the reported Fukui indices traceable to the three raw single-point outputs without sign reversal, atom-index mismatch, or substitution of unrelated thermochemical quantities?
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
