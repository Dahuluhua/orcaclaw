---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE11", "run_id": "3", "display_digest": "8194648688ef442ef22651491797d9cd7dd34d290bb1abed4e380b7080121268", "source_bundle_digest": "51b0173a6d214f26c31cf27ad2ef4d8d103089f1a057c1d42a9fdc20daf1622e", "source_index_digest": "75dfb39162ae16a9a6a561a2c10f119aa0d095f7a03d2bd4f3e4e1c7c63fab7d"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 3
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run3\CQE11
Indexed calculations=3; normal terminations=2; logical jobs=2; scientific artifacts=31
Artifact extensions: .engrad=2, .err=3, .inp=2, .json=5, .jsonl=3, .opt=2, .txt=5, .xyz=9

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
pna_pbe0_tddft | 1/1 | NORMAL | ! PBE0 def2-TZVP def2/J RIJCOSX TightSCF OPT ; ! PAL4 | 0/1 | -491.642277915185// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;p-nitroaniline.xyz
pna_wb97xd_tddft | 2/1 | NORMAL | ! wB97X-D3 def2-TZVP def2/J RIJCOSX TightSCF OPT ; ! PAL4 | 0/1 | -492.041191769063// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;p-nitroaniline.xyz

## High-value scientific sidecars
- artifacts/inputs/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.xyz | bytes=1254
- artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.xyz | bytes=1254
- artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_e8f19e6889cb/jobs/job_e8f19e6889cb_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_e8f19e6889cb/jobs/job_e8f19e6889cb_001/downloaded/p-nitroaniline.xyz | bytes=725

## Scientific evidence sections

### E001 — Para-nitroaniline vertical excitation functional comparison
- [trace] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.jsonl#L21:assistant_tool_batch:6 ::
L1: timestamp=2026-09-11T11:19:21.233Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remo
...CONTENT_TRUNCATED...
ths": ["inputs/pna_wb97xd_tddft.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 14000, "np
...CONTENT_TRUNCATED...
"}
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E002 — def2-TZVP basis settings across TDDFT branches
- [trace] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.jsonl#L21:assistant_tool_batch:5 ::
L1: timestamp=2026-09-11T11:19:21.233Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_jobs id=
...CONTENT_TRUNCATED...
input_relpaths": ["inputs/pna_wb97xd_tddft.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 14000, "nprocs": 4}, "run_id": "
...CONTENT_TRUNCATED...
structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.936|21269 5|0.206791|5.627|21275 6|0.224840|6.118|21279 7|0.232541|6.328|21286 8|0.250230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304

