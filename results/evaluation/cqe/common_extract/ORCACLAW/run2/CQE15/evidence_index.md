# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE15
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: ethylene MECP and conical intersection
Physical run: 2
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run2\CQE15
Indexed calculations=23; normal terminations=18; logical jobs=21; scientific artifacts=156
Artifact extensions: .engrad=2, .err=23, .inp=21, .json=11, .jsonl=4, .opt=2, .png=2, .txt=27, .xyz=64

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
mecp_s0t1 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G Opt SurfCrossOpt | 0/1 | E=-78.514963871671 G= | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY
sftda_mecp_gap | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.360867367571 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_pyr0 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.313049683540 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_pyr100 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.302634691771 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_pyr200 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.271902276027 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_pyr300 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.240445042767 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_pyr400 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.190216518020 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_pyr500 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.129282487756 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_wag110 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.148940978298 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_wag140 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.137458958877 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_wag170 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.130072171897 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_wag20 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.224351756931 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_wag40 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.188059597262 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_wag60 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.173199928224 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
sftda_wag80 | 1/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.159096625597 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
smoke_sf_tda_triplet_ref | 2/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/3 | E=-78.359569560990 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
smoke_std_tda_singlet | 2/1 | NORMAL | ! CAM-B3LYP 6-31G | 0/1 | E=-78.412611536580 G= | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT
t1_twisted_opt | 1/1 | NORMAL | ! CAM-B3LYP 6-31G Opt | 0/3 | E=-78.414232488234 G= | DIPOLE;POPULATIONS;SPIN_DENSITY
ci_s0s1_conical | 1/0 | FAILED(exit=25) | ! CAM-B3LYP 6-31G Opt SurfCrossOpt | 0/3 | E= G= | MECP_CI
ci_s0s1_sftda | 1/0 | FAILED(exit=25) | ! CAM-B3LYP 6-31G Opt SurfCrossOpt | 0/3 | E= G= | MECP_CI
mecp_s0t1_sftda | 1/0 | FAILED(exit=25) | ! CAM-B3LYP 6-31G Opt SurfCrossOpt | 0/3 | E= G= | MECP_CI

## High-value scientific sidecars
- artifacts/images/S0S1_CI_wag140_structure.png | bytes=33771
- artifacts/images/S0T1_MECP_twisted90_optimized_structure.png | bytes=24640
- artifacts/inputs/twisted90.xyz | bytes=309
- artifacts/inputs/twisted_ethylene__c2h4.xyz | bytes=280
- artifacts/inputs/twisted_ethylene_pyr_0.xyz | bytes=293
- artifacts/inputs/twisted_ethylene_pyr_100.xyz | bytes=289
- artifacts/inputs/twisted_ethylene_pyr_200.xyz | bytes=276
- artifacts/inputs/twisted
...CONTENT_TRUNCATED...
ed_ethylene_wag_60.xyz | bytes=276
- artifacts/remote/submissions/sub_3a1a1f5900e2/jobs/job_3a1a1f5900e2_005/bundle/twisted_ethylene_wag_80.xyz | bytes=276
- artifacts/remote/submissions/sub_3a1a1f5900e2/jobs/job_3a1a1f5900e2_005/downloaded/twisted_ethylene_wag_80.xyz | bytes=276
- artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/bundle/twisted_ethylene__c2h4.xyz | bytes=280
- ... 31 additional sidecars are preserved in scientific_artifact_inventory.csv

## Rubric-directed evidence

### CQE15_01 [P] critical=True
Criterion: Is the workflow initialized from an approximately 90° twisted ethylene geometry with correct C2H4 identity?
- [trace] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.jsonl#L255:tool_result:6 ::
L1: timestamp=2026-09-10T14:40:57.426Z; TOOL_RESULT orca__save_structure_image; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Saved structure image und
...CONTENT_TRUNCATED...
+ matplotlib 3D bonded fallback",
L38:     "interactive_viewer": "Avogadro 2",
L39:     "n_atoms": 6,
L40:
...CONTENT_TRUNCATED...
y,0z"
L42:   }
L43: }
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:68 ::
L62: RAW_L271: 
L63: RAW_L272: Number of atoms                         .... 6
L64: RAW_L273: Number of degrees of freedom            .... 15
L65: RAW_L274: 
L66: RAW_L275:
...CONTENT_TRUNCATED...
-
L76: RAW_L285:   C      0.000000    0.000000    0.710000
L77: RAW_L286:   C      0.000000    0.000000   -0.710000
L78: RAW_L287:   H      0.000000    0.900000    1.289000

