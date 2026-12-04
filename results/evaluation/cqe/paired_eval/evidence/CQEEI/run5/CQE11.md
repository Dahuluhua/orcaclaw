---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE11", "run_id": "5", "display_digest": "196b09ba9cdf4d541b3ce645a770453affed43297919721720ec10071551b1a0", "source_bundle_digest": "556fa30179d45613272d5eabf1b5509c8cf6fc30028c57538d79c8151b3d7789", "source_index_digest": "90c4e2e38eaa10f099941dfa9ad4f815443569684bb21f126705526fbe6827df"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 5
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_States_iter5
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=41
Artifact extensions: .engrad=2, .gbw=4, .hess=2, .inp=4, .md=1, .opt=2, .out=8, .txt=6, .xyz=12

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
p-nitroaniline_opt | 1/1 | NORMAL | ! PBE0 def2-SVP TightSCF Opt Freq | 0/1 | -491.212530395308/-491.08320193/-491.12464781 | -187.96;1 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
p-nitroaniline_opt_v2 | 1/1 | NORMAL | ! PBE0 def2-SVP TightSCF Opt Freq | 0/1 | -491.212587635972/-491.08225411/-491.12451978 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
pna_tddft_pbe0 | 1/1 | NORMAL | ! PBE0 def2-TZVP TightSCF | 0/1 | -491.607302363527// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |
pna_tddft_wB97XD | 1/1 | NORMAL | ! wB97X-D3 def2-TZVP TightSCF | 0/1 | -492.009005201262// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |

## High-value scientific sidecars
- final_report/TDDFT_Comparison_Report.md | bytes=8193
- initial_files/p-nitroaniline_initial.xyz | bytes=644
- initial_files/p-nitroaniline_xtb.xyz | bytes=1320
- p-nitroaniline_opt/p-nitroaniline_xtb.xyz | bytes=1320
- p-nitroaniline_opt/pna_distorted.xyz | bytes=512
- p-nitroaniline_opt/pna_opt_freq.hess | bytes=108018
- p-nitroaniline_opt/pna_opt_freq.out.v006.xyz | bytes=24568
- p-nitroaniline_opt/pna_opt_freq.xyz | bytes=1262
- p-nitroaniline_opt/pna_opt_freq_trj.xyz | bytes=4884
- p-nitroaniline_opt_v2/pna_distorted.xyz | bytes=512
- p-nitroaniline_opt_v2/pna_opt_freq_v2.hess | bytes=108018
- p-nitroaniline_opt_v2/pna_opt_freq_v2.xyz | bytes=1265
- p-nitroaniline_opt_v2/pna_opt_freq_v2_trj.xyz | bytes=10621
- pna_tddft_pbe0/pna_opt_freq_v2.xyz | bytes=1265
- pna_tddft_wB97XD/pna_opt_freq_v2.xyz | bytes=1265

## Scientific evidence sections

### E001 — Para-nitroaniline vertical excitation functional comparison
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT underestimation but
...CONTENT_TRUNCATED...
atochromic shifts | Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:136 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E002 — def2-TZVP basis settings across TDDFT branches
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT underestimation but can **over
...CONTENT_TRUNCATED...
148: | Solvatochromic shifts | Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:91 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660

### E003 — Common and functional-specific ground-state geometry designs
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT un
...CONTENT_TRUNCATED...
| Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L
...CONTENT_TRUNCATED...
|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660

### E004 — Singlet-root settings for cross-functional state matching
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT underestimation
...CONTENT_TRUNCATED...
hromic shifts | Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:91 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.
...CONTENT_TRUNCATED...
|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660

### E005 — Para-nitroaniline connectivity and substituent placement
- [geometry] job=p-nitroaniline_xtb initial_files/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: initial_files/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=542ec0d096c7017ec6a853b49e82551f606ddedf73
...CONTENT_TRUNCATED...
-0.69446249
L20: H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513854 -1.76647332
L22: H -1.31794523 -1.11679461 1.75249324
L23: H 1.15304088 -1.29171231 1.77414643
- [geometry] job=pna_opt_freq.out.v006 p-nitroaniline_opt/pna_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_opt/pna_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=5c835d3d900162906438a1eedd0f91bef7
...CONTENT_TRUNCATED...
-0.69421200
L20: H 1.34316400 1.13245900 -1.77689900
L21: H -1.14786300 1.29196500 -1.77425000
L22: H -1.33335200 -1.12158600 1.76041700
L23: H 1.15575600 -1.30422500 1.79094300

