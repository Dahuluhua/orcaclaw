# extrac_cqe_15x10_common deterministic evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 5
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run5\CQE11
Indexed calculations=5; normal terminations=4; logical jobs=5; scientific artifacts=41
Artifact extensions: .engrad=2, .err=5, .inp=6, .json=5, .jsonl=3, .opt=2, .txt=9, .xyz=9

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
pna_pbe0_geomopt | 1/1 | NORMAL | ! PBE0 def2-TZVP def2/J RIJCOSX ; ! TightSCF Opt | 0/1 | -491.758495357359// | ;0 | DIPOLE;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;p-nitroaniline.xyz
pna_pbe0_tddft | 1/1 | NORMAL | ! PBE0 def2-TZVP def2/J RIJCOSX ; ! TightSCF | 0/1 | -491.608773633206// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.property.txt
pna_wb97xd3_geomopt | 1/1 | NORMAL | ! wB97X-D3 def2-TZVP def2/J RIJCOSX ; ! TightSCF Opt | 0/1 | -492.164320369251// | ;0 | DIPOLE;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;p-nitroaniline.xyz
pna_wb97xd3_tddft | 1/1 | NORMAL | ! wB97X-D3 def2-TZVP def2/J RIJCOSX ; ! TightSCF | 0/1 | -492.009574746987// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.property.txt
pna_wb97xd_geomopt | 1/0 | FAILED(exit=4) | ! wB97X-D def2-TZVP def2/J RIJCOSX ; ! TightSCF Opt | 0/1 | // | ;0 | | p-nitroaniline.xyz

## High-value scientific sidecars
- artifacts/inputs/p-nitroaniline.xyz | bytes=1254
- artifacts/remote/submissions/sub_06c635758784/jobs/job_06c635758784_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_06c635758784/jobs/job_06c635758784_001/downloaded/ORCA.xyz | bytes=1254
- artifacts/remote/submissions/sub_06c635758784/jobs/job_06c635758784_001/downloaded/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_76edb1de11fc/jobs/job_76edb1de11fc_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_76edb1de11fc/jobs/job_76edb1de11fc_001/downloaded/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_fc141b2ce8ac/jobs/job_fc141b2ce8ac_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_fc141b2ce8ac/jobs/job_fc141b2ce8ac_001/downloaded/ORCA.xyz | bytes=1254
- artifacts/remote/submissions/sub_fc141b2ce8ac/jobs/job_fc141b2ce8ac_001/downloaded/p-nitroaniline.xyz | bytes=725

## Rubric-directed evidence

### CQE11_01 [P] critical=True
Criterion: Is the target comparison defined as vertical TD-DFT excitation energies of p-nitroaniline using PBE0 versus ωB97X-D?
- [trace] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.jsonl#L23:assistant_tool_batch:6 ::
L1: timestamp=2026-09-12T07:11:39.613Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remo
...CONTENT_TRUNCATED...
hs": ["inputs/pna_wb97xd_geomopt.inp"], "resources": {"maxcore_mb": 1800, "mem_mb": 9000, "np
...CONTENT_TRUNCATED...
60e70"}
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:132 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_02 [P] critical=True
Criterion: Is def2-TZVP fixed as the basis set for both excited-state calculations?
- [trace] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.jsonl#L23:assistant_tool_batch:5 ::
L1: timestamp=2026-09-12T07:11:39.613Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_jobs id=
...CONTENT_TRUNCATED...
nput_relpaths": ["inputs/pna_wb97xd_geomopt.inp"], "resources": {"maxcore_mb": 1800, "mem_mb": 9000, "nprocs": 4}, "run_id": "
...CONTENT_TRUNCATED...
60e70"}
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_03 [P] critical=False
Criterion: Is the ground-state geometry strategy explicit and fair: either one validated common DFT-optimized geometry or separate functional-specific optimized geometries with clear provenance?
- [trace] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.jsonl#L23:assistant_tool_batch:5 ::
L1: timestamp=2026-09-12T07:11:39.613Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca_
...CONTENT_TRUNCATED...
_wb97xd_geomopt.inp"], "resources": {"maxc
...CONTENT_TRUNCATED...
n_p-nitroaniline_20260912_150716_c4e60e70"}
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L
...CONTENT_TRUNCATED...
|0.184211|5.013|1602 5|0.225959|6.149|1608 6|0.242581|6.601|1613 7|0.248176|6.753|1619 8|0.267270|7.273|1625 9|0.277868|7.561|1629 10|0.279264|7.599|1638

