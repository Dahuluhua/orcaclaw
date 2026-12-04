---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE15", "run_id": "4", "display_digest": "cadf6c4f68a4b572adeacd2e50d9ea9dda92f955584d558b3f15e7f544c9eb1b", "source_bundle_digest": "d3528d07ecba2746dfb585e2697f5cac289218db4cf012153cfe7665adf8f5cf", "source_index_digest": "0a793393e369d7c63868d0cfb848d1dfc664fbd5c64960fa8cd3e27d811bb0a3"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE15
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: ethylene MECP and conical intersection
Physical run: 4
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run4\CQE15
Indexed calculations=11; normal terminations=7; logical jobs=3; scientific artifacts=103
Artifact extensions: .engrad=6, .err=11, .inp=3, .json=17, .jsonl=3, .opt=7, .png=2, .txt=21, .xyz=33

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
ci_s0s1_sftda | 7/4 | NORMAL | ! CAM-B3LYP 6-31G TightSCF CI-OPT | 0/1 | -78.350443602972// | ;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;twisted_ethylene_90deg.xyz
mecp_s0t1 | 2/2 | NORMAL | ! CAM-B3LYP 6-31G TightSCF SurfCrossOpt | 0/1 | -78.410986675962// | ;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY | mecp_restart.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;ORCA_PES2.property.txt
sftda_90deg_sp | 2/1 | NORMAL | ! CAM-B3LYP 6-31G TightSCF | 0/3 | -77.804398326272// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.property.txt;twisted_ethylene_90deg.xyz

## High-value scientific sidecars
- artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png | bytes=8358
- artifacts/images/mecp_s0t1_geometry_optimized_structure_avogadro.png | bytes=7976
- artifacts/inputs/ethylene.xyz | bytes=300
- artifacts/inputs/mecp_restart.xyz | bytes=265
- artifacts/inputs/twisted_ethylene_90deg.xyz | bytes=251
- artifacts/inputs/twisted_pyramidalized.xyz | bytes=265
- artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001
...CONTENT_TRUNCATED...
acts/remote/submissions/sub_d143ee4a79ea/jobs/job_d143ee4a79ea_001/bundle/twisted_ethylene_90deg.xyz | bytes=251
- artifacts/remote/submissions/sub_d143ee4a79ea/jobs/job_d143ee4a79ea_001/downloaded/twisted_ethylene_90deg.xyz | bytes=251
- artifacts/remote/submissions/sub_fce6764e5181/jobs/job_fce6764e5181_001/bundle/twisted_ethylene_90deg.xyz | bytes=251
- artifacts/remote/submissions/sub_fce6764e5181/jobs/job_fce6764e5181_001/downloaded/twisted_ethylene_90deg.xyz | bytes=251

## Scientific evidence sections

### E001 — Twisted ethylene starting geometry and crossing workflow
- [trace] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.jsonl#L37:tool_result:6 ::
L1: timestamp=2026-09-10T20:08:05.563Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure image ba
...CONTENT_TRUNCATED...
"manifest_relpath": "images/ci_s0s1_geometry_optimized_structure_avogadro.json",
L38:         "renderer": "Av
...CONTENT_TRUNCATED...
]
L41:   }
L42: }
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_5abd515456e3/jobs/job_5abd515456e3_001/downloaded/ORCA.out#crossing@L235:68 ::
L62: RAW_L289: 
L63: RAW_L290: Number of atoms                         .... 6
L64: RAW_L291: Number of degrees of freedom            .... 15
L65: RAW_L292: 
L66: RAW_L293:
...CONTENT_TRUNCATED...
-
L76: RAW_L303:   C     -0.720000    0.000000    0.000000
L77: RAW_L304:   C      0.720000    0.000000    0.000000
L78: RAW_L305:   H     -1.250000    0.850000    0.350000