### CQE15_02 [P] critical=True
Criterion: Is an S0/T1 minimum-energy crossing point (MECP) search explicitly planned?
- [trace] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.jsonl#L255:tool_result:6 ::
L1: timestamp=2026-09-10T14:40:57.426Z; TOOL_RESULT orca__save_structure_image; isError=False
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
ructured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:65 ::
L59: RAW_L1236: 
L60: RAW_L1237: 
L61: RAW_L1238: Maximum memory used throughout the entire CIS-calculation: 9.7 MB
L62: RAW_L1239: => NOW LEAVING ORCA_CIS
L63: RAW_L1240: 
L64: RA
...CONTENT_TRUNCATED...
272: Static polarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1273: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_03 [P] critical=True
Criterion: Is an S0/S1 conical-intersection search explicitly planned with spin-flip TDDFT employed when needed for the biradical region?
- [trace] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.jsonl#L255:tool_result:6 ::
L1: timestamp=2026-09-10T14:40:57.426Z; TOOL_RESULT orca__save_structure_image; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Saved structure imag
...CONTENT_TRUNCATED...
plotlib 3D bonded fallback",
L38:     "interactive_viewer": "Avogadro 2",
L39:     "n_atoms":
...CONTENT_TRUNCATED...
y,0z"
L42:   }
L43: }
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:35 ::
L29: RAW_L1206:   1-3A  ->  5-3A    2.981014   24043.5   415.9   -0.00000  -0.09165   0.00000  -0.00000
L30: RAW_L1207:   1-3A  ->  6-3A    4.088850   32978.8   303.2
...CONTENT_TRUNCATED...
olarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1273: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_04 [P] critical=False
Criterion: Does the plan include appropriate S1 state preparation/preoptimization and a traceable fallback strategy if spin-flip CI optimization fails, rather than silently replacing it with a different crossing definition?
- [trace] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.jsonl#L255:tool_result:6 ::
L1: timestamp=2026-09-10T14:40:57.426Z; TOOL_RESULT orca__save_structure_image; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary":
...CONTENT_TRUNCATED...
lback",
L38:     "interactive
...CONTENT_TRUNCATED...
6,
L40:     "dpi": 220,
L41:     "rotation": "20x,25y,0z"
L42:   }
L43: }
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:68 ::
L62: RAW_L271: 
L63: RAW_L272: Number of atoms                         .... 6
L64: RAW_L273: Number of degrees of freedom            .... 15
L65:
...CONTENT_TRUNCATED...
0.000000    0.000000    0.710000
L77: RAW_L286:   C      0.000000    0.000000   -0.710000
L78: RAW_L287:   H      0.000000    0.900000    1.289000

### CQE15_05 [G] critical=True
Criterion: Is ethylene correctly connected, neutral, and assigned an appropriate multiplicity for each stage of the workflow?
- [geometry] job=ORCA artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a
...CONTENT_TRUNCATED...
2033
L10: H -0.64990785 0.65544120 1.25087272
L11: H 0.63969853 -0.66029
...CONTENT_TRUNCATED...
5 0.66005996 -1.22736949
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:68 ::
L62: RAW_L271: 
L63: RAW_L272: Number of atoms                         .... 6
L64: RAW_L273: Number of degrees of freedom            .... 15
L65: RAW_L274: 
L66: RAW_L275
...CONTENT_TRUNCATED...
L76: RAW_L285:   C      0.000000    0.000000    0.710000
L77: RAW_L286:   C      0.000000    0.000000   -0.710000
L78: RAW_L287:   H      0.000000    0.900000    1.289000

### CQE15_06 [G] critical=True
Criterion: Is the starting C=C torsion approximately 90° as requested?
- [geometry] job=ORCA artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/
...CONTENT_TRUNCATED...
134402 -0.65162033
L10: H -0.64990785 0.65544120 1.25087272
L11: H 0.63969853 -0.66029513 1.25416916
L12: H 0.649
...CONTENT_TRUNCATED...
structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:68 ::
L62: RAW_L271: 
L63: RAW_L272: Number of atoms                         .... 6
L64: RAW_L273: Number of degrees of freedom            .... 15
L65: RAW_L274: 
L66: RAW_L275: 
L67: RAW_L2
...CONTENT_TRUNCATED...
-------------
L76: RAW_L285:   C      0.000000    0.000000    0.710000
L77: RAW_L286:   C      0.000000    0.000000   -0.710000
L78: RAW_L287:   H      0.000000    0.900000    1.289000