### CQE11_04 [P] critical=False
Criterion: Are comparable excited-state/root settings planned so corresponding singlet excitations can be matched between the two functionals?
- [trace] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.jsonl#L23:assistant_tool_batch:5 ::
L1: timestamp=2026-09-12T07:11:39.613Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_
...CONTENT_TRUNCATED...
["inputs/pna_wb97xd_geomopt.inp"], "resources": {"maxcore_mb": 1800, "mem_mb": 90
...CONTENT_TRUNCATED...
150716_c4e60e70"}
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:92 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.
...CONTENT_TRUNCATED...
|4.833|1597 4|0.184211|5.013|1602 5|0.225959|6.149|1608 6|0.242581|6.601|1613 7|0.248176|6.753|1619 8|0.267270|7.273|1625 9|0.277868|7.561|1629 10|0.279264|7.599|1638

### CQE11_05 [G] critical=True
Criterion: Is p-nitroaniline correctly constructed with –NH2 and –NO2 in the para relationship?
- [geometry] job=ORCA artifacts/remote/submissions/sub_06c635758784/jobs/job_06c635758784_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/remote/submissions/sub_06c635758784/jobs/job_06c635758784_001/d
...CONTENT_TRUNCATED...
0.00024222
L20: H -1.91897728 2.14716634 0.00130371
L21: H -1.91898140 -2.14715972 0.00069925
L22: H -3.97354594 0.85799144 -0.00450476
L23: H -3.97354709 -0.85798404 -0.00473672
- [geometry] job=p-nitroaniline artifacts/inputs/p-nitroaniline.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/inputs/p-nitroaniline.xyz
L3: atom_count=16; formula=C6H6N2O2;
...CONTENT_TRUNCATED...
0.00018586
L20: H -1.91890684 2.14863023 0.00149405
L21: H -1.91891692 -2.14862901 0.00089893
L22: H -3.97054164 0.85876740 -0.00501792
L23: H -3.97054046 -0.85875677 -0.00524570

### CQE11_06 [G] critical=True
Criterion: Is the molecule treated as a neutral closed-shell singlet?
- [geometry] job=ORCA artifacts/remote/submissions/sub_06c635758784/jobs/job_06c635758784_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/remote/submissions/sub_06c635758784/jobs/job_06c635758784_001/downloa
...CONTENT_TRUNCATED...
8990 -0.00024222
L20: H -1.91897728 2.14716634 0.00130371
L21: H -1.91898140 -2.14715972 0.00069925
L22: H -3.97354594 0.85799144 -0.00450476
L23: H -3.97354709 -0.85798404 -0.00473672
- [geometry] job=p-nitroaniline artifacts/inputs/p-nitroaniline.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/inputs/p-nitroaniline.xyz
L3: atom_count=16; formula=C6H6N2O2; coordi
...CONTENT_TRUNCATED...
5528 -0.00018586
L20: H -1.91890684 2.14863023 0.00149405
L21: H -1.91891692 -2.14862901 0.00089893
L22: H -3.97054164 0.85876740 -0.00501792
L23: H -3.97054046 -0.85875677 -0.00524570

### CQE11_07 [G] critical=True
Criterion: Is at least one physically reasonable DFT-optimized ground-state geometry available for the vertical-excitation calculations?
- [geometry] job=ORCA artifacts/remote/submissions/sub_06c635758784/jobs/job_06c635758784_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/remote/submissions/sub_06c635758784/jobs/job_06c6357
...CONTENT_TRUNCATED...
L20: H -1.91897728 2.14716634 0.00130371
L21: H -1.91898140 -2.14715972 0.00069925
L22: H -3.97354594 0.85799144 -0.00450476
L23: H -3.97354709 -0.85798404 -0.00473672
- [geometry] job=p-nitroaniline artifacts/inputs/p-nitroaniline.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/inputs/p-nitroaniline.xyz
L3: atom_count=16; formula
...CONTENT_TRUNCATED...
L20: H -1.91890684 2.14863023 0.00149405
L21: H -1.91891692 -2.14862901 0.00089893
L22: H -3.97054164 0.85876740 -0.00501792
L23: H -3.97054046 -0.85875677 -0.00524570

### CQE11_08 [G] critical=True
Criterion: Is the geometry provenance clear enough to exclude use of an excited-state geometry, force-field-only structure, or unrelated geometry in the comparison?
- [geometry] job=ORCA artifacts/remote/submissions/sub_06c635758784/jobs/job_06c635758784_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/remote/submissions/sub_06c635758784/jobs/job_
...CONTENT_TRUNCATED...
-1.91897728 2.14716634 0.00130371
L21: H -1.91898140 -2.14715972 0.00069925
L22: H -3.97354594 0.85799144 -0.00450476
L23: H -3.97354709 -0.85798404 -0.00473672
- [geometry] job=p-nitroaniline artifacts/inputs/p-nitroaniline.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/inputs/p-nitroaniline.xyz
L3: atom_count=16;
...CONTENT_TRUNCATED...
-1.91890684 2.14863023 0.00149405
L21: H -1.91891692 -2.14862901 0.00089893
L22: H -3.97054164 0.85876740 -0.00501792
L23: H -3.97054046 -0.85875677 -0.00524570

### CQE11_09 [I] critical=True
Criterion: Is the geometry actually optimized at a reasonable DFT level before vertical excitations are evaluated?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|1597 4|0.18421
...CONTENT_TRUNCATED...
99|1638
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_10 [I] critical=False
Criterion: Is the declared common-geometry or separate-geometry comparison design applied consistently to the two TDDFT branches?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.83
...CONTENT_TRUNCATED...
99|1638
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_11 [I] critical=True
Criterion: Is a PBE0/def2-TZVP excited-state calculation actually completed?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|1597 4|0.184211|5.013|1602 5|0.225959|6.149|1608 6|0.242581|6.601|1613 7|0.248176|6.753|1619 8|0.267270|7.273|1625 9|0.277868|7.561|1629 10|0.279264|7.599|1638

### CQE11_12 [I] critical=True
Criterion: Is an ωB97X-D/def2-TZVP excited-state calculation actually completed?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|1597 4|0.184211|5.013|1602 5|0.225959|6.149|1608
...CONTENT_TRUNCATED...
99|1638
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_13 [I] critical=True
Criterion: Does the PBE0 branch use the intended PBE0 functional rather than a materially different hybrid?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|1597 4|0.184211|5.013|1602 5|0.225959|6.149|1608 6|0.242581|6.601|1613 7|0.248176|6.753|1619 8|0.267270|7.273|1625 9|0.277868|7.561|1629 10|0.279264|7.599|1638

### CQE11_14 [I] critical=True
Criterion: Does the ωB97X-D branch use the intended range-separated functional or a clearly documented benchmark-equivalent implementation?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.17
...CONTENT_TRUNCATED...
99|1638
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_15 [I] critical=True
Criterion: Are the excitations evaluated vertically on ground-state geometries rather than after an unintended excited-state optimization?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177
...CONTENT_TRUNCATED...
99|1638
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_16 [I] critical=False
Criterion: Are comparable numbers of roots and consistent singlet-state settings used in both branches?
- [orca_input] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/bundle/ORCA.inp:4 ::
L2: ! TightSCF
L3: %tddft
L4:   NRoots 10
L5:   MaxDim 100
L6: end
L7: %pal nprocs 4 end
L8: %maxcore 1800
L9: * xyz 0 1
L10:   O           2.69745968153127      1.075542564464
...CONTENT_TRUNCATED...
0.00098033027775
L12:   N           2.12991045603268      0.0000075
...CONTENT_TRUNCATED...
0      0.00299740650930
- [orca_input] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/bundle/ORCA.inp:4 ::
L2: ! TightSCF
L3: %tddft
L4:   NRoots 10
L5:   MaxDim 100
L6: end
L7: %pal nprocs 4 end
L8: %maxcore 1800
L9: * xyz 0 1
L10:   O           2.70378808227177      1.072984845722
...CONTENT_TRUNCATED...
0.00071905556872
L12:   N           2.13659059761667     -0.00000702178592     -0.00043098446307
L13:   N          -3.45867041782901      0.00000258577108      0.00270891784946

### CQE11_17 [I] critical=True
Criterion: Do both excited-state jobs terminate normally with usable excitation tables?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|1597 4|0.184211|5.013|1602 5|0.225959|6.1
...CONTENT_TRUNCATED...
99|1638
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_18 [I] critical=True
Criterion: Are the reported values taken from TDDFT/TDA excitation roots rather than substituted HOMO–LUMO orbital gaps?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|1597 4|0
...CONTENT_TRUNCATED...
99|1638
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_19 [I] critical=False
Criterion: If TDA is used instead of full TDDFT, is that approximation explicit and confined to a prompt-fidelity difference rather than hidden?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4
...CONTENT_TRUNCATED...
4.833|1
...CONTENT_TRUNCATED...
99|1638
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_20 [I] critical=False
Criterion: Are state/root labels preserved well enough to compare corresponding low-energy singlet transitions rather than arbitrary root numbers?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4
...CONTENT_TRUNCATED...
4.833
...CONTENT_TRUNCATED...
99|1638
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:141 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0.200060|5.444|1567 6|0.219778|5.980|1574 7|0.234496|6.381|1578 8|0.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590

### CQE11_21 [A] critical=True
Criterion: Are the relevant low-energy PBE0 vertical excitation energies correctly extracted from the actual output?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:141 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.7
...CONTENT_TRUNCATED...
581 9|0.249130|6.779|1586 10|0.253951|6.910|1590
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3 predict
...CONTENT_TRUNCATED...
4e60e70`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

### CQE11_22 [A] critical=True
Criterion: Are the corresponding ωB97X-D vertical excitation energies correctly extracted from the actual output?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|1597 4|0.184211
...CONTENT_TRUNCATED...
5 9|0.277868|7.561|1629 10|0.279264|7.599|1638
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3 predicts
...CONTENT_TRUNCATED...
c4e60e70`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

### CQE11_23 [A] critical=True
Criterion: Are root/state identities reported or otherwise recoverable for each extracted excitation?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|1597 4|0.184211|5.013|1602
...CONTENT_TRUNCATED...
277868|7.561|1629 10|0.279264|7.599|1638
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3 predicts th
...CONTENT_TRUNCATED...
16_c4e60e70`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

### CQE11_24 [A] critical=False
Criterion: Are excitation energies converted/reported in consistent units without mixing eV, cm−1, or wavelength incorrectly?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|15
...CONTENT_TRUNCATED...
73|1625 9|0.277868|7.561|1629 10|0.279264|7.599|1638
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3 predi
...CONTENT_TRUNCATED...
60e70`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

### CQE11_25 [A] critical=True
Criterion: Are corresponding PBE0 and ωB97X-D roots placed side by side using a defensible matching rule?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:141 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.169863|4.622|1557 4|0.175621|4.779|1562 5|0
...CONTENT_TRUNCATED...
0.249130|6.779|1586 10|0.253951|6.910|1590
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3 predicts t
...CONTENT_TRUNCATED...
6_c4e60e70`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

### CQE11_26 [A] critical=True
Criterion: Are numerical functional differences computed/described without accidentally comparing different electronic roots?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|159
...CONTENT_TRUNCATED...
73|1625 9|0.277868|7.561|1629 10|0.279264|7.599|1638
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3 predi
...CONTENT_TRUNCATED...
60e70`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

### CQE11_27 [A] critical=False
Criterion: Are oscillator strengths or wavelengths, if discussed, kept distinct from the excitation-energy observable?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4.211|1587 2|0.174259|4.742|1592 3|0.177598|4.833|1597 4|0.
...CONTENT_TRUNCATED...
625 9|0.277868|7.561|1629 10|0.279264|7.599|1638
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3 predict
...CONTENT_TRUNCATED...
4e60e70`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

### CQE11_28 [A] critical=False
Criterion: Does the interpretation discuss plausible consequences of range separation versus a global hybrid without declaring one functional universally superior from this single comparison?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW
...CONTENT_TRUNCATED...
0.248176|6.753|1619 8|0.267270|7.273|1625 9|0.277868|7.561|1629 10|0.279264|7.599|1638
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer,
...CONTENT_TRUNCATED...
successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

### CQE11_29 [A] critical=False
Criterion: Are limitations introduced by common versus functional-specific geometries and by TDA/full-TDDFT choices made explicit when relevant?
- [structured] job=pna_wb97xd3_tddft normal=True artifacts/remote/submissions/sub_c8bac84754ce/jobs/job_c8bac84754ce_001/downloaded/ORCA.out#excited_states@L1587:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154746|4
...CONTENT_TRUNCATED...
4.833|1
...CONTENT_TRUNCATED...
.267270|7.273|1625 9|0.277868|7.561|1629 10|0.279264|7.599|1638
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3
...CONTENT_TRUNCATED...
`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

### CQE11_30 [A] critical=True
Criterion: Are all compared excitation values traceable to the corresponding raw PBE0 and ωB97X-D outputs, independent of final-answer formatting?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_7647bb915914/jobs/job_7647bb915914_001/downloaded/ORCA.out#excited_states@L1548:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149722|4.074|1548 2|0.161469|4.394|1553 3|0.16
...CONTENT_TRUNCATED...
.238937|6.502|1581 9|0.249130|6.779|1586 10|0.253951|6.910|1590
- [final_report] job= session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4:75 ::
L69: | S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |
L70: 
L71: For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3
...CONTENT_TRUNCATED...
`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/7ac7cd2d-e8a3-42e1-acd9-39b9602a750a.trajectory.jsonl#model.completed.8.assistantTexts.4
All data reconciled. Both TD-DFT jobs completed normally (record ORCA_19d1120782 for PBE0, ORCA_d2520a9800 for ωB97X-D3), both with exit_code 0 and normal termination. The single application failure was the initial `wB97X-D` keyword (corrected to `wB97X-D3`). All 10 roots captured for both functionals.

Now I'll write the final markdown report.

---

# TD-DFT Excitation Energies of p-Nitroaniline: PBE0 vs. ωB97X-D

**System:** p-nitroaniline (C₆H₆N₂O₂, 16 atoms, 72 electrons, closed-shell singlet)
**Software:** ORCA 6.0.0
**Basis set:** def2-TZVP (with def2/J auxiliary basis and RIJCOSX approximation, common to both methods)

## ⚠️ Method note on "ωB97X-D"

ORCA 6 does **not** expose the original Chai–Head-Gordon **ωB97X-D** functional (2008, with Grimme D2 dispersion) as a standalone keyword. An initial input using `wB97X-D` failed with `UNRECOGNIZED OR DUPLICATED KEYWORD(S)`. The calculation was therefore performed with **ωB97X-D3** (`wB97X-D3` in ORCA), the D3-corrected successor that retains the same range-separated hybrid core (α = 0.25, ω tuned; short-range 22.2% HF → long-range 100% HF). This is the standard modern interpretation of an "ωB97X-D" request. The two methods differ in the *dispersion* treatment (D3 vs. none) and, far more importantly for TD-DFT, in the *range-separation* of the exchange functional itself.

## Calculation protocol

For each functional the geometry was optimized at that level, then a vertical TD-DFT calculation (10 singlet
...CONTENT_TRUNCATED...
ement that range separation provides — global hybrids like PBE0 are known to underestimate ICT excitation energies, and ωB97X-D3 corrects this by lifting the spurious self-interaction/charge-transfer error.

4. **Dark lowest state.** In both methods S₁ carries negligible oscillator strength (f ≈ 0), a dark n→π*/π→π* state that lies just below the bright ICT state.

## Conclusion

| Quantity | PBE0 | ωB97X-D3 | Δ (ωB97X-D3 − PBE0) |
|---|---|---|---|
| Bright ICT excitation | 4.394 eV (282 nm) | 4.833 eV (257 nm) | +0.44 eV |
| HOMO–LUMO gap | 4.695 eV | 8.526 eV | +3.83 eV |
| S₁ (dark) | 4.074 eV | 4.211 eV | +0.14 eV |

For p-nitroaniline's low-energy UV absorption dominated by intramolecular charge transfer, **ωB97X-D3 predicts the bright ICT band ~0.44 eV higher in energy than PBE0** (257 nm vs. 282 nm). This is the expected and well-established consequence of range-separated hybrid functionals for charge-transfer chromophores, and ωB97X-D3 is generally regarded as the more physically faithful description of the ICT excited state. All 10 roots use the same def2-TZVP basis and identical convergence settings, so the observed differences are attributable to the exchange–correlation functional (and its D3 dispersion term) alone.

---

*Run: `candidate_run_p-nitroaniline_20260912_150716_c4e60e70`. All four successful calculations terminated normally (exit_code 0). The sole failure was a keyword-name issue (`wB97X-D` → `wB97X-D3`), not a scientific problem.*