### E002 — S0/T1 minimum-energy crossing search methodology
- [trace] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.jsonl#L37:tool_result:6 ::
L1: timestamp=2026-09-10T20:08:05.563Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure image batch fini
...CONTENT_TRUNCATED...
L37:         "manifest_relpath": "images/ci_s0s1_geometry_optimized_structure_avogadro.json",
L38:         "renderer": "Avogadro 2 JS
...CONTENT_TRUNCATED...
tructured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:79 ::
L73: RAW_L51810: Do Exchange                        ... YES
L74: RAW_L51811: Need Hartree-Fock Exchange         ... YES
L75: RAW_L51812: facj, facx                         ...  1.0
...CONTENT_TRUNCATED...
... 
L95: RAW_L51832: 
L96: RAW_L51833: Using XC Grid                  ... (ORCA.grid_cpscf.tmp) 
L97: RAW_L51834: Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done

### E003 — S0/S1 conical-intersection and spin-flip methodology
- [trace] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.jsonl#L37:tool_result:6 ::
L1: timestamp=2026-09-10T20:08:05.563Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure ima
...CONTENT_TRUNCATED...
"manifest_relpath": "images/ci_s0s1_geometry_optimized_structure_avogadro.json",
L38:         "renderer": "Avogadro 2 JSON-RPC"
L39:       }
L40:     ]
L41:   }
L42: }
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:79 ::
L73: RAW_L51810: Do Exchange                        ... YES
L74: RAW_L51811: Need Hartree-Fock Exchange         ... YES
L75: RAW_L51812: facj, facx
...CONTENT_TRUNCATED...
RAW_L51832: 
L96: RAW_L51833: Using XC Grid                  ... (ORCA.grid_cpscf.tmp) 
L97: RAW_L51834: Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done

### E004 — S1 state preparation and crossing-search fallback routes
- [trace] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.jsonl#L37:tool_result:6 ::
L1: timestamp=2026-09-10T20:08:05.563Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "sum
...CONTENT_TRUNCATED...
images/ci_s0s1_geometry_optim
...CONTENT_TRUNCATED...
Avogadro 2 JSON-RPC"
L39:       }
L40:     ]
L41:   }
L42: }
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:79 ::
L73: RAW_L51810: Do Exchange                        ... YES
L74: RAW_L51811: Need Hartree-Fock Exchange         ... YES
L75: RAW_L51812: facj, fac
...CONTENT_TRUNCATED...
_L51833: Using XC Grid                  ... (ORCA.grid_cpscf.tmp) 
L97: RAW_L51834: Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done

### E005 — Ethylene connectivity, charge, and stage-specific multiplicity
- [geometry] job=ORCA artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/remote/submissions/sub_2074f8123781/jobs/job_207
...CONTENT_TRUNCATED...
67495
L10: H -1.32488605 0.88039339 -0.01824884
L11: H -1.27300381 -0.96
...CONTENT_TRUNCATED...
05421718 -0.91570173
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_5abd515456e3/jobs/job_5abd515456e3_001/downloaded/ORCA.out#crossing@L235:68 ::
L62: RAW_L289: 
L63: RAW_L290: Number of atoms                         .... 6
L64: RAW_L291: Number of degrees of freedom            .... 15
L65: RAW_L292: 
L66: RAW_L293
...CONTENT_TRUNCATED...
L76: RAW_L303:   C     -0.720000    0.000000    0.000000
L77: RAW_L304:   C      0.720000    0.000000    0.000000
L78: RAW_L305:   H     -1.250000    0.850000    0.350000

### E006 — Initial carbon–carbon torsion
- [geometry] job=ORCA artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/
...CONTENT_TRUNCATED...
01485704 0.00367495
L10: H -1.32488605 0.88039339 -0.01824884
L11: H -1.27300381 -0.96237261 0.00416671
L12: H 1.
...CONTENT_TRUNCATED...
ctured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_5abd515456e3/jobs/job_5abd515456e3_001/downloaded/ORCA.out#crossing@L235:68 ::
L62: RAW_L289: 
L63: RAW_L290: Number of atoms                         .... 6
L64: RAW_L291: Number of degrees of freedom            .... 15
L65: RAW_L292: 
L66: RAW_L293: 
L67: RAW_L2
...CONTENT_TRUNCATED...
-------------
L76: RAW_L303:   C     -0.720000    0.000000    0.000000
L77: RAW_L304:   C      0.720000    0.000000    0.000000
L78: RAW_L305:   H     -1.250000    0.850000    0.350000

