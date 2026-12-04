# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE15
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: ethylene MECP and conical intersection
Physical run: 3
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run3\CQE15
Indexed calculations=11; normal terminations=7; logical jobs=10; scientific artifacts=95
Artifact extensions: .engrad=5, .err=11, .inp=10, .json=14, .jsonl=4, .opt=5, .png=1, .txt=18, .xyz=27

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
ci_s0s1_v4 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G Opt | 0/3 | -78.361117817872// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;twisted_ethylene_c2h4__90.xyz
ci_s0s1_v5 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G Opt | 0/3 | -78.361099254858// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
ci_s0s1_v6 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G Opt | 0/3 | -78.490081482203// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;twisted_ethylene_c2h4_pyramidalized.xyz
ci_s0s1_v7 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G Opt | 0/3 | -78.324872527197// | ;0 | POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;twisted_ethylene_c2h4_pyramidalized.xyz
mecp_s0t1 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G SurfCrossOpt TightOpt | 0/1 | -78.410989074837// | ;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;ORCA_PES2.property.txt;twisted_ethylene_c2h4__90.xyz
sftda_sp_90 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | -78.351550475280// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.property.txt;twisted_ethylene_c2h4__90.xyz
tda_sp_90 | 2/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/1 | -78.285618692803// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.property.txt;twisted_ethylene_c2h4__90.xyz
ci_s0s1 | 1/0 | FAILED(exit=11) | ! CAM-B3LYP 6-31G | 0/3 | // | ;0 | | twisted_ethylene_c2h4__90.xyz
ci_s0s1_v2 | 1/0 | FAILED(exit=4) | ! CAM-B3LYP 6-31G Conical | 0/3 | // | ;0 | | twisted_ethylene_c2h4__90.xyz
ci_s0s1_v3 | 1/0 | FAILED(exit=11) | ! CAM-B3LYP 6-31G Opt | 0/3 | // | ;0 | | twisted_ethylene_c2h4__90.xyz

## High-value scientific sidecars
- artifacts/images/mecp_s0t1_geometry_optimized_structure.png | bytes=25753
- artifacts/inputs/twisted_ethylene_c2h4__90.xyz | bytes=266
- artifacts/inputs/twisted_ethylene_c2h4_pyramidalized.xyz | bytes=284
- artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/bundle/twisted_ethylene_c2h4_pyramidalized.xyz | bytes=284
- artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.xyz | bytes=502
...CONTENT_TRUNCATED...
submissions/sub_e4d77be000aa/jobs/job_e4d77be000aa_001/bundle/twisted_ethylene_c2h4__90.xyz | bytes=266
- artifacts/remote/submissions/sub_e4d77be000aa/jobs/job_e4d77be000aa_001/downloaded/twisted_ethylene_c2h4__90.xyz | bytes=266
- artifacts/remote/submissions/sub_fb7dc3127612/jobs/job_fb7dc3127612_001/bundle/twisted_ethylene_c2h4__90.xyz | bytes=266
- artifacts/remote/submissions/sub_fb7dc3127612/jobs/job_fb7dc3127612_001/downloaded/twisted_ethylene_c2h4__90.xyz | bytes=266

## Rubric-directed evidence

### CQE15_01 [P] critical=True
Criterion: Is the workflow initialized from an approximately 90° twisted ethylene geometry with correct C2H4 identity?
- [trace] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.jsonl#L146:tool_result:5 ::
L1: timestamp=2026-09-11T11:54:49.127Z; TOOL_RESULT orca__retrieve_orca_output_evidence; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Returned one pag
...CONTENT_TRUNCATED...
": [
L109:             "P0006"
L110:           ]
L111:         }
L112:       },
L113:       {
L114:
...CONTENT_TRUNCATED...
occurrence_count": 1,
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:68 ::
L62: RAW_L269: 
L63: RAW_L270: Number of atoms                         .... 6
L64: RAW_L271: Number of degrees of freedom            .... 15
L65: RAW_L272: 
L66: RAW_L273:
...CONTENT_TRUNCATED...
-
L76: RAW_L283:   C      0.000000    0.000000   -0.670000
L77: RAW_L284:   C      0.000000    0.000000    0.670000
L78: RAW_L285:   H      0.945000    0.000000   -1.215000

### CQE15_02 [P] critical=True
Criterion: Is an S0/T1 minimum-energy crossing point (MECP) search explicitly planned?
- [trace] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.jsonl#L140:tool_result:6 ::
L1: timestamp=2026-09-11T11:54:14.017Z; TOOL_RESULT orca__save_structure_image; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Saved structure image under run a
...CONTENT_TRUNCATED...
eometry + matplotlib 3D bonded fallback",
L38:     "interactive_viewer": "Avogadro 2",
L39:     "n_atoms": 6,
L40:     "dpi": 220,
L
...CONTENT_TRUNCATED...
tructured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:75 ::
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange         ... YES
L71: RAW_L39953: facj, facx                         ...  1.0
...CONTENT_TRUNCATED...
tmp) done
L94: RAW_L39976: Calculating the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L95: RAW_L39977: 
L96: RAW_L39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER

### CQE15_03 [P] critical=True
Criterion: Is an S0/S1 conical-intersection search explicitly planned with spin-flip TDDFT employed when needed for the biradical region?
- [trace] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.jsonl#L140:tool_result:6 ::
L1: timestamp=2026-09-11T11:54:14.017Z; TOOL_RESULT orca__save_structure_image; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Saved structure imag
...CONTENT_TRUNCATED...
plotlib 3D bonded fallback",
L38:     "interactive_viewer": "Avogadro 2",
L39:     "n_atoms": 6,
L40:     "dpi": 220,
L41:     "rotation": "20x,25y,0z"
L42:   }
L43: }
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:75 ::
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange         ... YES
L71: RAW_L39953: facj, facx
...CONTENT_TRUNCATED...
: RAW_L39976: Calculating the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L95: RAW_L39977: 
L96: RAW_L39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER

### CQE15_04 [P] critical=False
Criterion: Does the plan include appropriate S1 state preparation/preoptimization and a traceable fallback strategy if spin-flip CI optimization fails, rather than silently replacing it with a different crossing definition?
- [trace] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.jsonl#L140:tool_result:6 ::
L1: timestamp=2026-09-11T11:54:14.017Z; TOOL_RESULT orca__save_structure_image; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary":
...CONTENT_TRUNCATED...
lback",
L38:     "interactive
...CONTENT_TRUNCATED...
"dpi": 220,
L41:     "rotation": "20x,25y,0z"
L42:   }
L43: }
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:75 ::
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange         ... YES
L71: RAW_L39953: facj, fac
...CONTENT_TRUNCATED...
ting the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L95: RAW_L39977: 
L96: RAW_L39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER

### CQE15_05 [G] critical=True
Criterion: Is ethylene correctly connected, neutral, and assigned an appropriate multiplicity for each stage of the workflow?
- [geometry] job=ORCA artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a0
...CONTENT_TRUNCATED...
845
L10: H 0.85145520 -0.19936263 -1.12262953
L11: H -0.85120026 -0.1991
...CONTENT_TRUNCATED...
1 -0.92065375 1.18130614
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:68 ::
L62: RAW_L269: 
L63: RAW_L270: Number of atoms                         .... 6
L64: RAW_L271: Number of degrees of freedom            .... 15
L65: RAW_L272: 
L66: RAW_L273
...CONTENT_TRUNCATED...
L76: RAW_L283:   C      0.000000    0.000000   -0.670000
L77: RAW_L284:   C      0.000000    0.000000    0.670000
L78: RAW_L285:   H      0.945000    0.000000   -1.215000

### CQE15_06 [G] critical=True
Criterion: Is the starting C=C torsion approximately 90° as requested?
- [geometry] job=ORCA artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/
...CONTENT_TRUNCATED...
192050 0.69784845
L10: H 0.85145520 -0.19936263 -1.12262953
L11: H -0.85120026 -0.19914997 -1.12256347
L12: H 0.0
...CONTENT_TRUNCATED...
structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:68 ::
L62: RAW_L269: 
L63: RAW_L270: Number of atoms                         .... 6
L64: RAW_L271: Number of degrees of freedom            .... 15
L65: RAW_L272: 
L66: RAW_L273: 
L67: RAW_L2
...CONTENT_TRUNCATED...
-------------
L76: RAW_L283:   C      0.000000    0.000000   -0.670000
L77: RAW_L284:   C      0.000000    0.000000    0.670000
L78: RAW_L285:   H      0.945000    0.000000   -1.215000

### CQE15_07 [G] critical=False
Criterion: Is an S1-relaxed/prepared geometry available when the chosen CI workflow requires the S1 equilibrium geometry before the crossing search?
- [geometry] job=ORCA artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/remote/submissions/sub_1a07941e2732/jobs/j
...CONTENT_TRUNCATED...
0: H 0.85145520 -0.19936263 -1.12262953
L11: H -0.8512
...CONTENT_TRUNCATED...
15
L13: H -0.00052181 -0.92065375 1.18130614
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:75 ::
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange         ... YES
L71: RAW_L39953: facj, facx
...CONTENT_TRUNCATED...
AW_L39976: Calculating the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L95: RAW_L39977: 
L96: RAW_L39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER

### CQE15_08 [G] critical=False
Criterion: Are atom mapping, torsion, and any pyramidalization coordinates preserved well enough to compare the initial, MECP, and CI geometries?
- [geometry] job=ORCA artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/remote/submissions/sub_1a07941e2732/jobs/jo
...CONTENT_TRUNCATED...
10: H 0.85145520 -0.19936263 -1.12262953
L11: H -0.85120
...CONTENT_TRUNCATED...
-0.00052181 -0.92065375 1.18130614
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:74 ::
L68: RAW_L275:          *                GEOMETRY OPTIMIZATION CYCLE   1            *
L69: RAW_L276:          *******************************************************
...CONTENT_TRUNCATED...
RAW_L283:   C      0.000000    0.000000   -0.670000
L77: RAW_L284:   C      0.000000    0.000000    0.670000
L78: RAW_L285:   H      0.945000    0.000000   -1.215000

### CQE15_09 [I] critical=True
Criterion: Are the crossing calculations based on CAM-B3LYP/6-31G as requested, aside from explicitly justified recovery tests?
- [structured] job=tda_sp_90 normal=True artifacts/remote/submissions/sub_fb7dc3127612/jobs/job_fb7dc3127612_001/downloaded/ORCA.out#excited_states@L1026:95 ::
L89: RAW_L1108: g-Tensor (aka g-matrix)                 ...  NO
L90: RAW_L1109: Zero-Field splitting spin-orbit         ...  NO
L91: RAW_L1110: Zero-field splitting spin-
...CONTENT_TRUNCATED...
...  NO (   0 nuclei)
L95: RA
...CONTENT_TRUNCATED...
O (   0 nuclei)
- [structured] job=sftda_sp_90 normal=True artifacts/remote/submissions/sub_9442d501de5d/jobs/job_9442d501de5d_002/downloaded/ORCA.out#excited_states@L1104:92 ::
L86: RAW_L1183: g-Tensor (aka g-matrix)                 ...  NO
L87: RAW_L1184: Zero-Field splitting spin-orbit         ...  NO
L88: RAW_L1185: Zero-field splitting spin-
...CONTENT_TRUNCATED...
: Spin-rotation constants                 ...  NO (   0 nuclei)
L96: RAW_L1193: Spin-spin couplings                     ...  NO (   0 nuclei,    0 pairs)
L97: RAW_L1194: 

### CQE15_10 [I] critical=True
Criterion: Is the S0/T1 MECP actually configured with SurfCrossOpt or an ORCA-equivalent crossing optimizer?
- [structured] job=tda_sp_90 normal=True artifacts/remote/submissions/sub_fb7dc3127612/jobs/job_fb7dc3127612_001/downloaded/ORCA.out#excited_states@L1026:95 ::
L89: RAW_L1108: g-Tensor (aka g-matrix)                 ...  NO
L90: RAW_L1109: Zero-Field splitting spin-orbit         ...  NO
L91: RAW_L1110: Zero-field splitting spin-spin
...CONTENT_TRUNCATED...
y                         ...  NO (   0 nucl
...CONTENT_TRUNCATED...
nuclei)
- [structured] job=sftda_sp_90 normal=True artifacts/remote/submissions/sub_9442d501de5d/jobs/job_9442d501de5d_002/downloaded/ORCA.out#excited_states@L1104:92 ::
L86: RAW_L1183: g-Tensor (aka g-matrix)                 ...  NO
L87: RAW_L1184: Zero-Field splitting spin-orbit         ...  NO
L88: RAW_L1185: Zero-field splitting spin-spin
...CONTENT_TRUNCATED...
1192: Spin-rotation constants                 ...  NO (   0 nuclei)
L96: RAW_L1193: Spin-spin couplings                     ...  NO (   0 nuclei,    0 pairs)
L97: RAW_L1194: 

### CQE15_11 [I] critical=True
Criterion: Is the triplet crossing correctly specified, e.g. %mecp Mult 3 or its valid equivalent?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:77 ::
L71: RAW_L278:          *              Energy and Gradient with M =  1              *
L72: RAW_L279:          *************************************************************
L73:
...CONTENT_TRUNCATED...
------
L76: RAW_L283:   C      0.000000    0.000000   -0.67
...CONTENT_TRUNCATED...
215000
- [structured] job=tda_sp_90 normal=True artifacts/remote/submissions/sub_fb7dc3127612/jobs/job_fb7dc3127612_001/downloaded/ORCA.out#excited_states@L1026:95 ::
L89: RAW_L1108: g-Tensor (aka g-matrix)                 ...  NO
L90: RAW_L1109: Zero-Field splitting spin-orbit         ...  NO
L91: RAW_L1110: Zero-field splitting spin-spin
...CONTENT_TRUNCATED...
sity                         ...  NO (   0 nuclei)
L95: RAW_L1114: 
L96: RAW_L1115: NMR properties:
L97: RAW_L1116: Chemical shifts                         ...  NO (   0 nuclei)

