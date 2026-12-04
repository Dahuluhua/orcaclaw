---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE11", "run_id": "1", "display_digest": "b6016100e910cb2b6fecbd234a2ff309dad8228cd41857eb9f36df3d1221faad", "source_bundle_digest": "f2f69ad4860493e960f25f98813318a78c21300b5b024acf1b6af7d99aa48f76", "source_index_digest": "305ecbcdbeabdd5e90a820c3c91de6cb9b545661a6f69b610b28c46ac5826bc8"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 1
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run1\CQE11
Indexed calculations=8; normal terminations=2; logical jobs=2; scientific artifacts=58
Artifact extensions: .engrad=2, .err=8, .inp=2, .json=6, .jsonl=3, .opt=4, .txt=12, .xyz=21

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
pna_pbe0_tddft | 2/1 | NORMAL | ! PBE0 def2-TZVP def2/J RIJCOSX TightOpt ; ! SlowConv | 0/1 | -491.642298566918// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;p-nitroaniline.xyz
pna_wb97xd_tddft | 6/1 | NORMAL | ! def2-TZVP def2/J RIJCOSX TightOpt D3BJ ; ! SlowConv | 0/1 | -492.100147337595// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;p-nitroaniline.xyz

## High-value scientific sidecars
- artifacts/inputs/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_17392ecc0fdc/jobs/job_17392ecc0fdc_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_17392ecc0fdc/jobs/job_17392ecc0fdc_001/downloaded/ORCA.xyz | bytes=1234
- artifacts/remote/submissions/sub_17392ecc0fdc/jobs/job_17392ecc0fdc_001/downloaded/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_250645bd2898/jobs/job_2506
...CONTENT_TRUNCATED...
-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_e1db50f5ae20/jobs/job_e1db50f5ae20_001/downloaded/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.xyz | bytes=1254
- artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/p-nitroaniline.xyz | bytes=725

## Scientific evidence sections

### E001 — Para-nitroaniline vertical excitation functional comparison
- [trace] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.jsonl#L24:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:12:19.350Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remo
...CONTENT_TRUNCATED...
ths": ["inputs/pna_wb97xd_tddft.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 14000, "np
...CONTENT_TRUNCATED...
"}
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548

### E002 — def2-TZVP basis settings across TDDFT branches
- [trace] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.jsonl#L24:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T11:12:19.350Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_jobs id=
...CONTENT_TRUNCATED...
input_relpaths": ["inputs/pna_wb97xd_tddft.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 14000, "nprocs": 4}, "run_id": "
...CONTENT_TRUNCATED...
ured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912

### E003 — Common and functional-specific ground-state geometry designs
- [trace] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.jsonl#L24:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T11:12:19.350Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca_
...CONTENT_TRUNCATED...
a_wb97xd_tddft.inp"], "resources": {"maxco
...CONTENT_TRUNCATED...
_run_p-nitroaniline_20260910_191115_281fdaea"}
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:5 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084
...CONTENT_TRUNCATED...
84|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548

### E004 — Singlet-root settings for cross-functional state matching
- [trace] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.jsonl#L24:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T11:12:19.350Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_
...CONTENT_TRUNCATED...
: ["inputs/pna_wb97xd_tddft.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 14
...CONTENT_TRUNCATED...
191115_281fdaea"}
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:92 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.
...CONTENT_TRUNCATED...
7869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912

### E005 — Para-nitroaniline connectivity and substituent placement
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/d
...CONTENT_TRUNCATED...
0.00141921
L20: H -1.93543395 2.13982261 0.05999438
L21: H -1.93544814 -2.13983246 0.05937431
...CONTENT_TRUNCATED...
ctured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:4 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912

### E006 — Ground-state molecular charge and spin multiplicity
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloa
...CONTENT_TRUNCATED...
9979 -0.00141921
L20: H -1.93543395 2.13982261 0.05999438
L21: H -1.93544814 -2.13983246 0.05937431
L22: H -3.9472
...CONTENT_TRUNCATED...
] job=job_ecf8bb88b906_001 artifacts/retrieval_packets/orca_evidence_4b53005f5074e02a.json#absorption_spectrum_via_transition_electric_dipole@L1:7 ::
L1: Exact ORCA page(s) recovered through retained retrieval packet
L2: packet_queries=ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
L3: section_title=ABSORPTION SPECTRUM V
...CONTENT_TRUNCATED...
6:   0-1A  ->  7-1A    5.518515   44509.8   224.7   -0.00054   0.01533  -0.00002   0.12990
L117:   0-1A  ->  8-1A    5.677761   45794.2   218.4   -0.00102   0.00000  -0.01095   0.00001