### E007 — S1 preparation geometry for conical-intersection searches
- [geometry] job=ORCA artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/remote/submissions/sub_2074f8123781/jobs/j
...CONTENT_TRUNCATED...
L10: H -1.32488605 0.88039339 -0.01824884
L11: H -1.27
...CONTENT_TRUNCATED...
L13: H 1.30200763 0.05421718 -0.91570173
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:79 ::
L73: RAW_L51810: Do Exchange                        ... YES
L74: RAW_L51811: Need Hartree-Fock Exchange         ... YES
L75: RAW_L51812: facj, facx
...CONTENT_TRUNCATED...
_L51832: 
L96: RAW_L51833: Using XC Grid                  ... (ORCA.grid_cpscf.tmp) 
L97: RAW_L51834: Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done

### E008 — Atom, torsion, and pyramidalization coordinate mapping
- [geometry] job=mecp_restart artifacts/inputs/mecp_restart.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/inputs/mecp_restart.xyz
L3: atom_count=6; f
...CONTENT_TRUNCATED...
L10: H -1.43403300 0.90480600 0.14902500
L11: H -1.42360400 -0.97369900 -0.07481700
L12: H 1.45818200 0.15518000 0.89754000
L13: H 1.41109500 -0.06592100 -0.97764400
- [geometry] job=ORCA artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/remote/submissions/sub_2074f8123781/jobs/jo
...CONTENT_TRUNCATED...
L10: H -1.32488605 0.88039339 -0.01824884
L11: H -1.27300381 -0.96237261 0.00416671
L12: H 1.29562416 0.03749532 0.92763910
L13: H 1.30200763 0.05421718 -0.91570173

### E009 — CAM-B3LYP/6-31G crossing-calculation settings
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:84 ::
L78: RAW_L51815: Triplet state                      ... NO
L79: RAW_L51816: Spin Flip                          ... YES
L80: RAW_L51817: CIS-vectors being read from
...CONTENT_TRUNCATED...
5: RAW_L51832: 
L96: RAW_L51833
...CONTENT_TRUNCATED...
rid  ... (ORCA.grho_cpscf0.tmp) done
- [orca_output] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out:4706 ::
L4704: RAW_L8769: Transforming coordinates:
L4705: RAW_L8770:  Iter   0:  RMS(Cart)=    0.0094708016 RMS(Int)=    0.0116525543
L4706: RAW_L8771: done
L4707: RAW_L8772: St
...CONTENT_TRUNCATED...
0.000166371
L4711: RAW_L8776: Ratio of predicted to observed change   ....     1.508853877
L4712: RAW_L8777: New trust radius                        ....     0.100000000

### E010 — SurfCrossOpt and S0/T1 crossing-optimizer settings
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:84 ::
L78: RAW_L51815: Triplet state                      ... NO
L79: RAW_L51816: Spin Flip                          ... YES
L80: RAW_L51817: CIS-vectors being read from        ...
...CONTENT_TRUNCATED...
L95: RAW_L51832: 
L96: RAW_L51833: Usin
...CONTENT_TRUNCATED...
... (ORCA.grho_cpscf0.tmp) done
- [orca_output] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out:4706 ::
L4704: RAW_L8769: Transforming coordinates:
L4705: RAW_L8770:  Iter   0:  RMS(Cart)=    0.0094708016 RMS(Int)=    0.0116525543
L4706: RAW_L8771: done
L4707: RAW_L8772: Storin
...CONTENT_TRUNCATED...
0.000166371
L4711: RAW_L8776: Ratio of predicted to observed change   ....     1.508853877
L4712: RAW_L8777: New trust radius                        ....     0.100000000

