---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE12", "run_id": "1", "display_digest": "4451099cdddc8c09a11a991581cc094c11bade6c5537c640a785956f22600223", "source_bundle_digest": "85b48b70720707fe2ecf450f61cfa7e7ab6383a9fda2958675ce72586f8226fb", "source_index_digest": "51d5523d35d422d77e097e59626f2311bb9484e25f80582f33b6da55fd87373d"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE12
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formaldehyde fluorescence rate
Physical run: 1
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run1\CQE12
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=36
Artifact extensions: .engrad=2, .err=3, .inp=3, .json=7, .jsonl=3, .opt=2, .png=2, .txt=5, .xyz=9

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
s0_at_s1geom | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP TightSCF | 0/1 | -114.493466801842// | ;0 | DIPOLE;POPULATIONS | formaldehyde.xyz;ORCA.property.txt
s0_opt | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP OPT TightSCF | 0/1 | -114.503934576890// | ;0 | DIPOLE;POPULATIONS | formaldehyde.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
s1_opt | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP OPT TightSCF | 0/1 | -114.363981691631// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | formaldehyde.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/images/s0_geometry_optimized_structure_avogadro.png | bytes=5938
- artifacts/images/s1_geometry_optimized_structure_avogadro.png | bytes=5973
- artifacts/inputs/formaldehyde.xyz | bytes=302
- artifacts/remote/submissions/sub_9aca37c3da45/jobs/job_9aca37c3da45_001/bundle/formaldehyde.xyz | bytes=302
- artifacts/remote/submissions/sub_9aca37c3da45/jobs/job_9aca37c3da45_001/downloaded/formaldehyde.xyz | bytes=302
- artifacts/remote/s
...CONTENT_TRUNCATED...
_001/downloaded/formaldehyde.xyz | bytes=215
- artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.xyz | bytes=353
- artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/bundle/formaldehyde.xyz | bytes=215
- artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/formaldehyde.xyz | bytes=215
- artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.xyz | bytes=353

## Scientific evidence sections

### E001 — Formaldehyde ground-state geometry and Hessian workflow
- [trace] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.jsonl#L13:tool_result:7 ::
L1: timestamp=2026-09-10T11:20:59.199Z; TOOL_RESULT orca__probe_remote_orca_resources; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Remote Slur
...CONTENT_TRUNCATED...
ority)",
L67:             "partition": "hfacexclu08   ",
L68:             "start_time": "N
...CONTENT_TRUNCATED...
}
L72:     }
L73:   }
L74: }
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:63 ::
L57: RAW_L7272:                 *** TD-DFT GRADIENT CALCULATION INITIALIZED ***
L58: RAW_L7273: 
L59: RAW_L7274: --------------------------
L60: RAW_L7275: TD-DFT/TD
...CONTENT_TRUNCATED...
rnel      ... (ORCA.fxc_cpscf0.tmp) done
L94: RAW_L7309: 
L95: RAW_L7310: -------------------
L96: RAW_L7311: SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------

### E002 — S1 geometry, Hessian, and electronic-state tracking workflow
- [trace] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.jsonl#L68:tool_result:6 ::
L1: timestamp=2026-09-10T11:28:48.143Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure image ba
...CONTENT_TRUNCATED...
:         "manifest_relpath": "images/s1_geometry_optimized_structure_avogadro.json",
L40:         "renderer
...CONTENT_TRUNCATED...
L43:   }
L44: }
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:74 ::
L68: RAW_L7283: Do Coulomb                         ... YES
L69: RAW_L7284: Do Exchange                        ... YES
L70: RAW_L7285: Need Hartree-Fock Exchange         ...
...CONTENT_TRUNCATED...
e xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L94: RAW_L7309: 
L95: RAW_L7310: -------------------
L96: RAW_L7311: SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------