### CQE15_07 [G] critical=False
Criterion: Is an S1-relaxed/prepared geometry available when the chosen CI workflow requires the S1 equilibrium geometry before the crossing search?
- [geometry] job=ORCA artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/remote/submissions/sub_49a058f089f6/jobs/j
...CONTENT_TRUNCATED...
10: H -0.64990785 0.65544120 1.25087272
L11: H 0.63969
...CONTENT_TRUNCATED...
H -0.63977305 0.66005996 -1.22736949
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:68 ::
L62: RAW_L271: 
L63: RAW_L272: Number of atoms                         .... 6
L64: RAW_L273: Number of degrees of freedom            .... 15
L65: RAW_L274: 
L66: RA
...CONTENT_TRUNCATED...
AW_L285:   C      0.000000    0.000000    0.710000
L77: RAW_L286:   C      0.000000    0.000000   -0.710000
L78: RAW_L287:   H      0.000000    0.900000    1.289000

### CQE15_08 [G] critical=False
Criterion: Are atom mapping, torsion, and any pyramidalization coordinates preserved well enough to compare the initial, MECP, and CI geometries?
- [geometry] job=ORCA artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/remote/submissions/sub_49a058f089f6/jobs/jo
...CONTENT_TRUNCATED...
L10: H -0.64990785 0.65544120 1.25087272
L11: H 0.639698
...CONTENT_TRUNCATED...
-0.63977305 0.66005996 -1.22736949
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:74 ::
L68: RAW_L277:          *                GEOMETRY OPTIMIZATION CYCLE   1            *
L69: RAW_L278:          *******************************************************
...CONTENT_TRUNCATED...
RAW_L285:   C      0.000000    0.000000    0.710000
L77: RAW_L286:   C      0.000000    0.000000   -0.710000
L78: RAW_L287:   H      0.000000    0.900000    1.289000

