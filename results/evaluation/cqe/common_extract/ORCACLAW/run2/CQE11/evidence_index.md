# extrac_cqe_15x10_common deterministic evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 2
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run2\CQE11
Indexed calculations=8; normal terminations=4; logical jobs=6; scientific artifacts=54
Artifact extensions: .engrad=2, .err=7, .inp=6, .json=5, .jsonl=3, .opt=3, .txt=13, .xyz=15

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
pna_pbe0_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP def2/J RIJCOSX TightSCF Opt | 0/1 | -491.773134246856// | ;0 | DIPOLE;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;p-nitroaniline.xyz
pna_pbe0_tddft | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP def2/J RIJCOSX TightSCF | 0/1 | -491.623409028913// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.property.txt
pna_wb97xd_opt | 1/1 | NORMAL | ! WB97X-D3BJ def2-TZVP def2/J RIJCOSX TightSCF Opt | 0/1 | -492.465221907088// | ;0 | DIPOLE;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz;p-nitroaniline.xyz
pna_wb97xd_tddft | 1/1 | NORMAL | ! WB97X-D3BJ def2-TZVP def2/J RIJCOSX TightSCF | 0/1 | -492.309098215560// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.property.txt
pna_pbe0_def2tzvp | 2/0 | FAILED(exit=) | ! PBE0 D3BJ def2-TZVP def2/J RIJCOSX TightSCF Opt | 0/1 | // | ;0 | |
pna_wb97xd_def2tzvp | 2/0 | FAILED(exit=10) | ! WB97X-D3BJ def2-TZVP def2/J RIJCOSX TightSCF Opt | 0/1 | // | ;0 | POPULATIONS;SPIN_DENSITY;TDDFT | ORCA.opt;ORCA.property.txt;ORCA.xyz;p-nitroaniline.xyz

## High-value scientific sidecars
- artifacts/inputs/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_274fa56fed3a/jobs/job_274fa56fed3a_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46eb7113_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46eb7113_001/downloaded/ORCA.xyz | bytes=1254
- artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46eb
...CONTENT_TRUNCATED...
-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_d97797a29c4d/jobs/job_d97797a29c4d_001/downloaded/ORCA.xyz | bytes=1254
- artifacts/remote/submissions/sub_d97797a29c4d/jobs/job_d97797a29c4d_001/downloaded/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_de143cd59fd1/jobs/job_de143cd59fd1_001/bundle/p-nitroaniline.xyz | bytes=725
- artifacts/remote/submissions/sub_de143cd59fd1/jobs/job_de143cd59fd1_001/downloaded/p-nitroaniline.xyz | bytes=725

## Rubric-directed evidence

### CQE11_01 [P] critical=True
Criterion: Is the target comparison defined as vertical TD-DFT excitation energies of p-nitroaniline using PBE0 versus ωB97X-D?
- [trace] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.jsonl#L25:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T13:21:36.215Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remo
...CONTENT_TRUNCATED...
": ["inputs/pna_wb97xd_def2tzvp.inp"], "resources": {"maxcore_mb": 2000, "mem_mb": 20000, "np
...CONTENT_TRUNCATED...
"}
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:136 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.169872|4.622|1633 4|0.175716|4.781|1638 5|0.200142|5.446|1643 6|0.219773|5.980|1650 7|0.234499|6.381|1654 8|0.239082|6.506|1657 9|0.248722|6.768|1662 10|0.249163|6.780|1669