### E006 — Ground-state molecular charge and spin multiplicity
- [geometry] job=p-nitroaniline_xtb initial_files/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: initial_files/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=542ec0d096c7017ec6a853b49e82551f606ddedf730b7aac
...CONTENT_TRUNCATED...
190089 -0.69446249
L20: H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513854 -1.76647332
L22: H -1.31794523 -1.11679461 1.75249324
L23: H 1.15304088 -1.29171231 1.77414643
- [geometry] job=pna_opt_freq.out.v006 p-nitroaniline_opt/pna_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_opt/pna_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=5c835d3d900162906438a1eedd0f91bef74c6336
...CONTENT_TRUNCATED...
060100 -0.69421200
L20: H 1.34316400 1.13245900 -1.77689900
L21: H -1.14786300 1.29196500 -1.77425000
L22: H -1.33335200 -1.12158600 1.76041700
L23: H 1.15575600 -1.30422500 1.79094300

### E007 — Ground-state geometry for vertical-excitation calculations
- [geometry] job=p-nitroaniline_xtb initial_files/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: initial_files/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=542ec0d096c7017ec6a853b49e82551
...CONTENT_TRUNCATED...
9
L20: H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513854 -1.76647332
L22: H -1.31794523 -1.11679461 1.75249324
L23: H 1.15304088 -1.29171231 1.77414643
- [geometry] job=pna_opt_freq.out.v006 p-nitroaniline_opt/pna_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_opt/pna_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=5c835d3d900162906438a1e
...CONTENT_TRUNCATED...
0
L20: H 1.34316400 1.13245900 -1.77689900
L21: H -1.14786300 1.29196500 -1.77425000
L22: H -1.33335200 -1.12158600 1.76041700
L23: H 1.15575600 -1.30422500 1.79094300

### E008 — Geometry source and electronic-state provenance
- [geometry] job=p-nitroaniline_xtb initial_files/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: initial_files/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=542ec0d096c7017ec6a853b4
...CONTENT_TRUNCATED...
H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513854 -1.76647332
L22: H -1.31794523 -1.11679461 1.75249324
L23: H 1.15304088 -1.29171231 1.77414643
- [geometry] job=pna_opt_freq.out.v006 p-nitroaniline_opt/pna_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_opt/pna_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=5c835d3d90016290
...CONTENT_TRUNCATED...
H 1.34316400 1.13245900 -1.77689900
L21: H -1.14786300 1.29196500 -1.77425000
L22: H -1.33335200 -1.12158600 1.76041700
L23: H 1.15575600 -1.30422500 1.79094300

### E009 — DFT ground-state geometry optimization records
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E010 — Geometry assignment across PBE0 and ωB97X-D branches
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.
...CONTENT_TRUNCATED...
|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E011 — PBE0/def2-TZVP TDDFT calculation records
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660

### E012 — ωB97X-D/def2-TZVP TDDFT calculation records
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E013 — PBE0 functional specification
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660

### E014 — Range-separated functional specification and implementation
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|
...CONTENT_TRUNCATED...
|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E015 — Vertical and relaxed excitation geometry definitions
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1
...CONTENT_TRUNCATED...
|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E016 — Root counts and singlet-state settings
- [orca_input] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.inp:3 ::
L1: # p-nitroaniline TDDFT excited state calculation
L2: # Method: PBE0/def2-TZVP
L3: # Purpose: Compute 10 singlet excited states with oscillator strengths
L4: 
L5: ! PBE0 def2-TZVP TightSCF
L6: 
L7: %maxcore 3000
L8: 
L9: %pal
L10:   nprocs 4
L11: end
L12: 
- [orca_input] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.inp:3 ::
L1: # p-nitroaniline TDDFT excited state calculation
L2: # Method: wB97X-D3/def2-TZVP (range-separated hybrid with dispersion)
L3: # Purpose: Compute 10 singlet excited states with oscillator strengths
L4: 
L5: ! wB97X-D3 def2-TZVP TightSCF
L6: 
L7: %maxcore 3000
L8: 
L9: %pal
L10:   nprocs 4
L11: end
L12: 