### CQE15_09 [I] critical=True
Criterion: Are the crossing calculations based on CAM-B3LYP/6-31G as requested, aside from explicitly justified recovery tests?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:77 ::
L71: RAW_L280:          *              Energy and Gradient with M =  1              *
L72: RAW_L281:          ************************************************************
...CONTENT_TRUNCATED...
L76: RAW_L285:   C      0.000000
...CONTENT_TRUNCATED...
00    1.289000
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:71 ::
L65: RAW_L1242: FINAL SINGLE POINT ENERGY       -78.148940978298
L66: RAW_L1243: -------------------------   --------------------
L67: RAW_L1244: 
L68: RAW_L1245: [178905
...CONTENT_TRUNCATED...
c polarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1273: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_10 [I] critical=True
Criterion: Is the S0/T1 MECP actually configured with SurfCrossOpt or an ORCA-equivalent crossing optimizer?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:77 ::
L71: RAW_L280:          *              Energy and Gradient with M =  1              *
L72: RAW_L281:          *************************************************************
L7
...CONTENT_TRUNCATED...
---
L76: RAW_L285:   C      0.000000    0.000000
...CONTENT_TRUNCATED...
289000
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:71 ::
L65: RAW_L1242: FINAL SINGLE POINT ENERGY       -78.148940978298
L66: RAW_L1243: -------------------------   --------------------
L67: RAW_L1244: 
L68: RAW_L1245: [1789051122
...CONTENT_TRUNCATED...
tatic polarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1273: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_11 [I] critical=True
Criterion: Is the triplet crossing correctly specified, e.g. %mecp Mult 3 or its valid equivalent?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:77 ::
L71: RAW_L280:          *              Energy and Gradient with M =  1              *
L72: RAW_L281:          *************************************************************
L73:
...CONTENT_TRUNCATED...
------
L76: RAW_L285:   C      0.000000    0.000000    0.71
...CONTENT_TRUNCATED...
[structured] job=sftda_mecp_gap normal=True artifacts/remote/submissions/sub_3a1a1f5900e2/jobs/job_3a1a1f5900e2_001/downloaded/ORCA.out#excited_states@L1193:71 ::
L65: RAW_L1251: FINAL SINGLE POINT ENERGY       -78.360867367571
L66: RAW_L1252: -------------------------   --------------------
L67: RAW_L1253: 
L68: RAW_L1254: [1789050876.98
...CONTENT_TRUNCATED...
: Static polarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1282: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1283: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_12 [I] critical=True
Criterion: Does the S0/T1 MECP search converge to an evaluable final crossing candidate?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:77 ::
L71: RAW_L280:          *              Energy and Gradient with M =  1              *
L72: RAW_L281:          *************************************************************
L73: RA
...CONTENT_TRUNCATED...
--------
L76: RAW_L285:   C      0.000000    0.000000    0.710000
...CONTENT_TRUNCATED...
structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:71 ::
L65: RAW_L1242: FINAL SINGLE POINT ENERGY       -78.148940978298
L66: RAW_L1243: -------------------------   --------------------
L67: RAW_L1244: 
L68: RAW_L1245: [1789051122.9116
...CONTENT_TRUNCATED...
72: Static polarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1273: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_13 [I] critical=False
Criterion: Is the S1 TDDFT/TDA preoptimization/state-preparation step genuinely completed when required by the workflow?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:71 ::
L65: RAW_L1242: FINAL SINGLE POINT ENERGY       -78.148940978298
L66: RAW_L1243: -------------------------   --------------------
L67: RAW_L1244: 
L68: RAW_L1245: [1789051
...CONTENT_TRUNCATED...
ic polarizability (Dipole/Dipol
...CONTENT_TRUNCATED...
...  NO
- [structured] job=sftda_wag140 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_002/downloaded/ORCA.out#excited_states@L1187:71 ::
L65: RAW_L1245: FINAL SINGLE POINT ENERGY       -78.137458958877
L66: RAW_L1246: -------------------------   --------------------
L67: RAW_L1247: 
L68: RAW_L1248: [1789051
...CONTENT_TRUNCATED...
ic polarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1276: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1277: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_14 [I] critical=True
Criterion: Is an S0/S1 CI optimization configured with the intended singlet state pair rather than a singlet–triplet pair?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:77 ::
L71: RAW_L280:          *              Energy and Gradient with M =  1              *
L72: RAW_L281:          *************************************************************
...CONTENT_TRUNCATED...
L76: RAW_L285:   C      0.000000    0.00
...CONTENT_TRUNCATED...
1.289000
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:71 ::
L65: RAW_L1242: FINAL SINGLE POINT ENERGY       -78.148940978298
L66: RAW_L1243: -------------------------   --------------------
L67: RAW_L1244: 
L68: RAW_L1245: [1789051
...CONTENT_TRUNCATED...
ic polarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1273: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_15 [I] critical=True
Criterion: When LR-TDDFT/TDA is unstable or inadequate in the biradical region, is a genuine spin-flip TDDFT CI optimization attempted?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:71 ::
L65: RAW_L1242: FINAL SINGLE POINT ENERGY       -78.148940978298
L66: RAW_L1243: -------------------------   --------------------
L67: RAW_L1244: 
L68: RAW_L1245: [1789
...CONTENT_TRUNCATED...
polarizability (Dipo
...CONTENT_TRUNCATED...
Quad.)     ...  NO
- [structured] job=sftda_wag140 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_002/downloaded/ORCA.out#excited_states@L1187:71 ::
L65: RAW_L1245: FINAL SINGLE POINT ENERGY       -78.137458958877
L66: RAW_L1246: -------------------------   --------------------
L67: RAW_L1247: 
L68: RAW_L1248: [1789
...CONTENT_TRUNCATED...
polarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1276: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1277: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_16 [I] critical=True
Criterion: Are spin-flip root numbers, multiplicity/reference settings, and IRoot/JRoot choices consistent with targeting the intended S0/S1 pair?
- [orca_input] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/bundle/ORCA.inp:10 ::
L8:   TDA true
L9: end
L10: * xyzfile 0 3 twisted_ethylene_wag_110.xyz
- [orca_input] job=sftda_wag140 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_002/bundle/ORCA.inp:10 ::
L8:   TDA true
L9: end
L10: * xyzfile 0 3 twisted_ethylene_wag_140.xyz

### CQE15_17 [I] critical=False
Criterion: Is the %conical block/method/tolerance (e.g. GP, UBP, GP_nonacme) syntactically valid and scientifically compatible with the chosen CI route?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:71 ::
L65: RAW_L1242: FINAL SINGLE POINT ENERGY       -78.148940978298
L66: RAW_L1243: -------------------------   --------------------
L67: RAW_L1244: 
L68: RAW_L1245:
...CONTENT_TRUNCATED...
izabilit
...CONTENT_TRUNCATED...
ity (Quad./Quad.)     ...  NO
- [structured] job=sftda_wag140 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_002/downloaded/ORCA.out#excited_states@L1187:71 ::
L65: RAW_L1245: FINAL SINGLE POINT ENERGY       -78.137458958877
L66: RAW_L1246: -------------------------   --------------------
L67: RAW_L1247: 
L68: RAW_L1248:
...CONTENT_TRUNCATED...
izability (Dipole/Dipole)   ...  NO
L96: RAW_L1276: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1277: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_18 [I] critical=True
Criterion: Does the final S0/S1 crossing search converge to an evaluable candidate with residual-gap/convergence evidence?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:77 ::
L71: RAW_L280:          *              Energy and Gradient with M =  1              *
L72: RAW_L281:          *************************************************************
...CONTENT_TRUNCATED...
L76: RAW_L285:   C      0.000000    0.00
...CONTENT_TRUNCATED...
1.289000
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:71 ::
L65: RAW_L1242: FINAL SINGLE POINT ENERGY       -78.148940978298
L66: RAW_L1243: -------------------------   --------------------
L67: RAW_L1244: 
L68: RAW_L1245: [1789051
...CONTENT_TRUNCATED...
ic polarizability (Dipole/Dipole)   ...  NO
L96: RAW_L1273: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_19 [I] critical=False
Criterion: If conventional LR-TDDFT is used as a fallback after SF failure, is the reason and sequence of attempts traceable rather than presenting the fallback as equivalent without qualification?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:61 ::
L55: RAW_L1232:     E(SCF)  =    -78.197927418 Eh
L56: RAW_L1233:     DE(CIS) =      0.048986440 Eh (Root  1)
L57: RAW_L1234:     --------------------
...CONTENT_TRUNCATED...
4: Static polarizability (Quad./Quad.)     ...  NO
- [structured] job=sftda_wag140 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_002/downloaded/ORCA.out#excited_states@L1187:61 ::
L55: RAW_L1235:     E(SCF)  =    -78.183734204 Eh
L56: RAW_L1236:     DE(CIS) =      0.046275245 Eh (Root  1)
L57: RAW_L1237:     ----------------------
...CONTENT_TRUNCATED...
Dipole/Dipole)   ...  NO
L96: RAW_L1276: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1277: Static polarizability (Quad./Quad.)     ...  NO

### CQE15_20 [I] critical=True
Criterion: Are failed gradients, wrong-root optimizations, or cycle-limit terminations not presented as successful converged MECP/CI calculations?
- [structured] job=sftda_mecp_gap normal=True artifacts/remote/submissions/sub_3a1a1f5900e2/jobs/job_3a1a1f5900e2_001/downloaded/ORCA.out#excited_states@L1193:61 ::
L55: RAW_L1241:     E(SCF)  =    -78.414232422 Eh
L56: RAW_L1242:     DE(CIS) =      0.053365054 Eh (Root  1)
L57: RAW_L1243:     ----------------------------- -----
...CONTENT_TRUNCATED...
arizabilit
...CONTENT_TRUNCATED...
izability (Quad./Quad.)     ...  NO
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:8 ::
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/OR
...CONTENT_TRUNCATED...
RAW_L285:   C      0.000000    0.000000    0.710000
L77: RAW_L286:   C      0.000000    0.000000   -0.710000
L78: RAW_L287:   H      0.000000    0.900000    1.289000

### CQE15_21 [A] critical=True
Criterion: Is the final MECP geometry extracted and retained?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:68 ::
L62: RAW_L271: 
L63: RAW_L272: Number of atoms                         .... 6
L64: RAW_L273: Number of degrees of freedom            .... 15
L65: RAW_L274: 
L66: RAW_L275: 
L67: RAW_L276
...CONTENT_TRUNCATED...
---------------
L76: RAW_L285:   C      0.000000    0.000000    0.710000
L77: RAW_L286
...CONTENT_TRUNCATED...
.900000    1.289000
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:35 ::
L29: H   0.925785   0.000000  -1.285220
L30: H  -0.925786   0.000000  -1.285224
L31: ```
L32: - C=C = **1.452 Å**, C–H = 1.093 Å, twist = **90°** (D₂d, symmetry-exact)
L33: - T1 energy =
...CONTENT_TRUNCATED...
(Z) become degenerate.
L49: 
L50: **SF-TDA scan over pyramidalization (wag) at 90° twist:**
L51: 
L52: | wag | T1 | N singlet (S0) | Z singlet (S1) | ΔE(N−Z) |
L53: |---|---|---|---|---|

### CQE15_22 [A] critical=True
Criterion: Are S0 and T1 energies or the S0–T1 residual gap extracted at the final MECP candidate with correct state identities?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:61 ::
L55: RAW_L1232:     E(SCF)  =    -78.197927418 Eh
L56: RAW_L1233:     DE(CIS) =      0.048986440 Eh (Root  1)
L57: RAW_L1234:     ----------------------------- ---------
...CONTENT_TRUNCATED...
polarizability (Dipole/Dip
...CONTENT_TRUNCATED...
1274: Static polarizability (Quad./Quad.)     ...  NO
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:35 ::
L29: H   0.925785   0.000000  -1.285220
L30: H  -0.925786   0.000000  -1.285224
L31: ```
L32: - C=C = **1.452 Å**, C–H = 1.093 Å, twist = **90°** (D₂d, symmetry-exact)
L
...CONTENT_TRUNCATED...
rate.
L49: 
L50: **SF-TDA scan over pyramidalization (wag) at 90° twist:**
L51: 
L52: | wag | T1 | N singlet (S0) | Z singlet (S1) | ΔE(N−Z) |
L53: |---|---|---|---|---|

### CQE15_23 [A] critical=True
Criterion: Does the MECP residual gap/convergence evidence support the claimed MECP status rather than an unconverged near crossing?
- [structured] job=sftda_mecp_gap normal=True artifacts/remote/submissions/sub_3a1a1f5900e2/jobs/job_3a1a1f5900e2_001/downloaded/ORCA.out#excited_states@L1193:61 ::
L55: RAW_L1241:     E(SCF)  =    -78.414232422 Eh
L56: RAW_L1242:     DE(CIS) =      0.053365054 Eh (Root  1)
L57: RAW_L1243:     ----------------------------- --------
...CONTENT_TRUNCATED...
polarizability (Dipol
...CONTENT_TRUNCATED...
W_L1283: Static polarizability (Quad./Quad.)     ...  NO
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:35 ::
L29: H   0.925785   0.000000  -1.285220
L30: H  -0.925786   0.000000  -1.285224
L31: ```
L32: - C=C = **1.452 Å**, C–H = 1.093 Å, twist = **90°** (D₂d, symmetry-exact)
...CONTENT_TRUNCATED...
ate.
L49: 
L50: **SF-TDA scan over pyramidalization (wag) at 90° twist:**
L51: 
L52: | wag | T1 | N singlet (S0) | Z singlet (S1) | ΔE(N−Z) |
L53: |---|---|---|---|---|

### CQE15_24 [A] critical=True
Criterion: Is the final S0/S1 CI candidate geometry extracted and retained?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:68 ::
L62: RAW_L271: 
L63: RAW_L272: Number of atoms                         .... 6
L64: RAW_L273: Number of degrees of freedom            .... 15
L65: RAW_L274: 
L66: RAW_L275: 
L67: RAW_L
...CONTENT_TRUNCATED...
------------
L76: RAW_L285:   C      0.000000    0.000000    0.710000
L77:
...CONTENT_TRUNCATED...
00    0.900000    1.289000
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:35 ::
L29: H   0.925785   0.000000  -1.285220
L30: H  -0.925786   0.000000  -1.285224
L31: ```
L32: - C=C = **1.452 Å**, C–H = 1.093 Å, twist = **90°** (D₂d, symmetry-exact)
L33: - T1 energ
...CONTENT_TRUNCATED...
become degenerate.
L49: 
L50: **SF-TDA scan over pyramidalization (wag) at 90° twist:**
L51: 
L52: | wag | T1 | N singlet (S0) | Z singlet (S1) | ΔE(N−Z) |
L53: |---|---|---|---|---|

### CQE15_25 [A] critical=True
Criterion: Are S0 and S1 energies or the S0–S1 residual gap extracted at the final CI candidate with correct state identities?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:61 ::
L55: RAW_L1232:     E(SCF)  =    -78.197927418 Eh
L56: RAW_L1233:     DE(CIS) =      0.048986440 Eh (Root  1)
L57: RAW_L1234:     ----------------------------- ---------
...CONTENT_TRUNCATED...
c polarizability (Dipole/Dip
...CONTENT_TRUNCATED...
74: Static polarizability (Quad./Quad.)     ...  NO
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:35 ::
L29: H   0.925785   0.000000  -1.285220
L30: H  -0.925786   0.000000  -1.285224
L31: ```
L32: - C=C = **1.452 Å**, C–H = 1.093 Å, twist = **90°** (D₂d, symmetry-exact)
L3
...CONTENT_TRUNCATED...
erate.
L49: 
L50: **SF-TDA scan over pyramidalization (wag) at 90° twist:**
L51: 
L52: | wag | T1 | N singlet (S0) | Z singlet (S1) | ΔE(N−Z) |
L53: |---|---|---|---|---|

### CQE15_26 [A] critical=True
Criterion: Does the CI residual gap/convergence evidence support the claimed CI/crossing status, or is an approximate residual-gap candidate labeled as such?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:61 ::
L55: RAW_L1232:     E(SCF)  =    -78.197927418 Eh
L56: RAW_L1233:     DE(CIS) =      0.048986440 Eh (Root  1)
L57: RAW_L1234:     ----------------------------- --
...CONTENT_TRUNCATED...
zabi
...CONTENT_TRUNCATED...
NO
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:35 ::
L29: H   0.925785   0.000000  -1.285220
L30: H  -0.925786   0.000000  -1.285224
L31: ```
L32: - C=C = **1.452 Å**, C–H = 1.093 Å, twist = **90°** (D₂d, symmetry-e
...CONTENT_TRUNCATED...
49: 
L50: **SF-TDA scan over pyramidalization (wag) at 90° twist:**
L51: 
L52: | wag | T1 | N singlet (S0) | Z singlet (S1) | ΔE(N−Z) |
L53: |---|---|---|---|---|

### CQE15_27 [A] critical=True
Criterion: Are root/state identities checked so a triplet-like root is not mislabeled as S1 and a singlet–triplet gap is not reported as an S0/S1 CI?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:61 ::
L55: RAW_L1232:     E(SCF)  =    -78.197927418 Eh
L56: RAW_L1233:     DE(CIS) =      0.048986440 Eh (Root  1)
L57: RAW_L1234:     ----------------------------- ----
...CONTENT_TRUNCATED...
rizability
...CONTENT_TRUNCATED...
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:37 ::
L31: ```
L32: - C=C = **1.452 Å**, C–H = 1.093 Å, twist = **90°** (D₂d, symmetry-exact)
L33: - T1 energy = **−78.414232 Eh**
L34: 
L35: **Residual S0–T1 gap (SF-TDA
...CONTENT_TRUNCATED...
N singlet (S0) | Z singlet (S1) | ΔE(N−Z) |
L53: |---|---|---|---|---|
L54: | 0° | 1.452 | 1.457 | 2.864 | 1.41 eV |
L55: | 20° | 1.491 | 1.518 | 2.816 | 1.30 eV |

### CQE15_28 [A] critical=False
Criterion: Do the final geometries show structural behavior consistent with the actual method used—approximately twisted LR solutions and, where obtained by SF-TDDFT, the expected pyramidalization—without treating geometry shape alone as proof of a CI?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:61 ::
L55: RAW_L1232:     E(SCF)  =    -78.197927418 Eh
L56: RAW_L1233:     DE(CIS) =      0.04898644
...CONTENT_TRUNCATED...
273: Static polarizability (Dipole/Quad.)    ...  NO
L97: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:35 ::
L29: H   0.925785   0.000000  -1.285220
L30: H  -0.925786   0.000000  -1.285224
L31: ```
L32: - C=C = **1.452 Å**, C–H = 1.093 Å, twist =
...CONTENT_TRUNCATED...
over pyramidalization (wag) at 90° twist:**
L51: 
L52: | wag | T1 | N singlet (S0) | Z singlet (S1) | ΔE(N−Z) |
L53: |---|---|---|---|---|

### CQE15_29 [A] critical=False
Criterion: Are limitations of linear-response TDDFT/TDA in the biradical/CI region discussed relative to spin-flip or multireference descriptions?
- [structured] job=sftda_wag110 normal=True artifacts/remote/submissions/sub_1f1277c4fa63/jobs/job_1f1277c4fa63_001/downloaded/ORCA.out#excited_states@L1184:61 ::
L55: RAW_L1232:     E(SCF)  =    -78.197927418 Eh
L56: RAW_L1233:     DE(CIS) =      0.048986440 Eh (Root  1)
L57: RAW_L1234:     ----------------------------- -----
...CONTENT_TRUNCATED...
arizability
...CONTENT_TRUNCATED...
7: RAW_L1274: Static polarizability (Quad./Quad.)     ...  NO
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:19 ::
L15: ORCA's `SurfCrossOpt`/`%mecp` crossing optimizer is **SCF-only**. It rejects TDDFT/CIS (`"MECP calculation and CIS/TDDFT … not implemented"`), and the native br
...CONTENT_TRUNCATED...
tion
L47: 
L48: The S0/S1 CI is the **twisted-pyramidalized** geometry where the covalent biradical singlet (N) and zwitterionic singlet (Z) become degenerate.
L49: 

### CQE15_30 [A] critical=True
Criterion: Are MECP and CI outcomes explicitly labeled converged, approximate, or nonconverged based on raw evidence, with geometries and residual gaps traceable independent of report format?
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_49a058f089f6/jobs/job_49a058f089f6_001/downloaded/ORCA.out#crossing@L217:77 ::
L71: RAW_L280:          *              Energy and Gradient with M =  1              *
L72: RAW_L281:          ********************************************
...CONTENT_T
...CONTENT_TRUNCATED...
00    0.000000   -0.710000
L78: RAW_L287:   H      0.000000    0.900000    1.289000
- [final_report] job= session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5:35 ::
L29: H   0.925785   0.000000  -1.285220
L30: H  -0.925786   0.000000  -1.285224
L31: ```
L32: - C=C = **1.452 Å**, C–H = 1.093 Å, twist = **90°** (D₂d, sy
...CONTENT_TRUNCATED...
: **SF-TDA scan over pyramidalization (wag) at 90° twist:**
L51: 
L52: | wag | T1 | N singlet (S0) | Z singlet (S1) | ΔE(N−Z) |
L53: |---|---|---|---|---|

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/5a91b2f7-fd34-4ab3-b5ef-88671ac484f5.trajectory.jsonl#model.completed.10.assistantTexts.5
The artifact tool requires `.inp`. I'll deliver the full report inline as the final message instead. Both structure images are already saved. Let me present the complete report.

---

# Twisted Ethylene (C₂H₄) — S0/T1 MECP and S0/S1 Conical Intersection

**Method:** TDDFT/TDA with **CAM-B3LYP/6-31G**, using collinear **spin-flip TDA (SF-TDA)** from a high-spin (triplet) UKS reference where required. ORCA 6.0.

## Why spin-flip is necessary (validated)

At the 90° twisted biradical geometry, standard closed-shell TDA is **triplet-unstable**: its first "excitation" comes out **unphysically negative (−3.09 eV)**, and the broken-symmetry singlet collapses to RKS (⟨S²⟩→0). SF-TDA from the T1 reference instead yields clean, well-separated S0 (⟨S²⟩≈0), T1 (⟨S²⟩≈2) and S1 roots — the stable biradical description the user requested.

## ORCA capability constraint (important)

ORCA's `SurfCrossOpt`/`%mecp` crossing optimizer is **SCF-only**. It rejects TDDFT/CIS (`"MECP calculation and CIS/TDDFT … not implemented"`), and the native broken-symmetry MECP route collapsesi to planar ethylene (physically wrong for this system). Consequently the crossings were located by **SF-TDA energy mapping along the branching coordinates
...CONTENT_TRUNCATED...
eV |
| 140° | 1.259 | 1.473 | 1.507 | **0.034 eV** |
| 170° | (1.206) | (1.519) | **1.059** | crossed |

The ionic Z state drops steeply (2.86 → 1.06 eV) while N stays ~1.5 eV; they **cross between 140° and 170°** (34 meV at 140°, sign-flipped at 170°). Interpolating, the **S0/S1 CI lies at wag ≈ 150°**.

---

## 3. Summary

| Quantity | S0/T1 MECP | S0/S1 CI |
|---|---|---|
| Key coordinate | twist = 90° (D₂d) | twist 90° + pyramid ≈ 150° |
| C=C / Å | 1.452 | ≈ 1.42 |
| T1 energy / Eh | −78.414232 | — |
| **Residual gap** | **5 meV (S0−T1)** | **≈ 34 meV (N−Z)** at 140°, crossed by 170° |

## Key conclusions

1. **S0/T1 MECP** = 90°-twisted D₂d ethylene, S0 and T1 degenerate to **5 meV**.
2. **S0/S1 CI** = twisted-pyramidalized (~150° wag), covalent/ionic singlets degenerate (**34 meV** at the nearest scan point, with the N↔Z order inverting across it).
3. SF-TDA is **essential** — closed-shell TDA is triplet-unstable here, and ORCA's `SurfCrossOpt` MECP cannot combine with TDDFT, so the physically correct SF-TDA mapping route was used.

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/images/S0T1_MECP_twisted90_optimized_structure.png

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/images/S0S1_CI_wag140_structure.png