### CQE11_02 [P] critical=True
Criterion: Is def2-TZVP fixed as the basis set for both excited-state calculations?
- [trace] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.jsonl#L25:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T13:21:36.215Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_jobs id=
...CONTENT_TRUNCATED...
ut_relpaths": ["inputs/pna_wb97xd_def2tzvp.inp"], "resources": {"maxcore_mb": 2000, "mem_mb": 20000, "nprocs": 8}, "run_id": "
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:85 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_03 [P] critical=False
Criterion: Is the ground-state geometry strategy explicit and fair: either one validated common DFT-optimized geometry or separate functional-specific optimized geometries with clear provenance?
- [trace] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.jsonl#L25:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T13:21:36.215Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca_
...CONTENT_TRUNCATED...
b97xd_def2tzvp.inp"], "resources": {"maxco
...CONTENT_TRUNCATED...
n_p-nitroaniline_20260910_212009_c632dc6c"}
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_
...CONTENT_TRUNCATED...
|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_04 [P] critical=False
Criterion: Are comparable excited-state/root settings planned so corresponding singlet excitations can be matched between the two functionals?
- [trace] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.jsonl#L25:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T13:21:36.215Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_
...CONTENT_TRUNCATED...
"inputs/pna_wb97xd_def2tzvp.inp"], "resources": {"maxcore_mb": 2000, "mem_mb": 20
...CONTENT_TRUNCATED...
_212009_c632dc6c"}
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:85 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|
...CONTENT_TRUNCATED...
|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_05 [G] critical=True
Criterion: Is p-nitroaniline correctly constructed with –NH2 and –NO2 in the para relationship?
- [geometry] job=ORCA artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46eb7113_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46eb7113_001/d
...CONTENT_TRUNCATED...
0.00012020
L20: H -1.92268154 2.14929788 0.00266961
L21: H -1.92269265 -2.14928950 0.00205262
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_06 [G] critical=True
Criterion: Is the molecule treated as a neutral closed-shell singlet?
- [geometry] job=ORCA artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46eb7113_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46eb7113_001/downloa
...CONTENT_TRUNCATED...
8829 -0.00012020
L20: H -1.92268154 2.14929788 0.00266961
L21: H -1.92269265 -2.14928950 0.00205262
L22: H -3.9773
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_07 [G] critical=True
Criterion: Is at least one physically reasonable DFT-optimized ground-state geometry available for the vertical-excitation calculations?
- [geometry] job=ORCA artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46eb7113_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46e
...CONTENT_TRUNCATED...
L20: H -1.92268154 2.14929788 0.00266961
L21: H -1.92269265 -2.1
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_08 [G] critical=True
Criterion: Is the geometry provenance clear enough to exclude use of an excited-state geometry, force-field-only structure, or unrelated geometry in the comparison?
- [geometry] job=ORCA artifacts/remote/submissions/sub_304b46eb7113/jobs/job_304b46eb7113_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/remote/submissions/sub_304b46eb7113/jobs/job_
...CONTENT_TRUNCATED...
-1.92268154 2.14929788 0.00266961
L21: H -1
...CONTENT_TRUNCATED...
31652 -0.85995211 -0.00821142
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.1
...CONTENT_TRUNCATED...
|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_09 [I] critical=True
Criterion: Is the geometry actually optimized at a reasonable DFT level before vertical excitations are evaluated?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.169872|4.622|1633 4|0.175716|
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_10 [I] critical=False
Criterion: Is the declared common-geometry or separate-geometry comparison design applied consistently to the two TDDFT branches?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.169872|4.622|
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_11 [I] critical=True
Criterion: Is a PBE0/def2-TZVP excited-state calculation actually completed?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.169872|4.622|1633 4|0.175716|4.781|1638 5|0.200142|5.446|1643 6|0.2
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_12 [I] critical=True
Criterion: Is an ωB97X-D/def2-TZVP excited-state calculation actually completed?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|167
...CONTENT_TRUNCATED...
1699
- [structured] job=pna_wb97xd_def2tzvp normal=False artifacts/remote/submissions/sub_96e850f3a396/jobs/job_96e850f3a396_001/downloaded/ORCA.out#excited_states@L1712:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=1;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.135979|3.700|1712 2|0.162485|4.421|1716 3|0.173546|4.722|1720 4|0.182495|4.966|1725 5|0.221142|6.018|1731 6|0.241066|6.560|1737 7|0.247635|6.738|1741 8|0.248687|6.767|1747 9|0.278031|7.566|1754 10|0.278608|7.581|1761

### CQE11_13 [I] critical=True
Criterion: Does the PBE0 branch use the intended PBE0 functional rather than a materially different hybrid?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.169872|4.622|1633 4|0.175716|4.781|1
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_14 [I] critical=True
Criterion: Does the ωB97X-D branch use the intended range-separated functional or a clearly documented benchmark-equivalent implementation?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4
...CONTENT_TRUNCATED...
0|4.915|1662
...CONTENT_TRUNCATED...
1699
- [structured] job=pna_wb97xd_def2tzvp normal=False artifacts/remote/submissions/sub_96e850f3a396/jobs/job_96e850f3a396_001/downloaded/ORCA.out#excited_states@L1712:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=1;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.135979|3.700|1712 2|0.162485|4.421|1716 3|0.173546|4.722|1720 4|0.182495|4.966|1725 5|0.221142|6.018|1731 6|0.241066|6.560|1737 7|0.247635|6.738|1741 8|0.248687|6.767|1747 9|0.278031|7.566|1754 10|0.278608|7.581|1761

### CQE11_15 [I] critical=True
Criterion: Are the excitations evaluated vertically on ground-state geometries rather than after an unintended excited-state optimization?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.16987
...CONTENT_TRUNCATED...
9163|6.780|1669
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4
...CONTENT_TRUNCATED...
0|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_16 [I] critical=False
Criterion: Are comparable numbers of roots and consistent singlet-state settings used in both branches?
- [orca_input] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/bundle/ORCA.inp:5 ::
L3: %maxcore 2000
L4: %tddft
L5:   nroots 10
L6:   maxdim 5
L7: end
L8: 
L9: * xyz 0 1
L10:   O           2.69527893203494      1.07556763463661     -0.00076520515069
L11:   O
...CONTENT_TRUNCATED...
0.00058642977773
L13:   N          -3.45355871728358      0.00000138
...CONTENT_TRUNCATED...
387      0.00010419262712
- [orca_input] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/bundle/ORCA.inp:5 ::
L3: %maxcore 2000
L4: %tddft
L5:   nroots 10
L6:   maxdim 5
L7: end
L8: 
L9: * xyz 0 1
L10:   O           2.70872378287627      1.07551514822998     -0.00167564503373
L11:   O
...CONTENT_TRUNCATED...
0.00115948054735
L13:   N          -3.46321428971403      0.00000175914562      0.00536450751196
L14:   C           0.67833201334813     -0.00000231683641      0.00010130639746

### CQE11_17 [I] critical=True
Criterion: Do both excited-state jobs terminate normally with usable excitation tables?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.169872|4.622|1633 4|0.175716|4.781|1638 5|0.200142|5.446
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_18 [I] critical=True
Criterion: Are the reported values taken from TDDFT/TDA excitation roots rather than substituted HOMO–LUMO orbital gaps?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.169872|4.622|1633 4|0.1
...CONTENT_TRUNCATED...
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_19 [I] critical=False
Criterion: If TDA is used instead of full TDDFT, is that approximation explicit and confined to a prompt-fidelity difference rather than hidden?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|
...CONTENT_TRUNCATED...
4.622|1633
...CONTENT_TRUNCATED...
0.249163|6.780|1669
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124
...CONTENT_TRUNCATED...
4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699

### CQE11_20 [I] critical=False
Criterion: Are state/root labels preserved well enough to compare corresponding low-energy singlet transitions rather than arbitrary root numbers?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124
...CONTENT_TRUNCATED...
4.915|
...CONTENT_TRUNCATED...
0|0.279270|7.599|1699
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|
...CONTENT_TRUNCATED...
4.622|1633 4|0.175716|4.781|1638 5|0.200142|5.446|1643 6|0.219773|5.980|1650 7|0.234499|6.381|1654 8|0.239082|6.506|1657 9|0.248722|6.768|1662 10|0.249163|6.780|1669

### CQE11_21 [A] critical=True
Criterion: Are the relevant low-energy PBE0 vertical excitation energies correctly extracted from the actual output?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.169872|4.622|1633 4|0.17571
...CONTENT_TRUNCATED...
|1657 9|0.248722|6.768|1662 10|0.249163|6.780|1669
- [final_report] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5:3 ::
L1: I have all the evidence I need. Let me compose the final report directly in my response (the report is the deliverable the user asked for).
L2: 
L3: # TD-DFT 激发能比较：对硝基苯
...CONTENT_TRUNCATED...
L27: |---|---|
L28: | PBE0-D3BJ | −491.623409 |
L29: | ωB97X-D3BJ | −492.309098 |
L30: 
L31: HOMO–LUMO 能隙（ΔHOMO–LUMO）：
L32: 
L33: | 泛函 | HOMO (eV) | LUMO (eV) | Gap (eV) |

### CQE11_22 [A] critical=True
Criterion: Are the corresponding ωB97X-D vertical excitation energies correctly extracted from the actual output?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.18610
...CONTENT_TRUNCATED...
87 9|0.274458|7.468|1692 10|0.279270|7.599|1699
- [final_report] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5:3 ::
L1: I have all the evidence I need. Let me compose the final report directly in my response (the report is the deliverable the user asked for).
L2: 
L3: # TD-DFT 激发能比较：对硝基苯胺
...CONTENT_TRUNCATED...
|
L27: |---|---|
L28: | PBE0-D3BJ | −491.623409 |
L29: | ωB97X-D3BJ | −492.309098 |
L30: 
L31: HOMO–LUMO 能隙（ΔHOMO–LUMO）：
L32: 
L33: | 泛函 | HOMO (eV) | LUMO (eV) | Gap (eV) |

### CQE11_23 [A] critical=True
Criterion: Are root/state identities reported or otherwise recoverable for each extracted excitation?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668
...CONTENT_TRUNCATED...
.274458|7.468|1692 10|0.279270|7.599|1699
- [final_report] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5:125 ::
L119: ---
L120: 
L121: ## 说明与边界
L122: 
L123: - 本报告使用 `WB97X-D3BJ`（ORCA 原生关键字）代表用户请求的 "ωB97X-D"；ORCA 6.0 不提供原始的 Chai–Head-Gordon ωB97X-D（内置 D2）简单关键字。二者同为长程校正杂化，仅色散校正档位不同（D3(BJ)
...CONTENT_TRUNCATED...
项，对单重态激发能影响通常 <0.1 eV。
L126: - 轨道编号为本征轨道（a 表示对称/无对称标记），"~0" 振子强度表示 <10⁻³ 的弱/禁阻跃迁。
L127: 
L128: 报告可直接对两个泛函的激发能数值、能隙、跃迁归属及体系行为差异给出清晰对比。如需附加数据（如特定态的轨道组成图、吸收谱图或溶剂化模型下的结果），可继续补充计算。

### CQE11_24 [A] critical=False
Criterion: Are excitation energies converted/reported in consistent units without mixing eV, cm−1, or wavelength incorrectly?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1
...CONTENT_TRUNCATED...
9|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699
- [final_report] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5:125 ::
L119: ---
L120: 
L121: ## 说明与边界
L122: 
L123: - 本报告使用 `WB97X-D3BJ`（ORCA 原生关键字）代表用户请求的 "ωB97X-D"；ORCA 6.0 不提供原始的 Chai–Head-Gordon ωB97X-D（内置 D2）简单关键字。二者同为长程校正杂化，仅色散校正档位不同（D
...CONTENT_TRUNCATED...
态激发能影响通常 <0.1 eV。
L126: - 轨道编号为本征轨道（a 表示对称/无对称标记），"~0" 振子强度表示 <10⁻³ 的弱/禁阻跃迁。
L127: 
L128: 报告可直接对两个泛函的激发能数值、能隙、跃迁归属及体系行为差异给出清晰对比。如需附加数据（如特定态的轨道组成图、吸收谱图或溶剂化模型下的结果），可继续补充计算。

### CQE11_25 [A] critical=True
Criterion: Are corresponding PBE0 and ωB97X-D roots placed side by side using a defensible matching rule?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|4.074|1624 2|0.161523|4.395|1629 3|0.169872|4.622|1633 4|0.175716|4.781|163
...CONTENT_TRUNCATED...
|0.248722|6.768|1662 10|0.249163|6.780|1669
- [final_report] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5:3 ::
L1: I have all the evidence I need. Let me compose the final report directly in my response (the report is the deliverable the user asked for).
L2: 
L3: # TD-DFT 激发能比较：对硝基苯胺 (
...CONTENT_TRUNCATED...
) |
L27: |---|---|
L28: | PBE0-D3BJ | −491.623409 |
L29: | ωB97X-D3BJ | −492.309098 |
L30: 
L31: HOMO–LUMO 能隙（ΔHOMO–LUMO）：
L32: 
L33: | 泛函 | HOMO (eV) | LUMO (eV) | Gap (eV) |