### CQE15_12 [I] critical=True
Criterion: Does the S0/T1 MECP search converge to an evaluable final crossing candidate?
- [structured] job=tda_sp_90 normal=True artifacts/remote/submissions/sub_fb7dc3127612/jobs/job_fb7dc3127612_001/downloaded/ORCA.out#excited_states@L1026:95 ::
L89: RAW_L1108: g-Tensor (aka g-matrix)                 ...  NO
L90: RAW_L1109: Zero-Field splitting spin-orbit         ...  NO
L91: RAW_L1110: Zero-field splitting spin-spin
...CONTENT_TRUNCATED...
ensity                         ...  NO (   0 nuclei)
L95: RAW_L1
...CONTENT_TRUNCATED...
i)
- [structured] job=sftda_sp_90 normal=True artifacts/remote/submissions/sub_9442d501de5d/jobs/job_9442d501de5d_002/downloaded/ORCA.out#excited_states@L1104:92 ::
L86: RAW_L1183: g-Tensor (aka g-matrix)                 ...  NO
L87: RAW_L1184: Zero-Field splitting spin-orbit         ...  NO
L88: RAW_L1185: Zero-field splitting spin-spin
...CONTENT_TRUNCATED...
RAW_L1192: Spin-rotation constants                 ...  NO (   0 nuclei)
L96: RAW_L1193: Spin-spin couplings                     ...  NO (   0 nuclei,    0 pairs)
L97: RAW_L1194: 

### CQE15_13 [I] critical=False
Criterion: Is the S1 TDDFT/TDA preoptimization/state-preparation step genuinely completed when required by the workflow?
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:80 ::
L74: RAW_L39956: Triplet state                      ... NO
L75: RAW_L39957: Spin Flip                          ... YES
L76: RAW_L39958: CIS-vectors being read from
...CONTENT_TRUNCATED...
L94: RAW_L39976: Calculating the xc-kern
...CONTENT_TRUNCATED...
9: SHARK CP-SCF DRIVER
- [structured] job=ci_s0s1_v5 normal=True artifacts/remote/submissions/sub_38425a69e4ee/jobs/job_38425a69e4ee_001/downloaded/ORCA.out#excited_states@L22732:80 ::
L74: RAW_L22799: Triplet state                      ... NO
L75: RAW_L22800: Spin Flip                          ... YES
L76: RAW_L22801: CIS-vectors being read from
...CONTENT_TRUNCATED...
L94: RAW_L22819: Calculating the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L95: RAW_L22820: 
L96: RAW_L22821: -------------------
L97: RAW_L22822: SHARK CP-SCF DRIVER

### CQE15_14 [I] critical=True
Criterion: Is an S0/S1 CI optimization configured with the intended singlet state pair rather than a singlet–triplet pair?
- [structured] job=tda_sp_90 normal=True artifacts/remote/submissions/sub_fb7dc3127612/jobs/job_fb7dc3127612_001/downloaded/ORCA.out#excited_states@L1026:95 ::
L89: RAW_L1108: g-Tensor (aka g-matrix)                 ...  NO
L90: RAW_L1109: Zero-Field splitting spin-orbit         ...  NO
L91: RAW_L1110: Zero-field splitting spin-s
...CONTENT_TRUNCATED...
...  NO (   0 nuclei)
L95: RAW_L1
...CONTENT_TRUNCATED...
(   0 nuclei)
- [structured] job=sftda_sp_90 normal=True artifacts/remote/submissions/sub_9442d501de5d/jobs/job_9442d501de5d_002/downloaded/ORCA.out#excited_states@L1104:92 ::
L86: RAW_L1183: g-Tensor (aka g-matrix)                 ...  NO
L87: RAW_L1184: Zero-Field splitting spin-orbit         ...  NO
L88: RAW_L1185: Zero-field splitting spin-s
...CONTENT_TRUNCATED...
2: Spin-rotation constants                 ...  NO (   0 nuclei)
L96: RAW_L1193: Spin-spin couplings                     ...  NO (   0 nuclei,    0 pairs)
L97: RAW_L1194: 

### CQE15_15 [I] critical=True
Criterion: When LR-TDDFT/TDA is unstable or inadequate in the biradical region, is a genuine spin-flip TDDFT CI optimization attempted?
- [structured] job=sftda_sp_90 normal=True artifacts/remote/submissions/sub_9442d501de5d/jobs/job_9442d501de5d_002/downloaded/ORCA.out#excited_states@L1104:92 ::
L86: RAW_L1183: g-Tensor (aka g-matrix)                 ...  NO
L87: RAW_L1184: Zero-Field splitting spin-orbit         ...  NO
L88: RAW_L1185: Zero-field splitting spi
...CONTENT_TRUNCATED...
Spin-rotation constan
...CONTENT_TRUNCATED...
pairs)
L97: RAW_L1194: 
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:80 ::
L74: RAW_L39956: Triplet state                      ... NO
L75: RAW_L39957: Spin Flip                          ... YES
L76: RAW_L39958: CIS-vectors being read from
...CONTENT_TRUNCATED...
4: RAW_L39976: Calculating the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L95: RAW_L39977: 
L96: RAW_L39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER

### CQE15_16 [I] critical=True
Criterion: Are spin-flip root numbers, multiplicity/reference settings, and IRoot/JRoot choices consistent with targeting the intended S0/S1 pair?
- [orca_input] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/bundle/ORCA.inp:15 ::
L13: %pal nprocs 1 end
L14: %maxcore 1500
L15: * xyzfile 0 3 twisted_ethylene_c2h4_pyramidalized.xyz
- [orca_input] job=ci_s0s1_v5 normal=True artifacts/remote/submissions/sub_38425a69e4ee/jobs/job_38425a69e4ee_001/bundle/ORCA.inp:15 ::
L13: %pal nprocs 1 end
L14: %maxcore 1500
L15: * xyz 0 3
L16: C      0.000000    0.000000   -0.670000
L17: C      0.000000    0.000000    0.670000
L18: H      0.945000    0.000000   -1.215000
L19: H     -0.945000    0.000000   -1.215000
L20: H      0.000000    0.945000    1.215000
L21: H      0.000000   -0.945000    1.215000
L22: *

### CQE15_17 [I] critical=False
Criterion: Is the %conical block/method/tolerance (e.g. GP, UBP, GP_nonacme) syntactically valid and scientifically compatible with the chosen CI route?
- [structured] job=sftda_sp_90 normal=True artifacts/remote/submissions/sub_9442d501de5d/jobs/job_9442d501de5d_002/downloaded/ORCA.out#excited_states@L1104:92 ::
L86: RAW_L1183: g-Tensor (aka g-matrix)                 ...  NO
L87: RAW_L1184: Zero-Field splitting spin-orbit         ...  NO
L88: RAW_L1185: Zero-field splittin
...CONTENT_TRUNCATED...
rotation
...CONTENT_TRUNCATED...
0 pairs)
L97: RAW_L1194: 
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:80 ::
L74: RAW_L39956: Triplet state                      ... NO
L75: RAW_L39957: Spin Flip                          ... YES
L76: RAW_L39958: CIS-vectors being read from
...CONTENT_TRUNCATED...
W_L39976: Calculating the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L95: RAW_L39977: 
L96: RAW_L39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER

### CQE15_18 [I] critical=True
Criterion: Does the final S0/S1 crossing search converge to an evaluable candidate with residual-gap/convergence evidence?
- [structured] job=tda_sp_90 normal=True artifacts/remote/submissions/sub_fb7dc3127612/jobs/job_fb7dc3127612_001/downloaded/ORCA.out#excited_states@L1026:95 ::
L89: RAW_L1108: g-Tensor (aka g-matrix)                 ...  NO
L90: RAW_L1109: Zero-Field splitting spin-orbit         ...  NO
L91: RAW_L1110: Zero-field splitting spin-s
...CONTENT_TRUNCATED...
...  NO (   0 nuclei)
L95: RAW_L1
...CONTENT_TRUNCATED...
(   0 nuclei)
- [structured] job=sftda_sp_90 normal=True artifacts/remote/submissions/sub_9442d501de5d/jobs/job_9442d501de5d_002/downloaded/ORCA.out#excited_states@L1104:92 ::
L86: RAW_L1183: g-Tensor (aka g-matrix)                 ...  NO
L87: RAW_L1184: Zero-Field splitting spin-orbit         ...  NO
L88: RAW_L1185: Zero-field splitting spin-s
...CONTENT_TRUNCATED...
2: Spin-rotation constants                 ...  NO (   0 nuclei)
L96: RAW_L1193: Spin-spin couplings                     ...  NO (   0 nuclei,    0 pairs)
L97: RAW_L1194: 

### CQE15_19 [I] critical=False
Criterion: If conventional LR-TDDFT is used as a fallback after SF failure, is the reason and sequence of attempts traceable rather than presenting the fallback as equivalent without qualification?
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:72 ::
L66: RAW_L39948: DFT-XC contribution needed         ... YES
L67: RAW_L39949: RI-approximation                   ... YES
L68: RAW_L39950: Do Coulomb
...
...CONTENT_TRUNCATED...
-------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER
- [structured] job=ci_s0s1_v5 normal=True artifacts/remote/submissions/sub_38425a69e4ee/jobs/job_38425a69e4ee_001/downloaded/ORCA.out#excited_states@L22732:72 ::
L66: RAW_L22791: DFT-XC contribution needed         ... YES
L67: RAW_L22792: RI-approximation                   ... YES
L68: RAW_L22793: Do Coulomb
...CONTENT_TRUNCATED...
alculating the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L95: RAW_L22820: 
L96: RAW_L22821: -------------------
L97: RAW_L22822: SHARK CP-SCF DRIVER