### E003 — Common and functional-specific ground-state geometry designs
- [trace] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.jsonl#L21:assistant_tool_batch:5 ::
L1: timestamp=2026-09-11T11:19:21.233Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca_
...CONTENT_TRUNCATED...
a_wb97xd_tddft.inp"], "resources": {"maxco
...CONTENT_TRUNCATED...
_run_p-nitroaniline_20260911_191812_f8331947"}
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:5 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117
...CONTENT_TRUNCATED...
87|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E004 — Singlet-root settings for cross-functional state matching
- [trace] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.jsonl#L21:assistant_tool_batch:5 ::
L1: timestamp=2026-09-11T11:19:21.233Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_
...CONTENT_TRUNCATED...
: ["inputs/pna_wb97xd_tddft.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 14
...CONTENT_TRUNCATED...
191812_f8331947"}
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:90 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21
...CONTENT_TRUNCATED...
1263 4|0.181389|4.936|21269 5|0.206791|5.627|21275 6|0.224840|6.118|21279 7|0.232541|6.328|21286 8|0.250230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304

### E005 — Para-nitroaniline connectivity and substituent placement
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260911_191812_f8331947/artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/d
...CONTENT_TRUNCATED...
0.00020550
L20: H -1.93356348 2.14302893 0.05806220
L21: H -1.93359166 -2.14302333 0.05724143
...CONTENT_TRUNCATED...
[structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:4 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.936|21269 5|0.206791|5.627|21275 6|0.224840|6.118|21279 7|0.232541|6.328|21286 8|0.250230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304

### E006 — Ground-state molecular charge and spin multiplicity
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260911_191812_f8331947/artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloa
...CONTENT_TRUNCATED...
13513 0.00020550
L20: H -1.93356348 2.14302893 0.05806220
L21: H -1.93359166 -2.14302333 0.05724143
L22: H -3.9555
...CONTENT_TRUNCATED...
5563473
- [structured] job=job_a3a4673ed742_001 artifacts/retrieval_packets/orca_evidence_16586c8efb877093.json#td_dft_tda_excitation_spectra@L1:7 ::
L1: Exact ORCA page(s) recovered through retained retrieval packet
L2: packet_queries=ABSORPTION SPECTRUM, TD-DFT/TDA, EXCITED STATES, ORBITAL ENERGIES
L3: section_title=TD-DFT/TDA-EXC
...CONTENT_TRUNCATED...
6:   0-1A  ->  7-1A    5.518798   44512.1   224.7   -0.02039  -0.01533   0.00004  -0.12981
L117:   0-1A  ->  8-1A    5.678916   45803.6   218.3    0.01553   0.00004   0.01052   0.00063

### E007 — Ground-state geometry for vertical-excitation calculations
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260911_191812_f8331947/artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c1
...CONTENT_TRUNCATED...
L20: H -1.93356348 2.14302893 0.05806220
L21: H -1.93359166 -2.1
...CONTENT_TRUNCATED...
L23: H -3.95556345 -0.83967839 -0.15563473
- [structured] job=job_5b116c14dbf7_001 artifacts/retrieval_packets/orca_evidence_78e3a4d23cf1ae6e.json#orca_td_dft_tda_calculation@L1:7 ::
L1: Exact ORCA page(s) recovered through retained retrieval packet
L2: packet_queries=TD-DFT/TDA EXCITED STATES, ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOM
...CONTENT_TRUNCATED...
.. done
L85: Calculating rho(r) on the grid ... done
L86: Building xc-kernel on the grid ... done
L87:                     *** TD-DFT CALCULATION INITIALIZED ***
L88: 

### E008 — Geometry source and electronic-state provenance
- [geometry] job=ORCA artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260911_191812_f8331947/artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_
...CONTENT_TRUNCATED...
-1.93356348 2.14302893 0.05806220
L21: H -1
...CONTENT_TRUNCATED...
56345 -0.83967839 -0.15563473
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:90 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.
...CONTENT_TRUNCATED...
|0.181389|4.936|21269 5|0.206791|5.627|21275 6|0.224840|6.118|21279 7|0.232541|6.328|21286 8|0.250230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304

### E009 — DFT ground-state geometry optimization records
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4
...CONTENT_TRUNCATED...
04
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E010 — Geometry assignment across PBE0 and ωB97X-D branches
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21
...CONTENT_TRUNCATED...
04
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E011 — PBE0/def2-TZVP TDDFT calculation records
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274
...CONTENT_TRUNCATED...
structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.936|21269 5|0.206791|5.627|21275 6|0.224840|6.118|21279 7|0.232541|6.328|21286 8|0.250230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304

### E012 — ωB97X-D/def2-TZVP TDDFT calculation records
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.936|21269 5|0.206791|5.627|21275
...CONTENT_TRUNCATED...
04
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E013 — PBE0 functional specification
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|
...CONTENT_TRUNCATED...
structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.936|21269 5|0.206791|5.627|21275 6|0.224840|6.118|21279 7|0.232541|6.328|21286 8|0.250230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304

### E014 — Range-separated functional specification and implementation
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|212
...CONTENT_TRUNCATED...
21263 4|0.1
...CONTENT_TRUNCATED...
04
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E015 — Vertical and relaxed excitation geometry definitions
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|212
...CONTENT_TRUNCATED...
21263 4|0.18
...CONTENT_TRUNCATED...
04
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E016 — Root counts and singlet-state settings
- [orca_input] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/bundle/ORCA.inp:7 ::
L5: %maxcore 3000
L6: %tddft
L7:   nroots 10
L8:   maxdim 5
L9: end
L10: 
L11: * xyzfile 0 1 p-nitroaniline.xyz
- [orca_input] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/bundle/ORCA.inp:7 ::
L5: %maxcore 3000
L6: %tddft
L7:   nroots 10
L8:   maxdim 5
L9: end
L10: 
L11: * xyzfile 0 1 p-nitroaniline.xyz

### E017 — Excited-state job termination and excitation tables
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.936|21269 5|0.206791|5.627
...CONTENT_TRUNCATED...
04
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E018 — Excitation roots and orbital-gap observables
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.18
...CONTENT_TRUNCATED...
04
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E019 — Tamm–Dancoff approximation settings
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|2
...CONTENT_TRUNCATED...
263 4|0
...CONTENT_TRUNCATED...
0.260971|7.101|21304
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300
...CONTENT_TRUNCATED...
310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E020 — Electronic-state labels and root-matching provenance
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|2
...CONTENT_TRUNCATED...
263 4
...CONTENT_TRUNCATED...
0.260971|7.101|21304
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300
...CONTENT_TRUNCATED...
310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274|5.069|20323 7|0.202812|5.519|20329 8|0.208696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349

### E021 — PBE0 low-energy vertical excitation energies
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645
...CONTENT_TRUNCATED...
9 9|0.210920|5.739|20344 10|0.229820|6.254|20349
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:63 ::
L57: ## Conclusion
L58: 
L59: For *p*-nitroaniline, **ωB97X-D3(ωB97X-D)/def2-TZVP predicts systematically higher (by ~0.2–1.2 eV) TD-DFT excitation energies than PBE0/def2-
...CONTENT_TRUNCATED...
7395b` (job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

### E022 — ωB97X-D low-energy vertical excitation energies
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:142 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.
...CONTENT_TRUNCATED...
9|0.257003|6.993|21296 10|0.260971|7.101|21304
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:63 ::
L57: ## Conclusion
L58: 
L59: For *p*-nitroaniline, **ωB97X-D3(ωB97X-D)/def2-TZVP predicts systematically higher (by ~0.2–1.2 eV) TD-DFT excitation energies than PBE0/def2-T
...CONTENT_TRUNCATED...
b7395b` (job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

### E023 — State identity of extracted excitation energies
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:142 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.936|21269 5|
...CONTENT_TRUNCATED...
7003|6.993|21296 10|0.260971|7.101|21304
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:59 ::
L55: 4. **Dark S₁.** The lowest singlet (HOMO→LUMO) is nearly dark (*f* ≈ 0) in both methods, consistent with the charge-transfer character of that transition.
L56: 
L57: ## Co
...CONTENT_TRUNCATED...
369b7395b` (job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

### E024 — Excitation-energy units and wavelength conversions
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:142 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263
...CONTENT_TRUNCATED...
21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:59 ::
L55: 4. **Dark S₁.** The lowest singlet (HOMO→LUMO) is nearly dark (*f* ≈ 0) in both methods, consistent with the charge-transfer character of that transition.
L56: 
L57:
...CONTENT_TRUNCATED...
95b` (job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

### E025 — Cross-functional matching of singlet transitions
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.
...CONTENT_TRUNCATED...
210920|5.739|20344 10|0.229820|6.254|20349
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:63 ::
L57: ## Conclusion
L58: 
L59: For *p*-nitroaniline, **ωB97X-D3(ωB97X-D)/def2-TZVP predicts systematically higher (by ~0.2–1.2 eV) TD-DFT excitation energies than PBE0/def2-TZV
...CONTENT_TRUNCATED...
69b7395b` (job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

### E026 — Functional-dependent excitation-energy differences
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:142 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4
...CONTENT_TRUNCATED...
21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:63 ::
L57: ## Conclusion
L58: 
L59: For *p*-nitroaniline, **ωB97X-D3(ωB97X-D)/def2-TZVP predicts systematically higher (by ~0.2–1.2 eV) TD-DFT excitation energies than PBE0/def
...CONTENT_TRUNCATED...
95b` (job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

### E027 — Oscillator strengths, wavelengths, and excitation energies
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:142 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181
...CONTENT_TRUNCATED...
9 9|0.257003|6.993|21296 10|0.260971|7.101|21304
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:59 ::
L55: 4. **Dark S₁.** The lowest singlet (HOMO→LUMO) is nearly dark (*f* ≈ 0) in both methods, consistent with the charge-transfer character of that transition.
L56: 
L57: #
...CONTENT_TRUNCATED...
7395b` (job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

### E028 — Range separation and global-hybrid interpretation
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:142 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0
...CONTENT_TRUNCATED...
41|6.328|21286 8|0.250230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:63 ::
L57: ## Conclusion
L58: 
L59: For *p*-nitroaniline, **ωB97X-D3(ωB97X-D)/def2-TZVP predicts systematically higher (by ~0.2–1.2 eV) TD-DFT excitation energi
...CONTENT_TRUNCATED...
3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

### E029 — Geometry and TDDFT-approximation limitations
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:142 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|2
...CONTENT_TRUNCATED...
263 4|0
...CONTENT_TRUNCATED...
230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:63 ::
L57: ## Conclusion
L58: 
L59: For *p*-nitroaniline, **ωB97X-D3(ωB97X-D)/def2-TZVP predicts systematically higher (by ~0.2–1.2 eV) TD-DFT excitation energies than PBE
...CONTENT_TRUNCATED...
(job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

### E030 — Raw-output provenance of paired excitation values
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300
...CONTENT_TRUNCATED...
310 4|0.
...CONTENT_TRUNCATED...
696|5.679|20339 9|0.210920|5.739|20344 10|0.229820|6.254|20349
- [final_report] job= session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4:63 ::
L57: ## Conclusion
L58: 
L59: For *p*-nitroaniline, **ωB97X-D3(ωB97X-D)/def2-TZVP predicts systematically higher (by ~0.2–1.2 eV) TD-DFT excitation energies than PBE
...CONTENT_TRUNCATED...
(job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/b999cb14-e507-47d9-b685-7c224098cb2d.trajectory.jsonl#model.completed.4.assistantTexts.4
I'll compose the report directly. Let me write it as the final answer (markdown), since the user asked for a "final markdown report".

Here is the complete report:

---

# TD-DFT Excitation Energies of *p*-Nitroaniline: PBE0 vs ωB97X-D

## Computational details

| Setting | Value |
|---------|-------|
| Molecule | *p*-nitroaniline (C₆H₆N₂O₂, 16 atoms, 72 electrons) |
| Geometry | Optimized with each functional (TightSCF + OPT) |
| Basis set | def2-TZVP (+ def2/J auxiliary) |
| Acceleration | RIJCOSX |
| Approach | TD-DFT within the Tamm–Dancoff approximation (TDA), 10 singlet roots |
| Software | ORCA 6.0.0 |

> **Note on the ωB97X-D keyword.** ORCA does not recognize the keyword `wB97X-D`. The plain ωB97X-D functional is implemented in ORCA only as its D3-dispersion variant, invoked with `wB97X-D3`. The ωB97X-D results below therefore refer to **ωB97X-D3/def2-TZVP**, which is the standard ORCA realization of the ωB97X-D range-separated hybrid. The initial `wB97X-D` submission failed with `UNRECOGNIZED OR DUPLICATED KEYWORD` and was corrected before the successful run.

## Frontier orbital energies

| Quantity | PBE0 | ωB97X-D3 |
|----------|------|----------|
| HOMO (eV) | −6.72 | −8.99 |
| LUMO (eV) | −2.63 | −0.77 |
| HOMO–LUMO gap (eV) | 4.09 | 8.21 |

ωB97X-D3 raises the gap by ~4.1 eV, primarily by lowering the HOMO far more than the LUMO — the expected consequence of long-range exact exchange, which destabilizes the occupied π orbitals and strongly
...CONTENT_TRUNCATED...
t ωB97X-D3 blue-shifts it from 280 nm to 266 nm.

3. **State reordering.** The character and ordering of states differ between functionals. For example, PBE0's S₂–S₄ cluster (local π→π*) is compressed, while under ωB97X-D3 some higher-lying states gain significant oscillator strength (S₆ at *f* = 0.31 vs PBE0 where the comparable bright band was S₇ at *f* = 0.16). The absolute ordering of bright states is not preserved across the two functionals.

4. **Dark S₁.** The lowest singlet (HOMO→LUMO) is nearly dark (*f* ≈ 0) in both methods, consistent with the charge-transfer character of that transition.

## Conclusion

For *p*-nitroaniline, **ωB97X-D3(ωB97X-D)/def2-TZVP predicts systematically higher (by ~0.2–1.2 eV) TD-DFT excitation energies than PBE0/def2-TZVP**, with the divergence increasing at higher energy where charge-transfer character dominates. The strongest (ICT) absorption is predicted near **280 nm (PBE0)** vs **266 nm (ωB97X-D3)**. Given that range-separated functionals are generally more reliable for the CT/ICT excitations that dominate this push–pull molecule, the ωB97X-D3 excitation energies are the more trustworthy of the two for quantitative comparison with experiment.

---

**Evidence.** Run `candidate_run_p-nitroaniline_20260911_191812_f8331947`. PBE0 record `ORCA_4369b7395b` (job `job_a3a4673ed742_001`, Slurm 27666264); ωB97X-D3 record `ORCA_fa6e704e53` (job `job_5b116c14dbf7_001`, Slurm 27666272). Both terminated normally (exit code 0).