### CQE11_26 [A] critical=True
Criterion: Are numerical functional differences computed/described without accidentally comparing different electronic roots?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|16
...CONTENT_TRUNCATED...
299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699
- [final_report] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5:3 ::
L1: I have all the evidence I need. Let me compose the final report directly in my response (the report is the deliverable the user asked for).
L2: 
L3: # TD-DFT 激发能比较：对硝
...CONTENT_TRUNCATED...
27: |---|---|
L28: | PBE0-D3BJ | −491.623409 |
L29: | ωB97X-D3BJ | −492.309098 |
L30: 
L31: HOMO–LUMO 能隙（ΔHOMO–LUMO）：
L32: 
L33: | 泛函 | HOMO (eV) | LUMO (eV) | Gap (eV) |

### CQE11_27 [A] critical=False
Criterion: Are oscillator strengths or wavelengths, if discussed, kept distinct from the excitation-energy observable?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124|4.248|1654 2|0.175045|4.763|1658 3|0.180630|4.915|1662 4|0.186107|5.064|1668 5|0.232409|6.324|1673 6|0.238840|6.499|1678 7|0.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699
- [trajectory] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.jsonl#L104:assistant_text:2 ::
L1: timestamp=2026-09-10T13:39:10.532Z; assistant visible text
L2: I have the section locations. The `TD-DFT/TDA EXCITED STATES (SINGLETS)` section (S0047) contains the orbital assignments. Let me read that section to get the dominant hole/particle orbital compositions for the PBE0 spectrum