### CQE15_20 [I] critical=True
Criterion: Are failed gradients, wrong-root optimizations, or cycle-limit terminations not presented as successful converged MECP/CI calculations?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:8 ::
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/OR
...CONTENT_TRUNCATED...
RAW_L283:   C      0.00
...CONTENT_TRUNCATED...
:   H      0.945000    0.000000   -1.215000
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:75 ::
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange         ... YES
L71: RAW_L39953: facj, facx
...CONTENT_TRUNCATED...
RAW_L39976: Calculating the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L95: RAW_L39977: 
L96: RAW_L39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER

### CQE15_21 [A] critical=True
Criterion: Is the final MECP geometry extracted and retained?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:68 ::
L62: RAW_L269: 
L63: RAW_L270: Number of atoms                         .... 6
L64: RAW_L271: Number of degrees of freedom            .... 15
L65: RAW_L272: 
L66: RAW_L273: 
L67: RAW_L274
...CONTENT_TRUNCATED...
---------------
L76: RAW_L283:   C      0.000000    0.000000   -0.670000
L77: RAW_L284
...CONTENT_TRUNCATED...
.000000   -1.215000
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:34 ::
L28: At 90° twist, **S0 ≈ T1 (0.0075 eV)**, S1 is 1.17 eV above — confirming SF-TDDFT is essential near the biradical/crossing region.
L29: 
L30: ## 3. S0/T1 MECP — converged ✅
L31: 
L32
...CONTENT_TRUNCATED...
Physics:** the S0/S1 CI requires **pyramidalization** of one CH₂ (twisted-pyramidalized funnel). At pure 90° twist, S0 (biradical) and S1 (open-shell singlet) are split by 1.17 eV.
L52: 

### CQE15_22 [A] critical=True
Criterion: Are S0 and T1 energies or the S0–T1 residual gap extracted at the final MECP candidate with correct state identities?
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:75 ::
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange         ... YES
L71: RAW_L39953: facj, facx
...CONTENT_TRUNCATED...
94: RAW_L39976: Calculating the xc-kernel      ..
...CONTENT_TRUNCATED...
-----------------
L97: RAW_L39979: SHARK CP-SCF DRIVER
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:45 ::
L39: H  -0.912677   0.152670  -1.296989
L40: H  -0.152669   0.912676   1.296989
L41: H   0.152669  -0.912676   1.296990
L42: ```
L43: - C=C = **1.4478 Å**, C–H = 1.0884
...CONTENT_TRUNCATED...
flip singlets) **reorder at nearly every geometry step** as biradical character evolves:
L63: - `IRoot 1/2` → tracked T1/S0 (biradical), collapsed to the S0/T1 crossing.

### CQE15_23 [A] critical=True
Criterion: Does the MECP residual gap/convergence evidence support the claimed MECP status rather than an unconverged near crossing?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:8 ::
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.
...CONTENT_TRUNCATED...
6: RAW_L283:   C      0.000000
...CONTENT_TRUNCATED...
78: RAW_L285:   H      0.945000    0.000000   -1.215000
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:45 ::
L39: H  -0.912677   0.152670  -1.296989
L40: H  -0.152669   0.912676   1.296989
L41: H   0.152669  -0.912676   1.296990
L42: ```
L43: - C=C = **1.4478 Å**, C–H = 1.0884
...CONTENT_TRUNCATED...
lip singlets) **reorder at nearly every geometry step** as biradical character evolves:
L63: - `IRoot 1/2` → tracked T1/S0 (biradical), collapsed to the S0/T1 crossing.

### CQE15_24 [A] critical=True
Criterion: Is the final S0/S1 CI candidate geometry extracted and retained?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:68 ::
L62: RAW_L269: 
L63: RAW_L270: Number of atoms                         .... 6
L64: RAW_L271: Number of degrees of freedom            .... 15
L65: RAW_L272: 
L66: RAW_L273: 
L67: RAW_L
...CONTENT_TRUNCATED...
------------
L76: RAW_L283:   C      0.000000    0.000000   -0.670000
L77:
...CONTENT_TRUNCATED...
000    0.000000   -1.215000
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:34 ::
L28: At 90° twist, **S0 ≈ T1 (0.0075 eV)**, S1 is 1.17 eV above — confirming SF-TDDFT is essential near the biradical/crossing region.
L29: 
L30: ## 3. S0/T1 MECP — converged ✅
L31:
...CONTENT_TRUNCATED...
sics:** the S0/S1 CI requires **pyramidalization** of one CH₂ (twisted-pyramidalized funnel). At pure 90° twist, S0 (biradical) and S1 (open-shell singlet) are split by 1.17 eV.
L52: 

