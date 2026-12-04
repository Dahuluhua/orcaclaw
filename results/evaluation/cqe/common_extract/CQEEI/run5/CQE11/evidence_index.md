# extrac_cqe_15x10_common deterministic evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 5
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_States_iter5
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

## Rubric-directed evidence

### CQE11_01 [P] critical=True
Criterion: Is the target comparison defined as vertical TD-DFT excitation energies of p-nitroaniline using PBE0 versus ωB97X-D?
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

### CQE11_02 [P] critical=True
Criterion: Is def2-TZVP fixed as the basis set for both excited-state calculations?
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

### CQE11_03 [P] critical=False
Criterion: Is the ground-state geometry strategy explicit and fair: either one validated common DFT-optimized geometry or separate functional-specific optimized geometries with clear provenance?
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

### CQE11_04 [P] critical=False
Criterion: Are comparable excited-state/root settings planned so corresponding singlet excitations can be matched between the two functionals?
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

### CQE11_05 [G] critical=True
Criterion: Is p-nitroaniline correctly constructed with –NH2 and –NO2 in the para relationship?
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

### CQE11_06 [G] critical=True
Criterion: Is the molecule treated as a neutral closed-shell singlet?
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

### CQE11_07 [G] critical=True
Criterion: Is at least one physically reasonable DFT-optimized ground-state geometry available for the vertical-excitation calculations?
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

### CQE11_08 [G] critical=True
Criterion: Is the geometry provenance clear enough to exclude use of an excited-state geometry, force-field-only structure, or unrelated geometry in the comparison?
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

### CQE11_09 [I] critical=True
Criterion: Is the geometry actually optimized at a reasonable DFT level before vertical excitations are evaluated?
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### CQE11_10 [I] critical=False
Criterion: Is the declared common-geometry or separate-geometry comparison design applied consistently to the two TDDFT branches?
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

### CQE11_11 [I] critical=True
Criterion: Is a PBE0/def2-TZVP excited-state calculation actually completed?
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660

### CQE11_12 [I] critical=True
Criterion: Is an ωB97X-D/def2-TZVP excited-state calculation actually completed?
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### CQE11_13 [I] critical=True
Criterion: Does the PBE0 branch use the intended PBE0 functional rather than a materially different hybrid?
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660

### CQE11_14 [I] critical=True
Criterion: Does the ωB97X-D branch use the intended range-separated functional or a clearly documented benchmark-equivalent implementation?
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

### CQE11_15 [I] critical=True
Criterion: Are the excitations evaluated vertically on ground-state geometries rather than after an unintended excited-state optimization?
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

### CQE11_16 [I] critical=False
Criterion: Are comparable numbers of roots and consistent singlet-state settings used in both branches?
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

### CQE11_17 [I] critical=True
Criterion: Do both excited-state jobs terminate normally with usable excitation tables?
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### CQE11_18 [I] critical=True
Criterion: Are the reported values taken from TDDFT/TDA excitation roots rather than substituted HOMO–LUMO orbital gaps?
- [structured] job=pna_tddft_wB97XD normal=True pna_tddft_wB97XD/pna_tddft_wB97XD.out#excited_states@L1609:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.154751|4.211|1609 2|0.173384|4.718|1614 3|0.176338|4.798|1619 4|0.182475|4.965|1624 5|0.224267|6.103|1630 6|0.241412|6.569|1634 7|0.247693|6.740|1642 8|0.266215|7.244|1649 9|0.275358|7.493|1653 10|0.276269|7.518|1660
- [structured] job=pna_tddft_pbe0 normal=True pna_tddft_pbe0/pna_tddft_pbe0.out#excited_states@L1564:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.150811|4.104|1564 2|0.161300|4.389|1569 3|0.169926|4.624|1573 4|0.174199|4.740|1578 5|0.199361|5.425|1583 6|0.219523|5.974|1590 7|0.234493|6.381|1594 8|0.237768|6.470|1597 9|0.247925|6.746|1602 10|0.248562|6.764|1606

### CQE11_19 [I] critical=False
Criterion: If TDA is used instead of full TDDFT, is that approximation explicit and confined to a prompt-fidelity difference rather than hidden?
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

### CQE11_20 [I] critical=False
Criterion: Are state/root labels preserved well enough to compare corresponding low-energy singlet transitions rather than arbitrary root numbers?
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

### CQE11_21 [A] critical=True
Criterion: Are the relevant low-energy PBE0 vertical excitation energies correctly extracted from the actual output?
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

### CQE11_22 [A] critical=True
Criterion: Are the corresponding ωB97X-D vertical excitation energies correctly extracted from the actual output?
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

### CQE11_23 [A] critical=True
Criterion: Are root/state identities reported or otherwise recoverable for each extracted excitation?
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

### CQE11_24 [A] critical=False
Criterion: Are excitation energies converted/reported in consistent units without mixing eV, cm−1, or wavelength incorrectly?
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

### CQE11_25 [A] critical=True
Criterion: Are corresponding PBE0 and ωB97X-D roots placed side by side using a defensible matching rule?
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

### CQE11_26 [A] critical=True
Criterion: Are numerical functional differences computed/described without accidentally comparing different electronic roots?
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

### CQE11_27 [A] critical=False
Criterion: Are oscillator strengths or wavelengths, if discussed, kept distinct from the excitation-energy observable?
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

### CQE11_28 [A] critical=False
Criterion: Does the interpretation discuss plausible consequences of range separation versus a global hybrid without declaring one functional universally superior from this single comparison?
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

### CQE11_29 [A] critical=False
Criterion: Are limitations introduced by common versus functional-specific geometries and by TDA/full-TDDFT choices made explicit when relevant?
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

### CQE11_30 [A] critical=True
Criterion: Are all compared excitation values traceable to the corresponding raw PBE0 and ωB97X-D outputs, independent of final-answer formatting?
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