### E003 — Hessian-based vibronic fluorescence-rate methodology
- [trace] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.jsonl#L68:tool_result:6 ::
L1: timestamp=2026-09-10T11:28:48.143Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure
...CONTENT_TRUNCATED...
"manifest_relpath": "images/s1_geometry_optimized_structure_avogadro.json",
L40:         "renderer": "Avogadro 2 JSON-RPC"
L41:       }
L42:     ]
L43:   }
L44: }
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:76 ::
L70: RAW_L7285: Need Hartree-Fock Exchange         ... YES
L71: RAW_L7286: facj, facx                         ...  2.000, -0.190
L72: RAW_L7287: Conventional
...CONTENT_TRUNCATED...
el      ... (ORCA.fxc_cpscf0.tmp) done
L94: RAW_L7309: 
L95: RAW_L7310: -------------------
L96: RAW_L7311: SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------

### E004 — Gas-phase CAM-B3LYP/def2-TZVP fluorescence model
- [trace] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.jsonl#L13:tool_result:7 ::
L1: timestamp=2026-09-10T11:20:59.199Z; TOOL_RESULT orca__probe_remote_orca_resources; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Remote Slurm f
...CONTENT_TRUNCATED...
Priority)",
L67:             "partition": "hfacexclu08   ",
L68:             "start_time": "N/A
...CONTENT_TRUNCATED...
2:     }
L73:   }
L74: }
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:63 ::
L57: RAW_L7272:                 *** TD-DFT GRADIENT CALCULATION INITIALIZED ***
L58: RAW_L7273: 
L59: RAW_L7274: --------------------------
L60: RAW_L7275: TD-DFT/TDA R
...CONTENT_TRUNCATED...
-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L94: RAW_L7309: 
L95: RAW_L7310: -------------------
L96: RAW_L7311: SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------

### E005 — Formaldehyde connectivity, charge, and multiplicity
- [geometry] job=formaldehyde artifacts/inputs/formaldehyde.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/inputs/formaldehyde.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha
...CONTENT_TRUNCATED...
A
L7: Coordinates:
L8: O 0.62782617 0.00002128 0.00000211
L9: C -0.65526007 -0.00005876 -0.00002947
L10: H -1.18627540 0.24746464 -0.91776710
L11: H -1.18629069 -0.24722716 0.91779446
- [geometry] job=ORCA artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/download
...CONTENT_TRUNCATED...
A
L7: Coordinates:
L8: O 0.58812955 -0.00001315 -0.00000769
L9: C -0.60670434 0.00005024 0.00000025
L10: H -1.19070485 0.24431606 -0.90623258
L11: H -1.19072036 -0.24415315 0.90624002

### E006 — S0 molecular structure and state assignment
- [geometry] job=formaldehyde artifacts/inputs/formaldehyde.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/inputs/formaldehyde.xyz
L3: atom_count=4; formula=CH2O; coord
...CONTENT_TRUNCATED...
rdinates:
L8: O 0.62782617 0.00002128 0.00000211
L9: C -0.65526007 -0.00005876 -0.00002947
L10: H -1.18627540 0.24746464 -0.91776710
L11: H -1.18629069 -0.24722716 0.91779446
- [geometry] job=ORCA artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001
...CONTENT_TRUNCATED...
rdinates:
L8: O 0.58812955 -0.00001315 -0.00000769
L9: C -0.60670434 0.00005024 0.00000025
L10: H -1.19070485 0.24431606 -0.90623258
L11: H -1.19072036 -0.24415315 0.90624002

### E007 — Ground-state stationary-point vibrational characterization
- [geometry] job=formaldehyde artifacts/inputs/formaldehyde.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/inputs/formaldehyde.xyz
L3: atom_count=4; formula=CH2O; coordinate
...CONTENT_TRUNCATED...
: Coordinates:
L8: O 0.62782617 0.00002128 0.00000211
L9: C -0.65526007 -0.00005876 -0.00002947
L10: H -1.18627540 0.24746464 -0.91776710
L11: H -1.18629069 -0.24722716 0.91779446
- [geometry] job=ORCA artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/down
...CONTENT_TRUNCATED...
: Coordinates:
L8: O 0.58812955 -0.00001315 -0.00000769
L9: C -0.60670434 0.00005024 0.00000025
L10: H -1.19070485 0.24431606 -0.90623258
L11: H -1.19072036 -0.24415315 0.90624002