### E007 — Ground-state geometry for vertical-excitation calculations
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2
...CONTENT_TRUNCATED...
L20: H -1.93543395 2.13982261 0.05999438
L21: H -1.93544814 -2.1
...CONTENT_TRUNCATED...
5754073
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.property.txt#property_sidecar@L1:212 ::
L206: L1101:    &GeometryIndex 3
L207: L1102:    &ListStatus       IN
L208: L1103:    &NALPHAEL [&Type "Integer"] 36
L209: L1111:    &FINALEN [&Type "Double"]      -4.
...CONTENT_TRUNCATED...
laxed, ... 0->Unknown, 1->Linearized, 2->Unrelaxed, 3->Relaxed"
L220: L1122:    &REPRESENTATION [&Type "String"] "Length" "Possible values: Unknown,  Length, Velocity"

### E008 — Geometry source and electronic-state provenance
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_
...CONTENT_TRUNCATED...
-1.93543395 2.13982261 0.05999438
L21: H -1
...CONTENT_TRUNCATED...
20582 -0.83998977 -0.15754073
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:92 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089
...CONTENT_TRUNCATED...
|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912

### E009 — DFT ground-state geometry optimization records
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.18
...CONTENT_TRUNCATED...
12
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548

### E010 — Geometry assignment across PBE0 and ωB97X-D branches
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448
...CONTENT_TRUNCATED...
7|27869 4|0.184355
...CONTENT_TRUNCATED...
12
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548

### E011 — PBE0/def2-TZVP TDDFT calculation records
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249
...CONTENT_TRUNCATED...
ured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912

### E012 — ωB97X-D/def2-TZVP TDDFT calculation records
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.184355|5.017|27875 5|0.209865|5.711|
...CONTENT_TRUNCATED...
|7.049|27903 10|0.266568|7.254|27912
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.xyz:2 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/down
...CONTENT_TRUNCATED...
9 -0.00141921
L20: H -1.93543395 2.13982261 0.05999438
L21: H -1.93544814 -2.13983246 0.05937431
L22: H -3.94720436 0.84004130 -0.15732568
L23: H -3.94720582 -0.83998977 -0.15754073

### E013 — PBE0 functional specification
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|
...CONTENT_TRUNCATED...
ured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912

### E014 — Range-separated functional specification and implementation
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.4
...CONTENT_TRUNCATED...
27869 4|0.1
...CONTENT_TRUNCATED...
52071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.xyz:2 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2
...CONTENT_TRUNCATED...
L20: H -1.93543395 2.13982261 0.05999438
L21: H -1.93544814 -2.13983246 0.05937431
L22: H -3.94720436 0.84004130 -0.15732568
L23: H -3.94720582 -0.83998977 -0.15754073

### E015 — Vertical and relaxed excitation geometry definitions
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.4
...CONTENT_TRUNCATED...
27869 4|0.18
...CONTENT_TRUNCATED...
12
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548

### E016 — Root counts and singlet-state settings
- [orca_input] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/bundle/ORCA.inp:12 ::
L10: end
L11: %tddft
L12:   nroots 10
L13:   maxdim 20
L14: end
L15: %pal nprocs 4 end
L16: %maxcore 3000
L17: * xyzfile 0 1 p-nitroaniline.xyz
- [orca_input] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/bundle/ORCA.inp:4 ::
L2: ! SlowConv
L3: %tddft
L4:   nroots 10
L5:   maxdim 20
L6: end
L7: %pal nprocs 4 end
L8: %maxcore 3000
L9: * xyzfile 0 1 p-nitroaniline.xyz

### E017 — Excited-state job termination and excitation tables
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.184355|5.017|27875 5|0.209865
...CONTENT_TRUNCATED...
12
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548

### E018 — Excitation roots and orbital-gap observables
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869
...CONTENT_TRUNCATED...
12
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548

### E019 — Tamm–Dancoff approximation settings
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:159 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2
...CONTENT_TRUNCATED...
869 4|0
...CONTENT_TRUNCATED...
0.266568|7.254|27912
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499
...CONTENT_TRUNCATED...
509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548

### E020 — Electronic-state labels and root-matching provenance
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2
...CONTENT_TRUNCATED...
869 4
...CONTENT_TRUNCATED...
0.266568|7.254|27912
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499
...CONTENT_TRUNCATED...
509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548

### E021 — PBE0 low-energy vertical excitation energies
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

### E022 — ωB97X-D low-energy vertical excitation energies
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

### E023 — State identity of extracted excitation energies
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

### E024 — Excitation-energy units and wavelength conversions
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|
...CONTENT_TRUNCATED...
27|27869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

### E025 — Cross-functional matching of singlet transitions
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499 2|0.155613|4.234|22504 3|0.162726|4.428|22509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

### E026 — Functional-dependent excitation-energy differences
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|
...CONTENT_TRUNCATED...
27|27869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

