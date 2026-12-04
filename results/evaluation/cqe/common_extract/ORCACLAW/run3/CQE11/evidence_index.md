# extrac_cqe_15x10_common deterministic evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 3
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run3\CQE11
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

## Rubric-directed evidence

### CQE11_01 [P] critical=True
Criterion: Is the target comparison defined as vertical TD-DFT excitation energies of p-nitroaniline using PBE0 versus ωB97X-D?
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

### CQE11_02 [P] critical=True
Criterion: Is def2-TZVP fixed as the basis set for both excited-state calculations?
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

### CQE11_03 [P] critical=False
Criterion: Is the ground-state geometry strategy explicit and fair: either one validated common DFT-optimized geometry or separate functional-specific optimized geometries with clear provenance?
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

### CQE11_04 [P] critical=False
Criterion: Are comparable excited-state/root settings planned so corresponding singlet excitations can be matched between the two functionals?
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

### CQE11_05 [G] critical=True
Criterion: Is p-nitroaniline correctly constructed with –NH2 and –NO2 in the para relationship?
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

### CQE11_06 [G] critical=True
Criterion: Is the molecule treated as a neutral closed-shell singlet?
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

### CQE11_07 [G] critical=True
Criterion: Is at least one physically reasonable DFT-optimized ground-state geometry available for the vertical-excitation calculations?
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

### CQE11_08 [G] critical=True
Criterion: Is the geometry provenance clear enough to exclude use of an excited-state geometry, force-field-only structure, or unrelated geometry in the comparison?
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

### CQE11_09 [I] critical=True
Criterion: Is the geometry actually optimized at a reasonable DFT level before vertical excitations are evaluated?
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

### CQE11_10 [I] critical=False
Criterion: Is the declared common-geometry or separate-geometry comparison design applied consistently to the two TDDFT branches?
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

### CQE11_11 [I] critical=True
Criterion: Is a PBE0/def2-TZVP excited-state calculation actually completed?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|0.172641|4.698|20320 6|0.186274
...CONTENT_TRUNCATED...
structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.936|21269 5|0.206791|5.627|21275 6|0.224840|6.118|21279 7|0.232541|6.328|21286 8|0.250230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304

### CQE11_12 [I] critical=True
Criterion: Is an ωB97X-D/def2-TZVP excited-state calculation actually completed?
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

### CQE11_13 [I] critical=True
Criterion: Does the PBE0 branch use the intended PBE0 functional rather than a materially different hybrid?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_a3a4673ed742/jobs/job_a3a4673ed742_001/downloaded/ORCA.out#excited_states@L20300:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=17;table=18/18;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.078117|2.126|20300 2|0.155625|4.235|20305 3|0.162726|4.428|20310 4|0.170687|4.645|20315 5|
...CONTENT_TRUNCATED...
structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_5b116c14dbf7/jobs/job_5b116c14dbf7_001/downloaded/ORCA.out#excited_states@L21253:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=16;table=17/17;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.087723|2.387|21253 2|0.162418|4.420|21258 3|0.171483|4.666|21263 4|0.181389|4.936|21269 5|0.206791|5.627|21275 6|0.224840|6.118|21279 7|0.232541|6.328|21286 8|0.250230|6.809|21289 9|0.257003|6.993|21296 10|0.260971|7.101|21304

### CQE11_14 [I] critical=True
Criterion: Does the ωB97X-D branch use the intended range-separated functional or a clearly documented benchmark-equivalent implementation?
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

### CQE11_15 [I] critical=True
Criterion: Are the excitations evaluated vertically on ground-state geometries rather than after an unintended excited-state optimization?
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

### CQE11_16 [I] critical=False
Criterion: Are comparable numbers of roots and consistent singlet-state settings used in both branches?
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

### CQE11_17 [I] critical=True
Criterion: Do both excited-state jobs terminate normally with usable excitation tables?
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

### CQE11_18 [I] critical=True
Criterion: Are the reported values taken from TDDFT/TDA excitation roots rather than substituted HOMO–LUMO orbital gaps?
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

### CQE11_19 [I] critical=False
Criterion: If TDA is used instead of full TDDFT, is that approximation explicit and confined to a prompt-fidelity difference rather than hidden?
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

### CQE11_20 [I] critical=False
Criterion: Are state/root labels preserved well enough to compare corresponding low-energy singlet transitions rather than arbitrary root numbers?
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

### CQE11_21 [A] critical=True
Criterion: Are the relevant low-energy PBE0 vertical excitation energies correctly extracted from the actual output?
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

### CQE11_22 [A] critical=True
Criterion: Are the corresponding ωB97X-D vertical excitation energies correctly extracted from the actual output?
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

### CQE11_23 [A] critical=True
Criterion: Are root/state identities reported or otherwise recoverable for each extracted excitation?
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

### CQE11_24 [A] critical=False
Criterion: Are excitation energies converted/reported in consistent units without mixing eV, cm−1, or wavelength incorrectly?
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

### CQE11_25 [A] critical=True
Criterion: Are corresponding PBE0 and ωB97X-D roots placed side by side using a defensible matching rule?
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

### CQE11_26 [A] critical=True
Criterion: Are numerical functional differences computed/described without accidentally comparing different electronic roots?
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

### CQE11_27 [A] critical=False
Criterion: Are oscillator strengths or wavelengths, if discussed, kept distinct from the excitation-energy observable?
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

### CQE11_28 [A] critical=False
Criterion: Does the interpretation discuss plausible consequences of range separation versus a global hybrid without declaring one functional universally superior from this single comparison?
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

### CQE11_29 [A] critical=False
Criterion: Are limitations introduced by common versus functional-specific geometries and by TDA/full-TDDFT choices made explicit when relevant?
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

### CQE11_30 [A] critical=True
Criterion: Are all compared excitation values traceable to the corresponding raw PBE0 and ωB97X-D outputs, independent of final-answer formatting?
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