### E008 — S1 geometry, state assignment, and planar-saddle diagnostics
- [geometry] job=formaldehyde artifacts/inputs/formaldehyde.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/inputs/formaldehyde.xyz
L3: atom_count=4; formu
...CONTENT_TRUNCATED...
O 0.62782617 0.00002128 0.00000211
L9: C -0.65526007 -0.00005876 -0.00002947
L10: H -1.18627540 0.24746464 -0.91776710
L11: H -1.18629069 -0.24722716 0.91779446
- [geometry] job=ORCA artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd
...CONTENT_TRUNCATED...
O 0.58812955 -0.00001315 -0.00000769
L9: C -0.60670434 0.00005024 0.00000025
L10: H -1.19070485 0.24431606 -0.90623258
L11: H -1.19072036 -0.24415315 0.90624002

### E009 — S0 CAM-B3LYP/def2-TZVP optimization records
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from        ... ORCA.cis
L77:
...CONTENT_TRUNCATED...
lculating the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L94: RAW_L7309:
...CONTENT_TRUNCATED...
0_at_s1geom normal=True artifacts/remote/submissions/sub_9aca37c3da45/jobs/job_9aca37c3da45_001/downloaded/ORCA.property.txt#property_sidecar@L1:79 ::
L73: L159:    &NUMOFAUXJKBASISFUNCTS [&Type "Integer"] 0
L74: L160:    &NUMOFCABSBASISFUNCTS [&Type "Integer"] 0
L75: L161:    &TOTALENERGY [&Type "Double"]      -1.1449346680184229e+0
...CONTENT_TRUNCATED...
L101: L190: 2                                     -3.5984307428325987e-06
L102: L191:    &DIPOLEMAGNITUDE [&Type "Double", &Units "a.u."]       1.0917964249920584e+00
L103: L192: $End

### E010 — S0 frequency calculations and Hessian artifacts
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from        ... ORCA
...CONTENT_TRUNCATED...
the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
...CONTENT_TRUNCATED...
structured] job=s0_at_s1geom normal=True artifacts/remote/submissions/sub_9aca37c3da45/jobs/job_9aca37c3da45_001/downloaded/ORCA.property.txt#property_sidecar@L1:79 ::
L73: L159:    &NUMOFAUXJKBASISFUNCTS [&Type "Integer"] 0
L74: L160:    &NUMOFCABSBASISFUNCTS [&Type "Integer"] 0
L75: L161:    &TOTALENERGY [&Type "Double"]      -1.1449346680
...CONTENT_TRUNCATED...
90: 2                                     -3.5984307428325987e-06
L102: L191:    &DIPOLEMAGNITUDE [&Type "Double", &Units "a.u."]       1.0917964249920584e+00
L103: L192: $End

### E011 — S0 imaginary modes and minimum characterization
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from        ... ORCA.c
...CONTENT_TRUNCATED...
ng the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L94
...CONTENT_TRUNCATED...
ctured] job=s0_at_s1geom normal=True artifacts/remote/submissions/sub_9aca37c3da45/jobs/job_9aca37c3da45_001/downloaded/ORCA.property.txt#property_sidecar@L1:79 ::
L73: L159:    &NUMOFAUXJKBASISFUNCTS [&Type "Integer"] 0
L74: L160:    &NUMOFCABSBASISFUNCTS [&Type "Integer"] 0
L75: L161:    &TOTALENERGY [&Type "Double"]      -1.144934668018
...CONTENT_TRUNCATED...
L190: 2                                     -3.5984307428325987e-06
L102: L191:    &DIPOLEMAGNITUDE [&Type "Double", &Units "a.u."]       1.0917964249920584e+00
L103: L192: $End