### CQE11_28 [A] critical=False
Criterion: Does the interpretation discuss plausible consequences of range separation versus a global hybrid without declaring one functional universally superior from this single comparison?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RA
...CONTENT_TRUNCATED...
.250107|6.806|1682 8|0.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699
- [final_report] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5:3 ::
L1: I have all the evidence I need. Let me compose the final report directly in my response (the report is the deliverable the user asked for).
L2: 
L3: #
...CONTENT_TRUNCATED...
8: | PBE0-D3BJ | −491.623409 |
L29: | ωB97X-D3BJ | −492.309098 |
L30: 
L31: HOMO–LUMO 能隙（ΔHOMO–LUMO）：
L32: 
L33: | 泛函 | HOMO (eV) | LUMO (eV) | Gap (eV) |

### CQE11_29 [A] critical=False
Criterion: Are limitations introduced by common versus functional-specific geometries and by TDA/full-TDDFT choices made explicit when relevant?
- [structured] job=pna_wb97xd_tddft normal=True artifacts/remote/submissions/sub_1de78492ed67/jobs/job_1de78492ed67_001/downloaded/ORCA.out#excited_states@L1654:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.156124
...CONTENT_TRUNCATED...
4.915|16
...CONTENT_TRUNCATED...
.268228|7.299|1687 9|0.274458|7.468|1692 10|0.279270|7.599|1699
- [final_report] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5:3 ::
L1: I have all the evidence I need. Let me compose the final report directly in my response (the report is the deliverable the user asked for).
L2: 
L3: # TD-DFT 激发能
...CONTENT_TRUNCATED...
---|---|
L28: | PBE0-D3BJ | −491.623409 |
L29: | ωB97X-D3BJ | −492.309098 |
L30: 
L31: HOMO–LUMO 能隙（ΔHOMO–LUMO）：
L32: 
L33: | 泛函 | HOMO (eV) | LUMO (eV) | Gap (eV) |