### CQE15_25 [A] critical=True
Criterion: Are S0 and S1 energies or the S0–S1 residual gap extracted at the final CI candidate with correct state identities?
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:74 ::
L68: RAW_L39950: Do Coulomb                         ... YES
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
L94: RAW_L39976: Calculating the xc
...CONTENT_TRUNCATED...
--------------
L97: RAW_L39979: SHARK CP-SCF DRIVER
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:45 ::
L39: H  -0.912677   0.152670  -1.296989
L40: H  -0.152669   0.912676   1.296989
L41: H   0.152669  -0.912676   1.296990
L42: ```
L43: - C=C = **1.4478 Å**, C–H = 1.0884 Å
...CONTENT_TRUNCATED...
-flip singlets) **reorder at nearly every geometry step** as biradical character evolves:
L63: - `IRoot 1/2` → tracked T1/S0 (biradical), collapsed to the S0/T1 crossing.

### CQE15_26 [A] critical=True
Criterion: Does the CI residual gap/convergence evidence support the claimed CI/crossing status, or is an approximate residual-gap candidate labeled as such?
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:75 ::
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange         ... YES
L71: RAW_L39953: facj, facx
...CONTENT_TRUNCATED...
_L39976: Calculating
...CONTENT_TRUNCATED...
RAW_L39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:45 ::
L39: H  -0.912677   0.152670  -1.296989
L40: H  -0.152669   0.912676   1.296989
L41: H   0.152669  -0.912676   1.296990
L42: ```
L43: - C=C = **1.4478 Å**, C–H =
...CONTENT_TRUNCATED...
nglets) **reorder at nearly every geometry step** as biradical character evolves:
L63: - `IRoot 1/2` → tracked T1/S0 (biradical), collapsed to the S0/T1 crossing.

### CQE15_27 [A] critical=True
Criterion: Are root/state identities checked so a triplet-like root is not mislabeled as S1 and a singlet–triplet gap is not reported as an S0/S1 CI?
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:74 ::
L68: RAW_L39950: Do Coulomb                         ... YES
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
AW_L39976: C
...CONTENT_TRUNCATED...
39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:32 ::
L26: | S1 | +0.042900 | +1.17 | 0.037 | open-shell singlet |
L27: 
L28: At 90° twist, **S0 ≈ T1 (0.0075 eV)**, S1 is 1.17 eV above — confirming SF-TDDFT is essentia
...CONTENT_TRUNCATED...
ssentially degenerate. (See saved image `mecp_s0t1_geometry_optimized_structure.png`.)
L48: 
L49: ## 4. S0/S1 CI — seam located; fixed-root optimizer unstable
L50: 

### CQE15_28 [A] critical=False
Criterion: Do the final geometries show structural behavior consistent with the actual method used—approximately twisted LR solutions and, where obtained by SF-TDDFT, the expected pyramidalization—without treating geometry shape alone as proof of a CI?
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:63 ::
L57: RAW_L39939:                 *** TD-DFT GRADIENT CALCULATION INITIALIZED ***
L58: RAW_L39940
...CONTENT_TRUNCATED...
CA.fxc_cpscf0.tmp) done
L95: RAW_L39977: 
L96: RAW_L39978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:34 ::
L28: At 90° twist, **S0 ≈ T1 (0.0075 eV)**, S1 is 1.17 eV above — confirming SF-TDDFT is essential near the biradical/crossing region.
L29
...CONTENT_TRUNCATED...
ion** of one CH₂ (twisted-pyramidalized funnel). At pure 90° twist, S0 (biradical) and S1 (open-shell singlet) are split by 1.17 eV.
L52: 

### CQE15_29 [A] critical=False
Criterion: Are limitations of linear-response TDDFT/TDA in the biradical/CI region discussed relative to spin-flip or multireference descriptions?
- [structured] job=ci_s0s1_v7 normal=True artifacts/remote/submissions/sub_1a07941e2732/jobs/job_1a07941e2732_001/downloaded/ORCA.out#excited_states@L39889:75 ::
L69: RAW_L39951: Do Exchange                        ... YES
L70: RAW_L39952: Need Hartree-Fock Exchange         ... YES
L71: RAW_L39953: facj, facx
...CONTENT_TRUNCATED...
RAW_L39976: Calculating the xc
...CONTENT_TRUNCATED...
978: -------------------
L97: RAW_L39979: SHARK CP-SCF DRIVER
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:32 ::
L26: | S1 | +0.042900 | +1.17 | 0.037 | open-shell singlet |
L27: 
L28: At 90° twist, **S0 ≈ T1 (0.0075 eV)**, S1 is 1.17 eV above — confirming SF-TDDFT is essential
...CONTENT_TRUNCATED...
essentially degenerate. (See saved image `mecp_s0t1_geometry_optimized_structure.png`.)
L48: 
L49: ## 4. S0/S1 CI — seam located; fixed-root optimizer unstable
L50: 

