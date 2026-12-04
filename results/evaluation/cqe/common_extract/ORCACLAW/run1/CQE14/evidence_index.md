# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 1
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run1\CQE14
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=30
Artifact extensions: .engrad=3, .err=3, .hess=2, .inp=3, .json=6, .jsonl=3, .opt=1, .txt=5, .xyz=4

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
d2o_freq | 1/1 | NORMAL | ! CCSD cc-pVDZ NumFreq TightSCF | 0/1 | -76.238206127974/-76.21867784/-76.24119482 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
h2o_freq | 1/1 | NORMAL | ! CCSD cc-pVDZ NumFreq TightSCF | 0/1 | -76.238206127974/-76.21279988/-76.23424001 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
h2o_opt | 1/1 | NORMAL | ! CCSD cc-pVDZ Opt TightSCF | 0/1 | -76.238206125826// | ;0 | DIPOLE;POPULATIONS | h2o.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/inputs/h2o.xyz | bytes=172
- artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.hess | bytes=5932
- artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.hess | bytes=5932
- artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/bundle/h2o.xyz | bytes=172
- artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/downloaded/h2o.xyz | bytes=172
- artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/downloaded/ORCA.xyz | bytes=277

## Rubric-directed evidence

### CQE14_01 [P] critical=True
Criterion: Is an H2O CCSD/cc-pVDZ optimization plus numerical-gradient/numerical-frequency workflow planned?
- [trace] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.jsonl#L9:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:39:17.133Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__ensure_xyz_geometry
...CONTENT_TRUNCATED...
vibrational frequencies (numerical Hessian) and IR intensities with CCSD, and how to specify isotope masses fo
...CONTENT_TRUNCATED...
"}
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out
L3: Job: h2o_freq; r
...CONTENT_TRUNCATED...
L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_02 [P] critical=True
Criterion: Is D2O planned through a genuine isotope-aware vibrational treatment: same-Hessian H→D mass reweighting or a full consistent D2O frequency calculation?
- [trace] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.jsonl#L9:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:39:17.133Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__ensure_
...CONTENT_TRUNCATED...
frequencies (numerical Hessian) and IR intensities with CCSD, and ho
...CONTENT_TRUNCATED...
e_run_h2o_20260910_193910_9b09c52d"}
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out
L3: Job
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_03 [P] critical=True
Criterion: Is one-to-one H2O↔D2O vibrational mode mapping and isotope-shift/ratio analysis planned?
- [trace] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.jsonl#L9:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:39:17.133Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__ensure_xyz_geometry id=
...CONTENT_TRUNCATED...
ute vibrational frequencies (numerical Hessian) and IR intensities with CCSD, and how to specify isotope masses for
...CONTENT_TRUNCATED...
structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out
L3: Job: d2o_freq; reco
...CONTENT_TRUNCATED...
AW_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_04 [P] critical=False
Criterion: Is the simple reduced-mass scaling prediction kept as a comparison/sanity model rather than used to generate the D2O frequencies themselves?
- [trace] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.jsonl#L9:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:39:17.133Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__ensure_xyz
...CONTENT_TRUNCATED...
al frequencies (numerical Hessian) and IR intensities with CCSD, and how to
...CONTENT_TRUNCATED...
n_h2o_20260910_193910_9b09c52d"}
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_05 [G] critical=True
Criterion: Is the H2O starting structure correct and treated as a neutral singlet?
- [geometry] job=ORCA artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/downloaded/ORCA
...CONTENT_TRUNCATED...
vigation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=4b4f48ae440a9
...CONTENT_TRUNCATED...
navigation only): 1O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000

### CQE14_06 [G] critical=True
Criterion: Does the optimized H2O geometry remain physically reasonable in O–H bond lengths and H–O–H angle?
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=4b4f48
...CONTENT_TRUNCATED...
ion only): 1O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000
- [geometry] job=ORCA artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/download
...CONTENT_TRUNCATED...
n only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908