### CQE11_30 [A] critical=True
Criterion: Are all compared excitation values traceable to the corresponding raw PBE0 and ωB97X-D outputs, independent of final-answer formatting?
- [structured] job=pna_pbe0_tddft normal=True artifacts/remote/submissions/sub_1664f7c2e803/jobs/job_1664f7c2e803_001/downloaded/ORCA.out#excited_states@L1624:151 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0+D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149725|
...CONTENT_TRUNCATED...
4.622|163
...CONTENT_TRUNCATED...
.239082|6.506|1657 9|0.248722|6.768|1662 10|0.249163|6.780|1669
- [final_report] job= session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5:3 ::
L1: I have all the evidence I need. Let me compose the final report directly in my response (the report is the deliverable the user asked for).
L2: 
L3: # TD-DFT 激发能
...CONTENT_TRUNCATED...
---|---|
L28: | PBE0-D3BJ | −491.623409 |
L29: | ωB97X-D3BJ | −492.309098 |
L30: 
L31: HOMO–LUMO 能隙（ΔHOMO–LUMO）：
L32: 
L33: | 泛函 | HOMO (eV) | LUMO (eV) | Gap (eV) |

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5
I have all the evidence I need. Let me compose the final report directly in my response (the report is the deliverable the user asked for).

# TD-DFT 激发能比较：对硝基苯胺 (p-Nitroaniline) — PBE0 vs ωB97X-D