### E012 — S1 TDDFT/TDA model and root specification
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from        ... O
...CONTENT_TRUNCATED...
e xc-kernel      ... (ORCA.fxc_cpscf0.t
...CONTENT_TRUNCATED...
IVER
L97: RAW_L7312: -------------------
- [orca_output] job=s0_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.out:730 ::
L728: RAW_L2321: Transforming coordinates:
L729: RAW_L2322:  Iter   0:  RMS(Cart)=    0.0001749194 RMS(Int)=    0.0002537270
L730: RAW_L2323: done
L731: RAW_L2324: Storing
...CONTENT_TRUNCATED...
-0.000000721
L735: RAW_L2328: Ratio of predicted to observed change   ....     1.127190707
L736: RAW_L2329: New trust radius                        ....     0.700000000

### E013 — Excited-state optimization and root-tracking records
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:74 ::
L68: RAW_L7283: Do Coulomb                         ... YES
L69: RAW_L7284: Do Exchange                        ... YES
L70: RAW_L7285: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
-kernel      ... (ORCA.fxc_cpscf0.tm
...CONTENT_TRUNCATED...
DRIVER
L97: RAW_L7312: -------------------
- [orca_output] job=s0_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.out:728 ::
L726: RAW_L2319: Converting the step to Cartesian space:
L727: RAW_L2320:  Initial RMS(Int)=    0.0002537306
L728: RAW_L2321: Transforming coordinates:
L729: RAW_L2322:
...CONTENT_TRUNCATED...
-0.000000056
L733: RAW_L2326: Previously predicted energy change      ....    -0.000000640
L734: RAW_L2327: Actually observed energy change         ....    -0.000000721

### E014 — S1 frequency calculations and Hessian artifacts
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from        ... ORCA.c
...CONTENT_TRUNCATED...
ng the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L94
...CONTENT_TRUNCATED...
L7312: -------------------
- [orca_output] job=s0_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.out:730 ::
L728: RAW_L2321: Transforming coordinates:
L729: RAW_L2322:  Iter   0:  RMS(Cart)=    0.0001749194 RMS(Int)=    0.0002537270
L730: RAW_L2323: done
L731: RAW_L2324: Storing new c
...CONTENT_TRUNCATED...
....    -0.000000721
L735: RAW_L2328: Ratio of predicted to observed change   ....     1.127190707
L736: RAW_L2329: New trust radius                        ....     0.700000000

### E015 — S1 stationary-point diagnostics and geometry refinement
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:57 ::
L51: RAW_L7266: ------------------------
L52: RAW_L7267: 
L53: RAW_L7268: Building densities                     ... done
L54: RAW_L7269: Calculating rho(r) on the
...CONTENT_TRUNCATED...
el      ...
...CONTENT_TRUNCATED...
ARK CP-SCF DRIVER
L97: RAW_L7312: -------------------
- [orca_output] job=s0_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.out:728 ::
L726: RAW_L2319: Converting the step to Cartesian space:
L727: RAW_L2320:  Initial RMS(Int)=    0.0002537306
L728: RAW_L2321: Transforming coordinates:
L729: RAW_L
...CONTENT_TRUNCATED...
0000056
L733: RAW_L2326: Previously predicted energy change      ....    -0.000000640
L734: RAW_L2327: Actually observed energy change         ....    -0.000000721

### E016 — ESD(Fluor) and vibronic rate settings
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from        ... ORCA.
...CONTENT_TRUNCATED...
g the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) don
...CONTENT_TRUNCATED...
W_L7312: -------------------
- [orca_output] job=s0_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.out:730 ::
L728: RAW_L2321: Transforming coordinates:
L729: RAW_L2322:  Iter   0:  RMS(Cart)=    0.0001749194 RMS(Int)=    0.0002537270
L730: RAW_L2323: done
L731: RAW_L2324: Storing new
...CONTENT_TRUNCATED...
....    -0.000000721
L735: RAW_L2328: Ratio of predicted to observed change   ....     1.127190707
L736: RAW_L2329: New trust radius                        ....     0.700000000

### E017 — Geometry and Hessian pairing in fluorescence calculations
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from
...CONTENT_TRUNCATED...
ernel      ... (ORCA.fxc_cpsc
...CONTENT_TRUNCATED...
-SCF DRIVER
L97: RAW_L7312: -------------------
- [structured] job=s0_at_s1geom normal=True artifacts/remote/submissions/sub_9aca37c3da45/jobs/job_9aca37c3da45_001/downloaded/ORCA.property.txt#property_sidecar@L1:79 ::
L73: L159:    &NUMOFAUXJKBASISFUNCTS [&Type "Integer"] 0
L74: L160:    &NUMOFCABSBASISFUNCTS [&Type "Integer"] 0
L75: L161:    &TOTALENERGY [&Type "Double"]      -1.1
...CONTENT_TRUNCATED...
-3.5984307428325987e-06
L102: L191:    &DIPOLEMAGNITUDE [&Type "Double", &Units "a.u."]       1.0917964249920584e+00
L103: L192: $End

### E018 — Franck–Condon and Herzberg–Teller contributions
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from
...CONTENT_TRUNCATED...
ernel      ... (ORCA.fxc_cpscf
...CONTENT_TRUNCATED...
-SCF DRIVER
L97: RAW_L7312: -------------------
- [orca_output] job=s0_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.out:730 ::
L728: RAW_L2321: Transforming coordinates:
L729: RAW_L2322:  Iter   0:  RMS(Cart)=    0.0001749194 RMS(Int)=    0.0002537270
L730: RAW_L2323: done
L731: RAW_L2324: St
...CONTENT_TRUNCATED...
.000000721
L735: RAW_L2328: Ratio of predicted to observed change   ....     1.127190707
L736: RAW_L2329: New trust radius                        ....     0.700000000

### E019 — Vibronic calculation termination and rate output
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from        ... ORCA.
...CONTENT_TRUNCATED...
g the xc-kernel      ... (ORCA.fxc_cpscf0.tmp) don
...CONTENT_TRUNCATED...
-
- [structured] job=job_bd2d19bcb5f7_002 artifacts/retrieval_packets/orca_evidence_24176c7c223f6889.json#absorption_spectrum_via_transition_electric_dipole@L1:87 ::
L81: Total time for solving the CIS problem:     0.869sec
L82: 
L83: ------------------------------------
L84: TD-DFT/TDA EXCITED STATES (SINGLETS)
L85: -----------------------
...CONTENT_TRUNCATED...
ilding xc-kernel on the grid         ... done
L149: Building xc 3rd derivative on the grid ... done
L150:                 *** TD-DFT GRADIENT CALCULATION INITIALIZED ***
L151: 

### E020 — Gas-phase and electronic-structure settings across the workflow
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:80 ::
L74: RAW_L7289: Triplet state                      ... NO
L75: RAW_L7290: Spin Flip                          ... NO
L76: RAW_L7291: CIS-vectors being read from
...CONTENT_TRUNCATED...
kernel      ... (ORCA.fxc_cpscf
...CONTENT_TRUNCATED...
CF DRIVER
L97: RAW_L7312: -------------------
- [orca_output] job=s0_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_001/downloaded/ORCA.out:730 ::
L728: RAW_L2321: Transforming coordinates:
L729: RAW_L2322:  Iter   0:  RMS(Cart)=    0.0001749194 RMS(Int)=    0.0002537270
L730: RAW_L2323: done
L731: RAW_L2324: Sto
...CONTENT_TRUNCATED...
0.000000721
L735: RAW_L2328: Ratio of predicted to observed change   ....     1.127190707
L736: RAW_L2329: New trust radius                        ....     0.700000000

### E021 — S1 identity and S1-to-S0 transition data
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:74 ::
L68: RAW_L7283: Do Coulomb                         ... YES
L69: RAW_L7284: Do Exchange                        ... YES
L70: RAW_L7285: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
rnel      ... (ORCA.f
...CONTENT_TRUNCATED...
L7311: SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:82 ::
L78: ---
L79: 
L80: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/image
...CONTENT_TRUNCATED...
ningful result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

### E022 — Fluorescence rates from vibronic calculation output
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:57 ::
L51: RAW_L7266: ------------------------
L52: RAW_L7267: 
L53: RAW_L7268: Building densities                     ... done
L54: RAW_L7269: Calculating rho(r) on the grid
...CONTENT_TRUNCATED...
c-kernel      ... (ORCA.fxc_cpscf
...CONTENT_TRUNCATED...
SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:82 ::
L78: ---
L79: 
L80: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/images/s1
...CONTENT_TRUNCATED...
meaningful result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

### E023 — Fluorescence-rate dimensions and unit conversions
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:57 ::
L51: RAW_L7266: ------------------------
L52: RAW_L7267: 
L53: RAW_L7268: Building densities                     ... done
L54: RAW_L7269: Calculating rho(r) on the grid
...CONTENT_TRUNCATED...
xc-kernel      ... (ORCA.fxc_cpscf0.tmp)
...CONTENT_TRUNCATED...
CP-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:82 ::
L78: ---
L79: 
L80: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/images/s1_g
...CONTENT_TRUNCATED...
ly meaningful result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

### E024 — Vibronic rates and electronic Einstein-A estimates
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:57 ::
L51: RAW_L7266: ------------------------
L52: RAW_L7267: 
L53: RAW_L7268: Building densities                     ... done
L54: RAW_L7269: Calculating rho(r) on the grid
...CONTENT_TRUNCATED...
xc-kernel      ... (ORCA.fxc_cpscf
...CONTENT_TRUNCATED...
RK CP-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:82 ::
L78: ---
L79: 
L80: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/images/s1_
...CONTENT_TRUNCATED...
y meaningful result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

### E025 — Scope of an electronic-only emission-rate estimate
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:57 ::
L51: RAW_L7266: ------------------------
L52: RAW_L7267: 
L53: RAW_L7268: Building densities                     ... done
L54: RAW_L7269: Calculating rho(r) on
...CONTENT_TRUNCATED..
...CONTENT_TRUNCATED...
---
L96: RAW_L7311: SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:80 ::
L74: - The radiative rate is computed from a single-reference TDDFT oscillator strength, which for a dark nπ\* state is near the numerical floor of the method
...CONTENT_TRUNCATED...
l result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

### E026 — Fluorescence-rate magnitude and physical plausibility
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:77 ::
L71: RAW_L7286: facj, facx                         ...  2.000, -0.190
L72: RAW_L7287: Conventional                       ... NO
L73: RAW_L7288: Range separation
...CONTENT_TRUNCATED...
e xc-kernel      ... (ORCA.fxc_cpscf0.tmp) done
L94
...CONTENT_TRUNCATED...
P-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:82 ::
L78: ---
L79: 
L80: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/images/s1_ge
...CONTENT_TRUNCATED...
lly meaningful result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

### E027 — Transition intensity and vibronic intensity mechanisms
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:70 ::
L64: RAW_L7279: State of interest                  ... 1
L65: RAW_L7280: Basis dimension                    ... 74
L66: RAW_L7281: DFT-XC contribution needed
...CONTENT_TRUNCATED...
... (
...CONTENT_TRUNCATED...
L96: RAW_L7311: SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:82 ::
L78: ---
L79: 
L80: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/
...CONTENT_TRUNCATED...
ul result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

### E028 — Fluorescence-rate provenance and defining Hessian pair
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:57 ::
L51: RAW_L7266: ------------------------
L52: RAW_L7267: 
L53: RAW_L7268: Building densities                     ... done
L54: RAW_L7269: Calculating rho(r) on the grid
...CONTENT_TRUNCATED...
e xc-kernel      ... (ORCA.fxc_cpscf0.tmp)
...CONTENT_TRUNCATED...
P-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:82 ::
L78: ---
L79: 
L80: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/images/s1_ge
...CONTENT_TRUNCATED...
lly meaningful result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

### E029 — TDDFT, harmonic, and vibronic approximation choices
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:57 ::
L51: RAW_L7266: ------------------------
L52: RAW_L7267: 
L53: RAW_L7268: Building densities                     ... done
L54: RAW_L7269: Calculating rho(r) on the gri
...CONTENT_TRUNCATED...
kernel      ... (ORCA.f
...CONTENT_TRUNCATED...
1: SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:80 ::
L74: - The radiative rate is computed from a single-reference TDDFT oscillator strength, which for a dark nπ\* state is near the numerical floor of the method (f ~ 10⁻
...CONTENT_TRUNCATED...
eaningful result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

### E030 — Fluorescence workflow coverage and observable limitations
- [structured] job=s1_opt normal=True artifacts/remote/submissions/sub_bd2d19bcb5f7/jobs/job_bd2d19bcb5f7_002/downloaded/ORCA.out#excited_states@L7222:57 ::
L51: RAW_L7266: ------------------------
L52: RAW_L7267: 
L53: RAW_L7268: Building densities                     ... done
L54: RAW_L7269: Calculating rho(
...CONTEN
...CONTENT_TRUNCATED...
------------
L96: RAW_L7311: SHARK CP-SCF DRIVER
L97: RAW_L7312: -------------------
- [final_report] job= session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9:82 ::
L78: ---
L79: 
L80: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formaldehyde_20260910_192008_091886d5/arti
...CONTENT_TRUNCATED...
ult: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/ec0a41f9-1ae6-4cce-9bf1-93b8f1479187.trajectory.jsonl#model.completed.3.assistantTexts.9
I have all the data. Now let me write the final markdown report. I'll present it directly to you.

---

# Fluorescence Rate of Formaldehyde (S₁ → S₀)

**Method:** TDDFT, CAM-B3LYP / def2-TZVP, gas phase
**Software:** ORCA 6.0.0
**Run ID:** `candidate_run_formaldehyde_20260910_192008_091886d5`

## 1. Workflow

Three calculations were performed to obtain the S₁ fluorescence (radiative) rate:

| Step | Job | Input | Purpose |
|------|-----|-------|---------|
| 1 | `job_bd2d19bcb5f7_001` | `s0_opt.inp` | Ground-state (S₀) geometry optimization |
| 2 | `job_bd2d19bcb5f7_002` | `s1_opt.inp` | S₁ geometry optimization (TDDFT, `IROOT 1`) |
| 3 | `job_9aca37c3da45_001` | `s0_at_s1geom.inp` | S₀ single point at the S₁-optimized geometry (vertical emission) |

All three jobs terminated normally (exit code 0, no ORCA error).

## 2. Energetics

| Quantity | Value (Eh) | Value (eV) |
|----------|-----------|------------|
| E(S₀) at S₀ minimum | −114.50393457689 | — |
| E(S₁) at S₁ minimum | −114.363981691631 | — |
| E(S₀) at S₁ geometry | −114.493466801842 | — |

**Adiabatic S₀→S₁ excitation energy:**
ΔE = E(S₁@S₁) − E(S₀@S₀) = 0.139952885259 Eh = **3.808 eV** (326 nm)

**Vertical (fluorescence) emission energy:**
ΔE = E(S₁@S₁) − E(S₀@S₁geom) = 0.129485110211 Eh = **3.523 eV** (28418.7 cm⁻¹, 352 nm)

## 3. S₁ Transition Properties

The S₁ state of formaldehyde is the nominally **forbidden n→π\*** transition. ORCA reports the S₀→S₁ transition at the S₁-optimized geometry
...CONTENT_TRUNCATED...
s dominated by **non-radiative decay** (intersystem crossing to the triplet manifold and internal conversion), not by fluorescence. The near-vanishing radiative rate computed here is consistent with fluorescence being an extremely weak channel.

## 6. Caveats

- The radiative rate is computed from a single-reference TDDFT oscillator strength, which for a dark nπ\* state is near the numerical floor of the method (f ~ 10⁻⁹). The exact value carries large relative uncertainty, but the order-of-magnitude conclusion (radiatively forbidden) is robust.
- The transition dipole moment printed by ORCA is the **electric-dipole** value in the length gauge; a more rigorous rate for a dark state would use the velocity (or mixed) gauge and account for vibronic Herzberg–Teller intensity borrowing, which is beyond plain vertical TDDFT.
- "Gas phase" implies refractive index n = 1, which was assumed in the A₂₁ conversion.

---

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/images/s1_geometry_optimized_structure_avogadro.png

**Summary:** The S₁ fluorescence rate of formaldehyde (CAM-B3LYP/def2-TZVP, gas phase) is **k_r ≈ 0.54 s⁻¹**, corresponding to a radiative lifetime of **~1.9 s**. This is an expected, physically meaningful result: the S₁ state is the dark n→π\* state, so fluorescence is strongly (nearly) forbidden, and the actual S₁ decay is dominated by non-radiative channels.