### CQE14_07 [G] critical=True
Criterion: Does the D2O isotope treatment preserve the same water nuclear framework/connectivity rather than changing molecular geometry/species arbitrarily?
- [geometry] job=ORCA artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_
...CONTENT_TRUNCATED...
2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_s
...CONTENT_TRUNCATED...
O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000

### CQE14_08 [G] critical=True
Criterion: Are both hydrogens assigned deuterium masses in the D2O isotope-aware calculation?
- [geometry] job=ORCA artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_978cb6c5ad5d/jobs/job_978cb6c5ad5d_001/downloaded/O
...CONTENT_TRUNCATED...
ation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=4b4f48ae44
...CONTENT_TRUNCATED...
igation only): 1O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000

### CQE14_09 [I] critical=True
Criterion: Does the H2O vibrational calculation actually use CCSD/cc-pVDZ (AUTOCI-CCSD accepted where appropriate)?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
1893:               = E(kin-el
...CONTENT_TRUNCATED...
ion
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_10 [I] critical=True
Criterion: Is H2O geometry optimization actually performed?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E
...CONTENT_TRUNCATED...
req normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_11 [I] critical=True
Criterion: Is the required numerical gradient treatment used for the CCSD optimization/frequency workflow where needed by ORCA?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:               = E(
...CONTENT_TRUNCATED...
lculation
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_12 [I] critical=True
Criterion: Is a numerical frequency calculation performed for H2O and does it produce a usable Hessian/frequency set?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
893:               = E(kin-el
...CONTENT_TRUNCATED...
ation
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_13 [I] critical=True
Criterion: Does the H2O calculation terminate normally with usable optimized geometry and vibrational data?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-el) +
...CONTENT_TRUNCATED...
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_14 [I] critical=True
Criterion: Is the H2O Hessian retained or otherwise available for the isotope calculation when the same-Hessian route is used?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:               = E(k
...CONTENT_TRUNCATED...
lculation
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_15 [I] critical=True
Criterion: Are D2O frequencies generated by an actual isotope-aware recalculation rather than by manually multiplying H2O frequencies by a fixed factor?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E
...CONTENT_TRUNCATED...
gy from the frequency calculation
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_16 [I] critical=True
Criterion: Are deuterium atomic masses explicitly present in the isotope-reweighted or D2O calculation?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L1893:               = E(kin-el) + E(
...CONTENT_TRUNCATED...
[structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_17 [I] critical=False
Criterion: If a separate D2O numerical-frequency job is used, does it use the same CCSD/cc-pVDZ electronic-structure level and traceable D masses?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(ki
...CONTENT_TRUNCATED...
from the frequency calculation
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_18 [I] critical=True
Criterion: Are heuristic √mass scaling predictions kept separate from the actual D2O computed frequencies?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-el) + E
...CONTENT_TRUNCATED...
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_19 [I] critical=False
Criterion: Are translational/rotational zero modes and numerical artifacts distinguished from the three physical vibrational modes?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               =
...CONTENT_TRUNCATED...
calculation
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_20 [I] critical=True
Criterion: Does the isotope-aware calculation provide a complete set of D2O physical vibrational frequencies that can be paired with H2O?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) +
...CONTENT_TRUNCATED...
rom the frequency calculation
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_21 [A] critical=True
Criterion: Are the three physical H2O vibrational frequencies correctly extracted from actual output?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L1893:               = E(kin-el) + E(nuc
...CONTENT_TRUNCATED...
al energy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:21 ::
L18: 
L19: The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface unchanged.
L2
...CONTENT_TRUNCATED...
elative to gas-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.
L66: 

### CQE14_22 [A] critical=True
Criterion: Are the three corresponding D2O vibrational frequencies correctly extracted from the isotope-aware calculation?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
...CONTENT_TRUNCATED...
93:               = E(kin
...CONTENT_TRUNCATED...
vibrational energy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:21 ::
L18: 
L19: The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface unchange
...CONTENT_TRUNCATED...
ve to gas-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.
L66: 

### CQE14_23 [A] critical=True
Criterion: Are H2O and D2O modes paired by vibrational character rather than merely sorted blindly by frequency when that would swap assignments?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out
L3: Job: d2
...CONTENT_TRUNCATED...
= E(kin-e
...CONTENT_TRUNCATED...
temperature vibrational energy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:21 ::
L18: 
L19: The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface un
...CONTENT_TRUNCATED...
gas-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.
L66: 

### CQE14_24 [A] critical=True
Criterion: Are H2O→D2O absolute isotope shifts calculated correctly for the paired modes?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out
L3: Job: d2o_freq; record
...CONTENT_TRUNCATED...
RAW_L1893:               = E(kin-el) + E(nuc-el) +
...CONTENT_TRUNCATED...
ergy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:21 ::
L18: 
L19: The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface unchanged.
L20:
...CONTENT_TRUNCATED...
% relative to gas-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.
L66: 

### CQE14_25 [A] critical=True
Criterion: Are H2O/D2O frequency ratios calculated correctly and with a clearly stated direction?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out
L3: Job: d2o_freq; reco
...CONTENT_TRUNCATED...
AW_L1893:               = E(kin-el) + E(nuc-e
...CONTENT_TRUNCATED...
energy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:21 ::
L18: 
L19: The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface unchanged.
L20
...CONTENT_TRUNCATED...
relative to gas-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.
L66: 

### CQE14_26 [A] critical=False
Criterion: Is the simple reduced-mass scaling prediction computed consistently from the chosen μH/μD convention?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
1893:               = E(kin-el)
...CONTENT_TRUNCATED...
rational energy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:21 ::
L18: 
L19: The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface unchanged.
...CONTENT_TRUNCATED...
tive to gas-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.
L66: 

### CQE14_27 [A] critical=False
Criterion: Are the O–H/O–D stretching-mode ratios compared quantitatively with the simple scaling prediction?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L1893:               = E(kin-el) +
...CONTENT_TRUNCATED...
tional energy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:17 ::
L11: | Electronic method | CCSD |
L12: | Basis set | cc-pVDZ |
L13: | Geometry | CCSD/cc-pVDZ optimized H₂O (E = −76.2382061 Eh) |
L14: | Frequencies | Numerical Hessian (`Nu
...CONTENT_TRUNCATED...
/μ) with reduced mass μ = m_X·m_H/(m_X + m_H). On isotopic substitution the force constant k is unchanged, so the predicted shift is
L34: 
L35: **ν_H / ν_D = √(μ_OD / μ_OH)**

### CQE14_28 [A] critical=False
Criterion: Is the bending-mode isotope effect also compared without assuming it must obey exactly the same two-body scaling as a local stretch?
- [structured] job=h2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUE
...CONTENT_TRUNCATED...
= E(kin-
...CONTENT_TRUNCATED...
emperature vibrational energy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:27 ::
L21: ## 2. Computed Vibrational Frequencies
L22: 
L23: | Mode | Assignment | H₂O (cm⁻¹) | D₂O (cm⁻¹) | IR Int H₂O (km/mol) | IR Int D₂O (km/mol) |
L24: |---|---|---|-
...CONTENT_TRUNCATED...
(m_O ≫ m_H, i.e. treating O as fixed), this reduces to the simpler ratio √(m_D/m_H) = √(2.01410/1.00783) = **1.4136**.
L44: 
L45: ## 4. Comparison: Theory vs. Scaling

### CQE14_29 [A] critical=True
Criterion: Is the overall D2O red-shift relative to H2O correctly recognized while deviations from simple scaling are treated as physically allowable?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(
...CONTENT_TRUNCATED...
ro temperature vibrational energy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:21 ::
L18: 
L19: The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface u
...CONTENT_TRUNCATED...
as-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.
L66: 

### CQE14_30 [A] critical=True
Criterion: Can every reported D2O frequency and isotope shift be traced to the genuine isotope-aware calculation rather than a hard-coded scaling estimate?
- [structured] job=d2o_freq normal=True artifacts/remote/submissions/sub_4bf0cf1a6503/jobs/job_4bf0cf1a6503_002/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FRE
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
zero temperature vibrational energy from the frequency calculation
- [final_report] job= session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9:21 ::
L18: 
L19: The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface
...CONTENT_TRUNCATED...
s-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.
L66: 

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9
I now have all the data verified and complete. Let me produce the final report.

---

# Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ: Isotopic Shift vs. Reduced-Mass Scaling

## 1. Method

| Property | Value |
|---|---|
| Electronic method | CCSD |
| Basis set | cc-pVDZ |
| Geometry | CCSD/cc-pVDZ optimized H₂O (E = −76.2382061 Eh) |
| Frequencies | Numerical Hessian (`NumFreq`), harmonic |
| Isotope masses | H = 1.00782503, D = 2.01410178, O = 15.9949146 amu (`M=` per atom) |
| ORCA version | 6.0.0 |
| Scaling factor | 1.000 (no empirical scaling applied) |

The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface unchanged.

## 2. Computed Vibrational Frequencies

| Mode | Assignment | H₂O (cm⁻¹) | D₂O (cm⁻¹) | IR Int H₂O (km/mol) | IR Int D₂O (km/mol) |
|---|---|---|---|---|---|
| 6 | HOH/DOD bend | **1696.26** | **1240.54** | 56.14 | 29.80 |
| 7 | Symmetric stretch | **3846.55** | **2775.39** | 4.43 | 3.48 |
| 8 | Asymmetric stretch | **3950.49** | **2891.92** | 22.61 | 14.71 |

Mode assignments were confirmed from the printed normal-mode (Cartesian displacement) vectors: mode 6 is the angle bend (dominant perpendicular H motion, O nearly stationary), mode 7 is the in-phase symmetric stretch (low intensity), and mode 8 is the out-of-phase asymmetric stretch (highest stretch intensity).

## 3. Reduced-Mass Scaling Prediction

For a diatomic X–H harmonic
...CONTENT_TRUNCATED...
scillators: in the full normal-coordinate treatment, the bend and symmetric stretch (same A₁ symmetry) mix in the G-matrix, so their isotope shifts depart slightly from any single-mode reduced-mass estimate. The asymmetric stretch (B₂) is symmetry-separated and is the cleanest single-oscillator proxy.

**Limitations.** These are harmonic frequencies at a single reference geometry; anharmonicity and CCSD/cc-pVDZ basis incompleteness both shift absolute values (the stretches are overestimated by ~5% relative to gas-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.

## 6. Conclusion

The CCSD/cc-pVDZ isotopic frequency shifts for H₂O → D₂O are quantitatively consistent with the reduced-mass scaling relation ν_H/ν_D = √(μ_OD/μ_OH) = 1.374, with agreement to within ±1% across all three normal modes. The heavy-atom approximation √(m_D/m_H) = 1.414 systematically overestimates the shifts by 2–3%, confirming that the finite oxygen mass must be retained for a quantitative prediction.

---

**Evidence summary**
- Run: `candidate_run_h2o_20260910_193910_9b09c52d`
- H₂O optimization: `job_978cb6c5ad5d_001` (converged, E = −76.2382061 Eh)
- H₂O frequencies: `job_4bf0cf1a6503_001` → record `ORCA_88fb8b5be3`
- D₂O frequencies: `job_4bf0cf1a6503_002` → record `ORCA_aba7506409`
- Atomic masses: CODATA-style standard values (H 1.00782503, D 2.01410178, O 15.9949146 amu)