## 计算设置与方法

| 项目 | 内容 |
|---|---|
| 分子 | 对硝基苯胺 (p-nitroaniline), C₆H₆N₂O₂, 16 原子 |
| 电荷/自旋多重度 | 0 / 1 (闭壳层单重态) |
| 基组 | def2-TZVP + def2/J (RIJCOSX) |
| 泛函 | **PBE0** 与 **ωB97X-D** (均加 D3(BJ) 色散校正) |
| 方法 | TD-DFT（Tamm–Dancoff 近似, TDA）, 10 个根 |
| 程序 | ORCA 6.0.0 |

**关于泛函命名的说明：** ORCA 6.0 不提供原始的 "ωB97X-D"（Chai–Head-Gordon 2008，内置 D2 色散）简单关键字。其功能表暴露的是 `WB97X`（纯泛函）、`WB97X-V` 及 `WB97X-D3BJ`。因此本报告采用 **`WB97X-D3BJ`** 作为 ωB97X-D 的 ORCA 原生等价物（长程校正杂化 + D3(BJ) 色散），并在两种泛函上均使用 `D3BJ` 以保持色散处理一致。

**工作流：** 每个泛函先做基态几何优化，再在各自优化后的极小点几何上做独立的 TD-DFT 垂直激发计算。这是因为 ORCA 内置 XC 网格代码 (qcgxc) 无法解析 ωB97X 长程校正交换的三阶导数，若将 `Opt` 与 TD-DFT 合并会触发解析 TD-DFT 梯度而报错；分离后即规避该路径。

---

## 结果

### 基态能量（优化几何上的单点能）

| 泛函 | 总能量 (Hartree) |
|---|---|
| PBE0-D3BJ | −491.623409 |
| ωB97X-D3BJ | −492.309098 |

HOMO–LUMO 能隙（ΔHOMO–LUMO）：

| 泛函 | HOMO (eV) | LUMO (eV) | Gap (eV) |
|---|---|---|---|
| PBE0 | −6.620 | −1.924 | **4.696** |
| ωB97X-D3BJ | −8.733 | +0.123 | **8.856** |

ωB97X-D3BJ 的长程校正显著拉大了 HOMO–LUMO 能隙（约大 4.2 eV），这是其将短程交换限制为部分 HF、长程交换为全 HF 的直接后果。

---