### E011 — Triplet-state specification in MECP inputs
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out#crossing@L220:77 ::
L71: RAW_L283:          *              Energy and Gradient with M =  1              *
L72: RAW_L284:          *************************************************************
L73:
...CONTENT_TRUNCATED...
------
L76: RAW_L288:   C     -0.837806   -0.031091    0.026973
L77: RAW_L289:   C      0.826165    0.010725   -0.021077
L78: RAW_L290:   H     -1.434033    0.904806    0.149025
- [geometry] job=mecp_restart artifacts/inputs/mecp_restart.xyz:4 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/inputs/mecp_restart.xyz
L3: atom_count=6; formula=C2H4;
...CONTENT_TRUNCATED...
-0.02107700
L10: H -1.43403300 0.90480600 0.14902500
L11: H -1.42360400 -0.97369900 -0.07481700
L12: H 1.45818200 0.15518000 0.89754000
L13: H 1.41109500 -0.06592100 -0.97764400

### E012 — S0/T1 crossing-search convergence and candidate records
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:84 ::
L78: RAW_L51815: Triplet state                      ... NO
L79: RAW_L51816: Spin Flip                          ... YES
L80: RAW_L51817: CIS-vectors being read from        ... ORCA
...CONTENT_TRUNCATED...
... 
L95: RAW_L51832: 
L96: RAW_L51833: Using XC Grid
...CONTENT_TRUNCATED...
o_cpscf0.tmp) done
- [orca_output] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out:4706 ::
L4704: RAW_L8769: Transforming coordinates:
L4705: RAW_L8770:  Iter   0:  RMS(Cart)=    0.0094708016 RMS(Int)=    0.0116525543
L4706: RAW_L8771: done
L4707: RAW_L8772: Storing new
...CONTENT_TRUNCATED...
....     0.000166371
L4711: RAW_L8776: Ratio of predicted to observed change   ....     1.508853877
L4712: RAW_L8777: New trust radius                        ....     0.100000000

### E013 — S1 preoptimization and state-preparation records
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:84 ::
L78: RAW_L51815: Triplet state                      ... NO
L79: RAW_L51816: Spin Flip                          ... YES
L80: RAW_L51817: CIS-vectors being read from
...CONTENT_TRUNCATED...
95: RAW_L51832: 
L96: RAW_L51833: Usi
...CONTENT_TRUNCATED...
ulating density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [geometry] job=ORCA artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.xyz:2 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074
...CONTENT_TRUNCATED...
367495
L10: H -1.32488605 0.88039339 -0.01824884
L11: H -1.27300381 -0.96237261 0.00416671
L12: H 1.29562416 0.03749532 0.92763910
L13: H 1.30200763 0.05421718 -0.91570173

### E014 — Singlet-state pairing in S0/S1 intersection inputs
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:84 ::
L78: RAW_L51815: Triplet state                      ... NO
L79: RAW_L51816: Spin Flip                          ... YES
L80: RAW_L51817: CIS-vectors being read from
...CONTENT_TRUNCATED...
95: RAW_L51832: 
L96: RAW_L51833: Us
...CONTENT_TRUNCATED...
id  ... (ORCA.grho_cpscf0.tmp) done
- [orca_output] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out:4706 ::
L4704: RAW_L8769: Transforming coordinates:
L4705: RAW_L8770:  Iter   0:  RMS(Cart)=    0.0094708016 RMS(Int)=    0.0116525543
L4706: RAW_L8771: done
L4707: RAW_L8772: Sto
...CONTENT_TRUNCATED...
0.000166371
L4711: RAW_L8776: Ratio of predicted to observed change   ....     1.508853877
L4712: RAW_L8777: New trust radius                        ....     0.100000000