### E027 — Oscillator strengths, wavelengths, and excitation energies
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2.448|27859 2|0.164083|4.465|27864 3|0.173717|4.727|27869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

### E028 — Range separation and global-hybrid interpretation
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW
...CONTENT_TRUNCATED...
.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

### E029 — Geometry and TDDFT-approximation limitations
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b84db2c74d3/jobs/job_5b84db2c74d3_001/downloaded/ORCA.out#excited_states@L27859:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES def2-TZVP+D3BJ/def2-TZVP;cycle=22;table=23/23;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.089959|2
...CONTENT_TRUNCATED...
869 4|0.184355|5.017|27875 5|0.209865|5.711|27882 6|0.230327|6.268|27886 7|0.245185|6.672|27892 8|0.252071|6.859|27895 9|0.259036|7.049|27903 10|0.266568|7.254|27912
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

### E030 — Raw-output provenance of paired excitation values
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_ecf8bb88b906/jobs/job_ecf8bb88b906_001/downloaded/ORCA.out#excited_states@L22499:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=19;table=20/20;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078084|2.125|22499
...CONTENT_TRUNCATED...
509 4|0.170684|4.645|22514 5|0.172588|4.696|22519 6|0.186249|5.068|22522 7|0.202802|5.519|22528 8|0.208654|5.678|22538 9|0.210873|5.738|22543 10|0.229831|6.254|22548
- [final_report] job= session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8:70 ::
L67: - Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
L68: - PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
L69: - ωB97X-D → record `ORCA_b7334f84f6`
L70: - Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/1417b85a-3a3d-40cf-b053-bb72b2d1adb6.trajectory.jsonl#model.completed.8.assistantTexts.8
I can't use the ORCA input tool for a markdown report. I'll write it directly to the filesystem with a normal file write. Let me use the `read`/filesystem approach — actually, I'll write the report via the working directory directly using a shell-free approach. Since I only have the ORCA tools and `read`, let me just present the report in my response (the user asked to "generate a final markdown report" — presenting it is the deliverable).

Here is the final report:

---

# TD-DFT Excitation Energies of p-Nitroaniline: PBE0 vs ωB97X-D

## Overview

Vertical excitation energies of **p-nitroaniline** (C₆H₆N₂O₂, 16 atoms) computed with two density functionals at identical basis set, geometry protocol, and excited-state settings, to quantify how the functional choice shifts the low-lying singlet spectrum.

## Computational Details

| Setting | PBE0 | ωB97X-D |
|---|---|---|
| Functional | PBE0 (global hybrid, 25% HF) | ωB97X-D3(BJ) (range-separated, 16.7–100% HF, ω = 0.30 a₀⁻¹) |
| Basis set | def2-TZVP | def2-TZVP |
| Auxiliary basis | def2/J (RIJCOSX) | def2/J (RIJCOSX) |
| Geometry | Ground-state `TightOpt` (gas phase) | Ground-state `TightOpt` (gas phase) |
| Excited-state method | TD-DFT / TDA | TD-DFT / TDA |
| Roots | 10 | 10 |
| Charge / multiplicity | 0 / 1 (closed-shell singlet) | 0 / 1 (closed-shell singlet) |
| ORCA version | 6.0.0 | 6.0.0 |

**Note on ωB97X-D.** In this ORCA 6.0 build the native `WB97X-D3BJ` keyword routes through the built-in GXC
...CONTENT_TRUNCATED...
ybrids like PBE0 suffer self-interaction error and predict spuriously low CT excitation energies, while ωB97X-D's long-range 100% HF exchange corrects these to higher energy.

4. **State reordering.** The larger shifts at higher energy (S₅ onward) indicate substantial CT character in those roots, which the range-separated functional pushes up most strongly.

## Interpretation

The two functionals agree on the qualitative picture (dark n→π* S₁ + strong visible/UV CT band) but differ quantitatively, most sharply for the CT-dominated transitions. The ~0.3 eV gap in the primary CT band is directly attributable to ωB97X-D's asymptotic (range-separated) exchange, which remedies the self-interaction error that lowers CT energies in PBE0.

## Caveats

- Calculations are **gas phase** (no solvation); p-nitroaniline's CT band is strongly solvent-sensitive.
- The engine defaulted to **Tamm–Dancoff (TDA)** rather than full linear-response TD-DFT; both functionals used identical settings, so the comparison is internally consistent.
- "ωB97X-D" here uses ωB97X-D3(BJ) dispersion (the modern replacement for the original D2 dispersion); the exchange–correlation functional is identical.

## Data Provenance

- Run ID: `candidate_run_p-nitroaniline_20260910_191115_281fdaea`
- PBE0 → record `ORCA_eb7eb692a7` (final SCF energy −491.642299 hartree)
- ωB97X-D → record `ORCA_b7334f84f6`
- Values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" output sections.
