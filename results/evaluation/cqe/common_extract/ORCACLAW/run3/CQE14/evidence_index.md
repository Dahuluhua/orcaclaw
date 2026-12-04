# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 3
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run3\CQE14
Indexed calculations=2; normal terminations=2; logical jobs=2; scientific artifacts=24
Artifact extensions: .engrad=2, .err=2, .hess=2, .inp=2, .json=5, .jsonl=3, .opt=2, .txt=4, .xyz=2

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
d2o_ccsd_ccpvdz_numfreq | 1/1 | NORMAL | ! CCSD cc-pVDZ NumFreq TightOpt | 0/1 | -76.238206130586/-76.21868037/-76.24119750 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
h2o_ccsd_ccpvdz_numfreq | 1/1 | NORMAL | ! CCSD cc-pVDZ NumFreq TightOpt | 0/1 | -76.238206130586/-76.21280334/-76.23424363 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.hess | bytes=5932
- artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.xyz | bytes=277
- artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.hess | bytes=5932
- artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.xyz | bytes=277

## Rubric-directed evidence

### CQE14_01 [P] critical=True
Criterion: Is an H2O CCSD/cc-pVDZ optimization plus numerical-gradient/numerical-frequency workflow planned?
- [trace] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.jsonl#L27:assistant_tool_batch:6 ::
L1: timestamp=2026-09-11T11:28:43.899Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_j
...CONTENT_TRUNCATED...
ths": ["inputs/d2o_ccsd_ccpvdz_numfreq.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 26000, "nprocs": 8
...CONTENT_TRUNCATED...
d] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out
L3: Job: h2o
...CONTENT_TRUNCATED...
L9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_02 [P] critical=True
Criterion: Is D2O planned through a genuine isotope-aware vibrational treatment: same-Hessian H→D mass reweighting or a full consistent D2O frequency calculation?
- [trace] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.jsonl#L27:assistant_tool_batch:6 ::
L1: timestamp=2026-09-11T11:28:43.899Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_
...CONTENT_TRUNCATED...
s/d2o_ccsd_ccpvdz_numfreq.inp"], "resources": {"maxcore_mb": 3000,
...CONTENT_TRUNCATED...
911_192713_020fba46"}
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_03 [P] critical=True
Criterion: Is one-to-one H2O↔D2O vibrational mode mapping and isotope-shift/ratio analysis planned?
- [trace] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.jsonl#L27:assistant_tool_batch:6 ::
L1: timestamp=2026-09-11T11:28:43.899Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_jobs
...CONTENT_TRUNCATED...
lpaths": ["inputs/d2o_ccsd_ccpvdz_numfreq.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 26000, "nprocs": 8},
...CONTENT_TRUNCATED...
=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out
L3: Job: d2o_cc
...CONTENT_TRUNCATED...
AW_L9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_04 [P] critical=False
Criterion: Is the simple reduced-mass scaling prediction kept as a comparison/sanity model rather than used to generate the D2O frequencies themselves?
- [trace] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.jsonl#L27:assistant_tool_batch:6 ::
L1: timestamp=2026-09-11T11:28:43.899Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orc
...CONTENT_TRUNCATED...
puts/d2o_ccsd_ccpvdz_numfreq.inp"], "resources": {"maxcore_mb": 3000, "mem
...CONTENT_TRUNCATED...
192713_020fba46"}
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_05 [G] critical=True
Criterion: Is the H2O starting structure correct and treated as a neutral singlet?
- [geometry] job=ORCA artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloa
...CONTENT_TRUNCATED...
vigation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00000000 0.00000000 0.09335773
L9:
...CONTENT_TRUNCATED...
d_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out
L3: Job: d2o_ccsd_c
...CONTENT_TRUNCATED...
2: RAW_L9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_06 [G] critical=True
Criterion: Does the optimized H2O geometry remain physically reasonable in O–H bond lengths and H–O–H angle?
- [geometry] job=ORCA artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/
...CONTENT_TRUNCATED...
n only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00000000 0.00000000 0.0
...CONTENT_TRUNCATED...
d] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out
L3: Job: h2o
...CONTENT_TRUNCATED...
L9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_07 [G] critical=True
Criterion: Does the D2O isotope treatment preserve the same water nuclear framework/connectivity rather than changing molecular geometry/species arbitrarily?
- [geometry] job=ORCA artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da6
...CONTENT_TRUNCATED...
2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -
...CONTENT_TRUNCATED...
.00000000 -0.51267887
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_08 [G] critical=True
Criterion: Are both hydrogens assigned deuterium masses in the D2O isotope-aware calculation?
- [geometry] job=ORCA artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/down
...CONTENT_TRUNCATED...
ation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00000000 0.00000000 0.09335773
...CONTENT_TRUNCATED...
2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out
L3: Job: d2o_ccs
...CONTENT_TRUNCATED...
RAW_L9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_09 [I] critical=True
Criterion: Does the H2O vibrational calculation actually use CCSD/cc-pVDZ (AUTOCI-CCSD accepted where appropriate)?
- [structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
9571:
...CONTENT_TRUNCATED...
ed] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_10 [I] critical=True
Criterion: Is H2O geometry optimization actually performed?
- [structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L9571:               = E(kin-el) + E(nuc-el)
...CONTENT_TRUNCATED...
req normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_11 [I] critical=True
Criterion: Is the required numerical gradient treatment used for the CCSD optimization/frequency workflow where needed by ORCA?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
1:
...CONTENT_TRUNCATED...
ructured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
1:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_12 [I] critical=True
Criterion: Is a numerical frequency calculation performed for H2O and does it produce a usable Hessian/frequency set?
- [structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
571:
...CONTENT_TRUNCATED...
ured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_13 [I] critical=True
Criterion: Does the H2O calculation terminate normally with usable optimized geometry and vibrational data?
- [structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L9571:
...CONTENT_TRUNCATED...
job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_14 [I] critical=True
Criterion: Is the H2O Hessian retained or otherwise available for the isotope calculation when the same-Hessian route is used?
- [structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
1:
...CONTENT_TRUNCATED...
ructured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
1:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_15 [I] critical=True
Criterion: Are D2O frequencies generated by an actual isotope-aware recalculation rather than by manually multiplying H2O frequencies by a fixed factor?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_T
...CONTENT_TRUNCATED...
quency calculation
- [structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_16 [I] critical=True
Criterion: Are deuterium atomic masses explicitly present in the isotope-reweighted or D2O calculation?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L9571:               =
...CONTENT_TRUNCATED...
b=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_17 [I] critical=False
Criterion: If a separate D2O numerical-frequency job is used, does it use the same CCSD/cc-pVDZ electronic-structure level and traceable D masses?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUN
...CONTENT_TRUNCATED...
ency calculation
- [structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_18 [I] critical=True
Criterion: Are heuristic √mass scaling predictions kept separate from the actual D2O computed frequencies?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L9571:
...CONTENT_TRUNCATED...
job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L9571:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_19 [I] critical=False
Criterion: Are translational/rotational zero modes and numerical artifacts distinguished from the three physical vibrational modes?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:
...CONTENT_TRUNCATED...
structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:14 ::
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9: RAW_L9478: -----------------------
L10: RAW_L9479: 
L11: RAW_L9480: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_20 [I] critical=True
Criterion: Does the isotope-aware calculation provide a complete set of D2O physical vibrational frequencies that can be paired with H2O?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
cy calculation
- [structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L9572:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_21 [A] critical=True
Criterion: Are the three physical H2O vibrational frequencies correctly extracted from actual output?
- [structured] job=h2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_f3f2da49b950/jobs/job_f3f2da49b950_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L9571:               = E(
...CONTENT_TRUNCATED...
nal energy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D₂O at CCSD/cc
...CONTENT_TRUNCATED...
level, water's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

### CQE14_22 [A] critical=True
Criterion: Are the three corresponding D2O vibrational frequencies correctly extracted from the isotope-aware calculation?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
...CONTENT_TRUNCATED...
71:
...CONTENT_TRUNCATED...
e vibrational energy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D₂O at CC
...CONTENT_TRUNCATED...
, water's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

### CQE14_23 [A] critical=True
Criterion: Are H2O and D2O modes paired by vibrational character rather than merely sorted blindly by frequency when that would swap assignments?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out
L3:
...CONTENT_TRUNCAT
...CONTENT_TRUNCATED...
o temperature vibrational energy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D₂O
...CONTENT_TRUNCATED...
r's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

### CQE14_24 [A] critical=True
Criterion: Are H2O→D2O absolute isotope shifts calculated correctly for the paired modes?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out
L3: Job: d2o_ccsd
...CONTENT_TRUNCATED...
RAW_L9571:               = E(kin-el)
...CONTENT_TRUNCATED...
ergy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D₂O at CCSD/cc-pV
...CONTENT_TRUNCATED...
ic level, water's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

### CQE14_25 [A] critical=True
Criterion: Are H2O/D2O frequency ratios calculated correctly and with a clearly stated direction?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out
L3: Job: d2o_cc
...CONTENT_TRUNCATED...
AW_L9571:               = E(ki
...CONTENT_TRUNCATED...
al energy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D₂O at CCSD/cc-
...CONTENT_TRUNCATED...
level, water's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

### CQE14_26 [A] critical=False
Criterion: Is the simple reduced-mass scaling prediction computed consistently from the chosen μH/μD convention?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
9571:
...CONTENT_TRUNCATED...
brational energy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D₂O at CCSD
...CONTENT_TRUNCATED...
el, water's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

### CQE14_27 [A] critical=False
Criterion: Are the O–H/O–D stretching-mode ratios compared quantitatively with the simple scaling prediction?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L9571:
...CONTENT_TRUNCATED...
ational energy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D₂O at CCSD/
...CONTENT_TRUNCATED...
vel, water's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

### CQE14_28 [A] critical=False
Criterion: Is the bending-mode isotope effect also compared without assuming it must obey exactly the same two-body scaling as a local stretch?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FREQUE
...CONTENT_TRUNCA
...CONTENT_TRUNCATED...
temperature vibrational energy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D₂O
...CONTENT_TRUNCATED...
er's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

### CQE14_29 [A] critical=True
Criterion: Is the overall D2O red-shift relative to H2O correctly recognized while deviations from simple scaling are treated as physically allowable?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FREQ
...CONTENT_TR
...CONTENT_TRUNCATED...
ero temperature vibrational energy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D₂
...CONTENT_TRUNCATED...
's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

### CQE14_30 [A] critical=True
Criterion: Can every reported D2O frequency and isotope shift be traced to the genuine isotope-aware calculation rather than a hard-coded scaling estimate?
- [structured] job=d2o_ccsd_ccpvdz_numfreq normal=True artifacts/remote/submissions/sub_e0da63ab1422/jobs/job_e0da63ab1422_001/downloaded/ORCA.out#vibrational_frequencies@L9477:11 ::
L5: RAW_L9474: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L9475: 
L7: RAW_L9476: -----------------------
L8: RAW_L9477: VIBRATIONAL FRE
...CONTEN
...CONTENT_TRUNCATED...
zero temperature vibrational energy from the frequency calculation
- [final_report] job= session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7:6 ::
L3: # Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis
L4: 
L5: ## Objective
L6: Compute harmonic vibrational frequencies for H₂O and D
...CONTENT_TRUNCATED...
s isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).
L51: 

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/cee7a7ce-601e-4d89-adb3-99921b7dea86.trajectory.jsonl#model.completed.5.assistantTexts.7
I don't have a direct file-write tool available (only `read`), and the ORCA input tool requires `.inp`. I'll deliver the final report inline here, since that's the primary deliverable requested.

# Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ — Isotopic Shift Analysis

## Objective
Compute harmonic vibrational frequencies for H₂O and D₂O at CCSD/cc-pVDZ, then compare the calculated isotopic frequency ratios against the simple reduced-mass scaling prediction **ν(D₂O)/ν(H₂O) = √(μ_H/μ_D)**.

## Method
| Property | Value |
|---|---|
| Level of theory | **CCSD / cc-pVDZ** |
| ORCA version | 6.0.0 |
| Frequency scheme | Numerical frequencies (`NumFreq`), geometry via `TightOpt` |
| Isotope handling | Explicit atomic mass `M 2.01410178` on D positions, identical equilibrium geometry |
| Temperature | 298.15 K (thermochemistry only; harmonic frequencies T-independent) |
| Jobs | H₂O `job_f3f2da49b950_001` · D₂O `job_e0da63ab1422_001` |
| Termination | Both exit_code 0, normal termination, no errors |

## Results — Harmonic Frequencies (cm⁻¹)

| Mode | Assignment | H₂O | D₂O | Ratio ν(D₂O)/ν(H₂O) |
|---|---|---|---|---|
| 6 | Bend (ν₂) | 1696.32 | 1240.58 | **0.7313** |
| 7 | Sym. stretch (ν₁) | 3845.59 | 2774.70 | **0.7215** |
| 8 | Asym. stretch (ν₃) | 3949.88 | 2891.47 | **0.7320** |

## Reduced-Mass Scaling Prediction

Treating each mode as a diatomic O–X oscillator (μ_X = m_O·m_X/(m_O+m_X)):

- m_O = 15.9949, m_H = 1.0078, m_D = 2.0141 amu
- μ_H = 0.948
...CONTENT_TRUNCATED...
. The close agreement arises because each water normal mode is dominated by motion of the light (H/D) atoms, so isotopic substitution rescales essentially the light-atom mass.

The small systematic spread is physically meaningful: the **symmetric stretch (ν₁)** sits slightly *below* the prediction (−0.9 %) because it has the largest oxygen participation, diluting the pure diatomic reduced-mass limit; the **bend (ν₂)** and **asymmetric stretch (ν₃)** sit slightly *above* (+0.5 %, +0.6 %), tracking the diatomic-like limit more closely.

**Conclusion:** CCSD/cc-pVDZ predicts D₂O/H₂O frequency ratios of 0.721–0.732 across the three normal modes, matching the √(μ_H/μ_D) = 0.7279 harmonic scaling to within ~1 %. At the harmonic level, water's isotopic shift is well described by simple reduced-mass scaling, with second-order deviations attributable to mode-coupled oxygen motion (most notably ν₁).

## Limitations
- Frequencies are **harmonic** (no anharmonicity or zero-point corrections).
- √(μ_H/μ_D) is a scalar approximation; a rigorous treatment uses the full G-matrix. Its ~1 % accuracy here reflects the dominant light-atom character of each mode.
- The `M` mass flag reproduces the isotopic shift without any structural change, as intended.

---

All evidence is anchored in the run `candidate_run_h2o_and_d2o_20260911_192713_020fba46`: D₂O frequencies from record `ORCA_8f856b5fdb` (section S0394/S0396) and H₂O from record `ORCA_556f3daf63` (sections S0394/S0396).