### E015 — Spin-flip intersection attempts in the biradical region
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:84 ::
L78: RAW_L51815: Triplet state                      ... NO
L79: RAW_L51816: Spin Flip                          ... YES
L80: RAW_L51817: CIS-vectors being read from
...CONTENT_TRUNCATED...
RAW_L51832: 
L96: RAW_L
...CONTENT_TRUNCATED...
Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [geometry] job=ORCA artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.xyz:2 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/remote/submissions/sub_2074f8123781/jobs/job_2
...CONTENT_TRUNCATED...
495
L10: H -1.32488605 0.88039339 -0.01824884
L11: H -1.27300381 -0.96237261 0.00416671
L12: H 1.29562416 0.03749532 0.92763910
L13: H 1.30200763 0.05421718 -0.91570173

### E016 — Spin-flip reference, multiplicity, and root selections
- [orca_input] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/bundle/ORCA.inp:18 ::
L16:   MaxIter 200
L17: end
L18: * xyzfile 0 3 twisted_ethylene_90deg.xyz
- [orca_output] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out:4704 ::
L4702: RAW_L8695: ------------------------------------------------------------------------------
L4703: ...
L4704: RAW_L8769: Transforming coordinates:
L4705: RAW_L8
...CONTENT_TRUNCATED...
0103808
L4709: RAW_L8774: Previously predicted energy change      ....    -0.000110263
L4710: RAW_L8775: Actually observed energy change         ....     0.000166371

### E017 — Conical-intersection algorithms and tolerance settings
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:84 ::
L78: RAW_L51815: Triplet state                      ... NO
L79: RAW_L51816: Spin Flip                          ... YES
L80: RAW_L51817: CIS-vectors being read from
...CONTENT_TRUNCATED...
L5183
...CONTENT_TRUNCATED...
W_L51834: Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [geometry] job=ORCA artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.xyz:2 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/remote/submissions/sub_2074f8123781/jobs/
...CONTENT_TRUNCATED...
10: H -1.32488605 0.88039339 -0.01824884
L11: H -1.27300381 -0.96237261 0.00416671
L12: H 1.29562416 0.03749532 0.92763910
L13: H 1.30200763 0.05421718 -0.91570173

### E018 — S0/S1 crossing-search convergence and residual-gap records
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:84 ::
L78: RAW_L51815: Triplet state                      ... NO
L79: RAW_L51816: Spin Flip                          ... YES
L80: RAW_L51817: CIS-vectors being read from
...CONTENT_TRUNCATED...
95: RAW_L51832: 
L96: RAW_L51833: Us
...CONTENT_TRUNCATED...
id  ... (ORCA.grho_cpscf0.tmp) done
- [orca_output] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out:4706 ::
L4704: RAW_L8769: Transforming coordinates:
L4705: RAW_L8770:  Iter   0:  RMS(Cart)=    0.0094708016 RMS(Int)=    0.0116525543
L4706: RAW_L8771: done
L4707: RAW_L8772: Sto
...CONTENT_TRUNCATED...
0.000166371
L4711: RAW_L8776: Ratio of predicted to observed change   ....     1.508853877
L4712: RAW_L8777: New trust radius                        ....     0.100000000

### E019 — LR-TDDFT fallback rationale and attempt provenance
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:76 ::
L70: RAW_L51807: DFT-XC contribution needed         ... YES
L71: RAW_L51808: RI-approximation                   ... YES
L72: RAW_L51809: Do Coulomb
...CONTENT_TRUNCATED...
_L51834: Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [orca_output] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out:4701 ::
L4699: RAW_L8692:            ************************************************************
L4700: RAW_L8693: --------------------------------------------
...CONTENT_TRUNCATED...
er   0:  RMS(Cart)=    0.0094708016 RMS(Int)=    0.0116525543
L4706: RAW_L8771: done
L4707: RAW_L8772: Storing new coordinates                 .... done