### E017 — Excited-state job termination and excitation tables
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E018 — Excitation roots and orbital-gap observables
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E019 — Tamm–Dancoff approximation settings
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4
...CONTENT_TRUNCATED...
4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E020 — Electronic-state labels and root-matching provenance
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4
...CONTENT_TRUNCATED...
4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### E021 — PBE0 low-energy vertical excitation energies
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT underestimation but c
...CONTENT_TRUNCATED...
lvatochromic shifts | Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 

### E022 — ωB97X-D low-energy vertical excitation energies
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [derived] job= final_report/TDDFT_Comparison_Report.md:132 ::
L127: 
L128: - **Global hybrids (PBE0):** Fixed 25% HF exchange throughout. Known to underestimate CT excitation energies for long-range charge-transfer systems.
L129:   
L1
...CONTENT_TRUNCATED...
gas phase) | **PBE0** (closer to EOM-CCSD) |
L147: | CT band position (with PCM) | Both require solvent |
L148: | Solvatochromic shifts | Neither (need explicit solvation) |

### E023 — State identity of extracted excitation energies
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [derived] job= final_report/TDDFT_Comparison_Report.md:132 ::
L127: 
L128: - **Global hybrids (PBE0):** Fixed 25% HF exchange throughout. Known to underestimate CT excitation energies for long-range charge-transfer systems.
L129:   
L130:
...CONTENT_TRUNCATED...
n (gas phase) | **PBE0** (closer to EOM-CCSD) |
L147: | CT band position (with PCM) | Both require solvent |
L148: | Solvatochromic shifts | Neither (need explicit solvation) |

### E024 — Excitation-energy units and wavelength conversions
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [derived] job= final_report/TDDFT_Comparison_Report.md:132 ::
L127: 
L128: - **Global hybrids (PBE0):** Fixed 25% HF exchange throughout. Known to underestimate CT excitation energies for long-range charge-transfer systems.
L129:
...CONTENT_TRUNCATED...
phase) | **PBE0** (closer to EOM-CCSD) |
L147: | CT band position (with PCM) | Both require solvent |
L148: | Solvatochromic shifts | Neither (need explicit solvation) |

### E025 — Cross-functional matching of singlet transitions
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT underestimation but can
...CONTENT_TRUNCATED...
Solvatochromic shifts | Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 

### E026 — Functional-dependent excitation-energy differences
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT underestimation but
...CONTENT_TRUNCATED...
atochromic shifts | Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 

### E027 — Oscillator strengths, wavelengths, and excitation energies
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [derived] job= final_report/TDDFT_Comparison_Report.md:132 ::
L127: 
L128: - **Global hybrids (PBE0):** Fixed 25% HF exchange throughout. Known to underestimate CT excitation energies for long-range charge-transfer systems.
L129:   
L
...CONTENT_TRUNCATED...
as phase) | **PBE0** (closer to EOM-CCSD) |
L147: | CT band position (with PCM) | Both require solvent |
L148: | Solvatochromic shifts | Neither (need explicit solvation) |

### E028 — Range separation and global-hybrid interpretation
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1
...CONTENT_TRUNCATED...
4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT und
...CONTENT_TRUNCATED...
s | Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 

### E029 — Geometry and TDDFT-approximation limitations
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4
...CONTENT_TRUNCATED...
4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT underestimatio
...CONTENT_TRUNCATED...
romic shifts | Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 

### E030 — Raw-output provenance of paired excitation values
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606
- [derived] job= final_report/TDDFT_Comparison_Report.md:135 ::
L130: - **Range-separated hybrids (ωB97X-D):** Variable HF exchange that increases with electron-electron distance (0% → 100%). Designed to correct CT underestimatio
...CONTENT_TRUNCATED...
romic shifts | Neither (need explicit solvation) |
L149: | Long-range CT systems | ωB97X-D |
L150: | Short-range CT (like PNA) | PBE0 or optimally-tuned RSH |
L151: 

## Agent-delivered final report excerpt
No assistant report text was found.