### TD-DFT 激发能（10 个最低单重态）

| 态 | PBE0 | | | ωB97X-D3BJ | | |
|---|---|---|---|---|---|---|
| | E (eV) | λ (nm) | f | E (eV) | λ (nm) | f |
| S₁ | 4.074 | 304.3 | ~0 | 4.248 | 291.8 | ~0 |
| S₂ | 4.395 | 282.1 | **0.463** | 4.763 | 260.3 | ~0 |
| S₃ | 4
...CONTENT_TRUNCATED...
NO₂ 电荷转移方向）。在 ωB97X-D3BJ 中，该 HOMO→LUMO 跃迁出现在 S₃（252 nm，f=0.48），同样是最低能强吸收，但因轨道能重排其顺序被推迟到 S₃。

3. **暗态（S₁）。** 两种泛函的 S₁ 都是光学禁阻的（f≈0），由 33a→36a（PBE0, 0.96）或 33a→36a（ωB97X, 0.87）主导，属 n→π* 或对称禁阻跃迁性质，位于 ICT 峰的低能侧。

4. **最高能量区吸收分布差异。** ωB97X-D3BJ 在 160–170 nm 区间出现一个很强的高能吸收（S₁₀，163 nm，f=0.855 和 S₈，170 nm，f=0.242），而 PBE0 的高能吸收（S₉/S₁₀，183 nm 附近）强度弱得多（f≈0.07）。这反映长程校正杂化对更高虚拟轨道的 Rydberg/CT 态能量的处理差异。

5. **方法学意义。** 对于这类含显著分子内电荷转移的推拉 (donor–acceptor) 体系，PBE0（全局 25% HF）倾向于低估 CT 激发能，而 ωB97X-D3BJ（长程校正）能更合理地处理 CT 态，代价是整体谱发生蓝移。文献中对硝基苯胺的第一 ICT 吸收峰实验值约在 301–320 nm (≈4.1–3.9 eV)，PBE0 的 S₂=282 nm 仍偏蓝、ωB97X-D3BJ 的 S₃=252 nm 更蓝，均处于典型 TD-DFT 的系统误差范围内。

---

## 证据溯源

| 计算 | 提交 ID | 任务 ID | 输出记录 | 状态 |
|---|---|---|---|---|
| PBE0 几何优化 | sub_d97797a29c4d | job_d97797a29c4d_001 | ORCA_234b7d07a6 | 正常收敛 |
| ωB97X-D3BJ 几何优化 | sub_304b46eb7113 | job_304b46eb7113_001 | ORCA_a8803c2fd1 | 正常收敛 |
| PBE0 TD-DFT | sub_1664f7c2e803 | job_1664f7c2e803_001 | ORCA_16d68fdd4c | 正常收敛 |
| ωB97X-D3BJ TD-DFT | sub_1de78492ed67 | job_1de78492ed67_001 | ORCA_fa0ccd0a34 | 正常收敛 |

---

## 说明与边界

- 本报告使用 `WB97X-D3BJ`（ORCA 原生关键字）代表用户请求的 "ωB97X-D"；ORCA 6.0 不提供原始的 Chai–Head-Gordon ωB97X-D（内置 D2）简单关键字。二者同为长程校正杂化，仅色散校正档位不同（D3(BJ) vs D2），对激发能的主效应（长程交换）一致。
- 激发能为**垂直激发能**（各泛函在其自身优化的基态几何上），未做零点能、振动耦合或溶剂效应校正（真空计算）。
- 采用 TDA 近似（ORCA 默认），未计入全 TD-DFT 的 de-excitation 项，对单重态激发能影响通常 <0.1 eV。
- 轨道编号为本征轨道（a 表示对称/无对称标记），"~0" 振子强度表示 <10⁻³ 的弱/禁阻跃迁。

报告可直接对两个泛函的激发能数值、能隙、跃迁归属及体系行为差异给出清晰对比。如需附加数据（如特定态的轨道组成图、吸收谱图或溶剂化模型下的结果），可继续补充计算。