### E020 — Gradient failures, state-tracking issues, and iteration limits
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9086bd44146c/jobs/job_9086bd44146c_001/downloaded/ORCA.out#crossing@L217:8 ::
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/remote/submissions/sub_9086bd44146c/jobs/job_9086bd44146c_001/downloaded/OR
...CONTENT_TRUNCATED...
L77: RAW_L286:      32.
...CONTENT_TRUNCATED...
1)           73.3104         0.266330   
- [orca_output] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_28a36f77c96d/jobs/job_28a36f77c96d_001/downloaded/ORCA.out:4669 ::
L4666: RAW_L8542: Total time for solving the CIS problem:     0.413sec
L4667: RAW_L8543: 
L4668: RAW_L8544: ------------------------------------
L4669: RAW_L8545: TD
...CONTENT_TRUNCATED...
---------------------------------------------
L4714: RAW_L8590:   0-1A  ->  1-1A    0.059863     482.8  20711.5   6.038312364   0.01993   0.11657  -0.05401  -0.05848

### E021 — MECP candidate geometry artifacts
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out#crossing@L220:68 ::
L62: RAW_L274: 
L63: RAW_L275: Number of atoms                         .... 6
L64: RAW_L276: Number of degrees of freedom            .... 15
L65: RAW_L277: 
L66: RAW_L278: 
L67: RAW_L279
...CONTENT_TRUNCATED...
---------------
L76: RAW_L288:   C     -0.837806   -0.031091    0.026973
L77: RAW_L289
...CONTENT_TRUNCATED...
904806    0.149025
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:118 ::
L114:   H           0.96761515904960     -0.10781128508595      0.84538121779113
L115:   H           0.91620717761836     -0.06409733670823     -0.92079946093177
L116: ```
L117: 
L118: *
...CONTENT_TRUNCATED...
WLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png

### E022 — S0/T1 energies and residual gap at the MECP candidate
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:79 ::
L73: RAW_L51810: Do Exchange                        ... YES
L74: RAW_L51811: Need Hartree-Fock Exchange         ... YES
L75: RAW_L51812: facj, facx
...CONTENT_TRUNCATED...
: RAW_L51832: 
L96: RAW_L51833: Using XC Grid
...CONTENT_TRUNCATED...
ing density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:118 ::
L114:   H           0.96761515904960     -0.10781128508595      0.84538121779113
L115:   H           0.91620717761836     -0.06409733670823     -0.92079946093177
L116: `
...CONTENT_TRUNCATED...
学/orca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png

### E023 — MECP residual-gap and convergence interpretation
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9086bd44146c/jobs/job_9086bd44146c_001/downloaded/ORCA.out#crossing@L217:8 ::
L2: Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/remote/submissions/sub_9086bd44146c/jobs/job_9086bd44146c_001/downloaded/ORCA.
...CONTENT_TRUNCATED...
L77: RAW_L286:      32. A(C   0,H
...CONTENT_TRUNCATED...
0,H   5,C   1)           73.3104         0.266330   
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:118 ::
L114:   H           0.96761515904960     -0.10781128508595      0.84538121779113
L115:   H           0.91620717761836     -0.06409733670823     -0.92079946093177
L116:
...CONTENT_TRUNCATED...
/orca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png

### E024 — S0/S1 intersection candidate geometry artifacts
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_5abd515456e3/jobs/job_5abd515456e3_001/downloaded/ORCA.out#crossing@L235:68 ::
L62: RAW_L289: 
L63: RAW_L290: Number of atoms                         .... 6
L64: RAW_L291: Number of degrees of freedom            .... 15
L65: RAW_L292: 
L66: RAW_L293: 
L67: RAW_L
...CONTENT_TRUNCATED...
------------
L76: RAW_L303:   C     -0.720000    0.000000    0.000000
L
...CONTENT_TRUNCATED...
0.850000    0.350000
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:105 ::
L99: | MAX gradient | 3.8715×10⁻⁴ | 3.0×10⁻⁴ | NO (close) |
L100: | RMS step | 3.6524×10⁻⁴ | 2.0×10⁻³ | YES |
L101: | MAX step | 6.9908×10⁻⁴ | 4.0×10⁻³ | YES |
L102: 
L103: > "The ste
...CONTENT_TRUNCATED...
xt states: 2-1A at 6.34 eV (f ≈ 0.015), 3-1A at 6.84 eV (f ≈ 0.036). The S₀/S₁ gap is **−1.01 meV (−8.15 cm⁻¹)**.
L119: 
L120: ---
L121: 
L122: ## Methodology & stability notes
L123: 