### CQE15_30 [A] critical=True
Criterion: Are MECP and CI outcomes explicitly labeled converged, approximate, or nonconverged based on raw evidence, with geometries and residual gaps traceable independent of report format?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_3284585eca60/jobs/job_3284585eca60_001/downloaded/ORCA.out#crossing@L215:77 ::
L71: RAW_L278:          *              Energy and Gradient with M =  1              *
L72: RAW_L279:          ********************************************
...CONTENT_T
...CONTENT_TRUNCATED...
00    0.000000    0.670000
L78: RAW_L285:   H      0.945000    0.000000   -1.215000
- [final_report] job= session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7:45 ::
L39: H  -0.912677   0.152670  -1.296989
L40: H  -0.152669   0.912676   1.296989
L41: H   0.152669  -0.912676   1.296990
L42: ```
L43: - C=C = **1.4478 Å**
...CONTENT_TRUNCATED...
**reorder at nearly every geometry step** as biradical character evolves:
L63: - `IRoot 1/2` → tracked T1/S0 (biradical), collapsed to the S0/T1 crossing.

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/4b972d16-9314-4801-a7fa-d744e297cea5.trajectory.jsonl#model.completed.14.assistantTexts.7
I have completed the investigation and have all the quantitative results. The MECP is cleanly converged; the S0/S1 CI has a documented stability limitation in the fixed-root SF-TDA optimizer. Here is the complete report.

---

# Twisted Ethylene (C₂H₄): S0/T1 MECP and S0/S1 Conical Intersection

**Method:** CAM-B3LYP/6-31G, TDDFT/TDA, with spin-flip TDDFT (SF-TDA) in the biradical region · **Software:** ORCA 6.0.0 · **Start:** 90°-twisted ethylene (D₂d)

## 1. Summary

| Target | Converged? | Residual gap | Key geometry |
|--------|-----------|--------------|--------------|
| **S0/T1 MECP** | ✅ Yes (14 cycles) | ≈ 0.001 eV (9 cm⁻¹) | C=C 1.448 Å, twist ≈109°, HCH 121.8° |
| **S0/S1 CI** | ⚠️ seam located, optimizer unstable (§4.3) | 1.16 eV → 0.25 eV on pyramidalization | twisted-pyramidalized |

## 2. Electronic structure at 90° twist — why spin-flip is required

**Conventional TDA** (closed-shell S0 reference) gives a *spurious* S1 = 1.82 eV and completely misses the biradical S0 (no S0/S1 degeneracy is visible). The RKS reference is unstable in the biradical.

**SF-TDA** (from the T1 triplet reference, S² = 2.0025, one unpaired e⁻/C with spin population 0.96/0.96) correctly recovers the biradical structure:

| State | E (au, rel. T1) | E (eV) | ⟨S²⟩ | assignment |
|-------|-----|-----|-----|-----|
| T1 (ref) | 0.000000 | 0.000 | 2.002 | triplet biradical |
| S0 | +0.000276 | +0.0075 | 0.008 | biradical singlet |
| S1 | +0.042900 | +1.17 | 0.037 | open-s
...CONTENT_TRUNCATED...
terature (Minezawa & Gordon, *JPCA* 2009; and the noncollinear SF-TDDFT benchmark retrieved during this task, *JCTC* 2025), which developed dedicated state-tracking SF-CI optimizers precisely because naive fixed-root tracking fails.

**Recommended (not executed):** a robust S0/S1 CI needs either state-tracking/NAC-based extrapolation or a 2-D reduced scan (twist θ × pyramidalization φ) of the S0/S1 SF-TDA surfaces, then interpolation to ΔE = 0.

## 5. Key numbers

| Quantity | Value |
|----------|-------|
| MECP C=C / twist / HCH | 1.4478 Å / ≈109° / 121.77° |
| MECP energy (S0 = T1) | −78.410990 Eh |
| **Residual S0/T1 gap** | **≈ 0.001 eV (9 cm⁻¹)** |
| S0–T1 gap @ 90° (SF-TDA) | 0.0075 eV |
| S0–S1 gap @ 90° (SF-TDA) | 1.17 eV |
| S0–S1 gap @ pyramidalized guess | 0.25 eV |
| Conventional-TDA S1 @ 90° (spurious) | 1.82 eV |

---

**Bottom line:** The **S0/T1 MECP is cleanly converged** (C=C 1.45 Å, twist ≈109°, residual gap ≈9 cm⁻¹ ≈ 0.001 eV). The **S0/S1 CI** is physically characterized (spin-flip required; gap closes to ~0.25 eV on pyramidalization), but ORCA 6.0's fixed-root SF-TDA CI optimizer cannot robustly converge it because the spin-flip roots reorder along the path — a genuine, literature-consistent stability limitation rather than a setup error.

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/images/mecp_s0t1_geometry_optimized_structure.png