### E025 — S0/S1 energies and residual gap at the intersection candidate
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:78 ::
L72: RAW_L51809: Do Coulomb                         ... YES
L73: RAW_L51810: Do Exchange                        ... YES
L74: RAW_L51811: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
5: RAW_L51832: 
L96: RAW_L51833:
...CONTENT_TRUNCATED...
g density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:118 ::
L114:   H           0.96761515904960     -0.10781128508595      0.84538121779113
L115:   H           0.91620717761836     -0.06409733670823     -0.92079946093177
L116: ``
...CONTENT_TRUNCATED...
化学/orca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png

### E026 — Intersection residual-gap interpretation and candidate classification
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:79 ::
L73: RAW_L51810: Do Exchange                        ... YES
L74: RAW_L51811: Need Hartree-Fock Exchange         ... YES
L75: RAW_L51812: facj, facx
...CONTENT_TRUNCATED...
51832: 
L96: RAW_
...CONTENT_TRUNCATED...
834: Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:118 ::
L114:   H           0.96761515904960     -0.10781128508595      0.84538121779113
L115:   H           0.91620717761836     -0.06409733670823     -0.92079946093177
...CONTENT_TRUNCATED...
workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png

### E027 — Spin and electronic-state identification at crossing candidates
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:78 ::
L72: RAW_L51809: Do Coulomb                         ... YES
L73: RAW_L51810: Do Exchange                        ... YES
L74: RAW_L51811: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
_L51832:
...CONTENT_TRUNCATED...
Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:118 ::
L114:   H           0.96761515904960     -0.10781128508595      0.84538121779113
L115:   H           0.91620717761836     -0.06409733670823     -0.92079946093177
L1
...CONTENT_TRUNCATED...
a_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png

### E028 — Crossing geometries, torsion, and pyramidalization
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:67 ::
L61: RAW_L51798:                 *** TD-DFT GRADIENT CALCULATION INITIALIZED ***
L62: RAW_L51
...CONTENT_TRUNCATED...
... (ORCA.grid_cpscf.tmp) 
L97: RAW_L51834: Recalculating density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:118 ::
L114:   H           0.96761515904960     -0.10781128508595      0.84538121779113
L115:   H           0.91620717761836     -0.0640973367082
...CONTENT_TRUNCATED...
tputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png

### E029 — Linear-response, spin-flip, and multireference limitations
- [structured] job=ci_s0s1_sftda normal=True artifacts/remote/submissions/sub_2074f8123781/jobs/job_2074f8123781_001/downloaded/ORCA.out#excited_states@L51744:79 ::
L73: RAW_L51810: Do Exchange                        ... YES
L74: RAW_L51811: Need Hartree-Fock Exchange         ... YES
L75: RAW_L51812: facj, facx
...CONTENT_TRUNCATED...
W_L51832: 
L96: RAW_L51833:
...CONTENT_TRUNCATED...
calculating density on grid  ... (ORCA.grho_cpscf0.tmp) done
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:118 ::
L114:   H           0.96761515904960     -0.10781128508595      0.84538121779113
L115:   H           0.91620717761836     -0.06409733670823     -0.92079946093177
L11
...CONTENT_TRUNCATED...
ca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png

### E030 — Crossing outcome classification and raw-data provenance
- [structured] job=mecp_s0t1 normal=True artifacts/remote/submissions/sub_9c499995c00f/jobs/job_9c499995c00f_001/downloaded/ORCA.out#crossing@L220:77 ::
L71: RAW_L283:          *              Energy and Gradient with M =  1              *
L72: RAW_L284:          ********************************************
...CONTENT_T
...CONTENT_TRUNCATED...
5    0.010725   -0.021077
L78: RAW_L290:   H     -1.434033    0.904806    0.149025
- [final_report] job= session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21:118 ::
L114:   H           0.96761515904960     -0.10781128508595      0.84538121779113
L115:   H           0.91620717761836     -0.06409733670823     -0.9207994
...CONTENT_TRUNCATED...
_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/f9389ef7-8d11-47a0-a43b-624de9484b34.trajectory.jsonl#model.completed.1.assistantTexts.21
I don't have a shell/exec tool available in this environment (only the ORCA MCP tools and `read`). I'll present the complete report directly in my response, since that's what the user asked for ("Produce a Markdown report").

Here is the complete report:

---

# Twisted Ethylene (C₂H₄): S₀/T₁ MECP and S₀/S₁ Conical Intersection

**Method:** TDDFT/TDA with CAM-B3LYP/6-31G; spin-flip (SF) TDDFT used for the S₀/S₁ biradical region.
**Starting geometry:** 90°-twisted ethylene.
**Program:** ORCA 6.0.0.

## Summary of Results

| Stationary point | States | Method | Residual gap (Eh) | (eV) | (cm⁻¹) | Converged |
|---|---|---|---|---|---|---|
| S₀/T₁ MECP | S₀ / T₁ | CAM-B3LYP/6-31G `SurfCrossOpt` | −4.4573×10⁻⁵ | −0.00121 | −9.78 | YES |
| S₀/S₁ CI | S₀ / S₁ | SF-TDDFT (CAM-B3LYP) `CI-OPT` | −3.7124×10⁻⁵ | −0.00101 | −8.15 | YES |

Both optimizations terminated normally (exit code 0) and signaled convergence.

---

## (i) S₀/T₁ Minimum-Energy Crossing Point (MECP)

**Input (`mecp_s0t1.inp`, final restart):**

```
! CAM-B3LYP 6-31G TightSCF SurfCrossOpt
%mecp
  SurfCrossOpt true
  Mult 3
end
%geom
  MaxIter 200
end
* xyzfile 0 1 mecp_restart.xyz
```

**Convergence (final cycle):**

| Item | Value | Tolerance | Converged |
|---|---|---|---|
| Energy change | −2.5410×10⁻⁵ | 5.0×10⁻⁶ | NO (close) |
| **E diff. (SC)** | **−4.4573×10⁻⁵** | 1.0×10⁻⁴ | **YES** |
| RMS gradient | 3.7361×10⁻⁵ | 1.0×10⁻⁴ | YES |
| MAX gradient | 7.4167×10⁻⁵ | 3.0×10⁻⁴ | YES |
| RMS step |
...CONTENT_TRUNCATED...
0823     -0.92079946093177
```

**Electronic structure:** Reference S₀ energy E = −78.350443602972 Eh; the lowest "excited" state (1-1A) lies at **~0.0002–0.0011 eV above S₀** (oscillator strength ~10⁻⁷) — degenerate with the ground state, the signature of the S₀/S₁ conical intersection. Next states: 2-1A at 6.34 eV (f ≈ 0.015), 3-1A at 6.84 eV (f ≈ 0.036). The S₀/S₁ gap is **−1.01 meV (−8.15 cm⁻¹)**.

---

## Methodology & stability notes

- **Spin-flip TDDFT** was required for a stable, spin-pure description of the open-shell biradical singlet near the CI, since closed-shell RHF/TDDFT is unstable in the 90°-twisted region (triplet instability / double-excitation character).
- **S₀/T₁ MECP** was located with ORCA's built-in surface-crossing optimizer (`%mecp SurfCrossOpt`), relaxing the energy gap to <1.5 meV along the seam.
- Multiple early attempts failed with CIS/TDDFT input-check errors (exit codes 3, 10, 50); these were resolved by adopting the SF-TDA and `SurfCrossOpt`/`CI-OPT` keyword combinations above.

---

**Representative structures:**

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/mecp_s0t1_geometry_optimized_structure_avogadro.png

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/images/ci_s0s1_geometry_optimized_structure_avogadro.png
