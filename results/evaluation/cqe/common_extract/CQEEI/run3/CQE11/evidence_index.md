# extrac_cqe_15x10_common deterministic evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 3
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_States_iter3
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=41
Artifact extensions: .engrad=2, .gbw=4, .hess=2, .inp=4, .md=1, .opt=2, .out=8, .txt=6, .xyz=12

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
p-nitroaniline_PBE0_opt | 1/1 | NORMAL | ! PBE0 D3BJ RIJCOSX def2-TZVP def2/J TightSCF Opt Freq | 0/1 | -491.773148179540/-491.64445748/-491.68600894 | -292.1;1 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
p-nitroaniline_PBE0_opt_v2 | 1/1 | NORMAL | ! PBE0 D3BJ RIJCOSX def2-TZVP def2/J TightSCF Opt Freq | 0/1 | -491.773455685786/-491.64367005/-491.68572851 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
p-nitroaniline_TDDFT_PBE0 | 1/1 | NORMAL | ! PBE0 RIJCOSX def2-TZVP def2/J TightSCF | 0/1 | -491.610094378154// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |
p-nitroaniline_TDDFT_wB97XD | 1/1 | NORMAL | ! WB97X-D3 RIJCOSX def2-TZVP def2/J TightSCF | 0/1 | -492.012097769829// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |

## High-value scientific sidecars
- initial_geometries/p-nitroaniline_initial.xyz | bytes=644
- initial_geometries/p-nitroaniline_xtb.xyz | bytes=1320
- p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_distorted.xyz | bytes=512
- p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.hess | bytes=108018
- p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.out.v006.xyz | bytes=24568
- p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.xyz | bytes=1273
- p-nitroaniline_PBE0_opt/p-nitroaniline_PB
...CONTENT_TRUNCATED...
_PBE0_opt_v2/p-nitroaniline_PBE0_distorted.xyz | bytes=512
- p-nitroaniline_PBE0_opt_v2/p-nitroaniline_PBE0_opt_v2.hess | bytes=108018
- p-nitroaniline_PBE0_opt_v2/p-nitroaniline_PBE0_opt_v2.xyz | bytes=1276
- p-nitroaniline_PBE0_opt_v2/p-nitroaniline_PBE0_opt_v2_trj.xyz | bytes=10764
- p-nitroaniline_TDDFT_PBE0/p-nitroaniline_PBE0_opt_v2.xyz | bytes=1276
- p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_PBE0_opt_v2.xyz | bytes=1276
- report/TDDFT_comparison_report.md | bytes=7177

## Rubric-directed evidence

### CQE11_01 [P] critical=True
Criterion: Is the target comparison defined as vertical TD-DFT excitation energies of p-nitroaniline using PBE0 versus ωB97X-D?
- [derived] job= report/TDDFT_comparison_report.md:172 ::
L167: 
L168: The complete list of references for ORCA and the methods used is available in `references.bibtex`.
L169: 
L170: Key literature consulted:
L171: - Chemical Sc
...CONTENT_TRUNCATED...
ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:130 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_02 [P] critical=True
Criterion: Is def2-TZVP fixed as the basis set for both excited-state calculations?
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:92 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641

### CQE11_03 [P] critical=False
Criterion: Is the ground-state geometry strategy explicit and fair: either one validated common DFT-optimized geometry or separate functional-specific optimized geometries with clear provenance?
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L
...CONTENT_TRUNCATED...
|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641

### CQE11_04 [P] critical=False
Criterion: Are comparable excited-state/root settings planned so corresponding singlet excitations can be matched between the two functionals?
- [derived] job= report/TDDFT_comparison_report.md:172 ::
L167: 
L168: The complete list of references for ORCA and the methods used is available in `references.bibtex`.
L169: 
L170: Key literature consulted:
L171: - Chemica
...CONTENT_TRUNCATED...
mRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:92 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.
...CONTENT_TRUNCATED...
|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641

### CQE11_05 [G] critical=True
Criterion: Is p-nitroaniline correctly constructed with –NH2 and –NO2 in the para relationship?
- [geometry] job=p-nitroaniline_xtb initial_geometries/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: initial_geometries/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=38ce277de872d50ae76b1c7803d75522141da
...CONTENT_TRUNCATED...
-0.69446249
L20: H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513853 -1.76647332
L22: H -1.31794523 -1.11679461 1.75249324
L23: H 1.15304088 -1.29171231 1.77414643
- [geometry] job=p-nitroaniline_PBE0_opt.out.v006 p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=d75d9c6ee860620617
...CONTENT_TRUNCATED...
-0.69060100
L20: H 1.33581700 1.12423500 -1.76534400
L21: H -1.13589200 1.28427600 -1.76484500
L22: H -1.32039000 -1.11552500 1.75123100
L23: H 1.14970300 -1.29501600 1.77938000

### CQE11_06 [G] critical=True
Criterion: Is the molecule treated as a neutral closed-shell singlet?
- [geometry] job=p-nitroaniline_xtb initial_geometries/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: initial_geometries/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=38ce277de872d50ae76b1c7803d75522141da34c48e
...CONTENT_TRUNCATED...
190089 -0.69446249
L20: H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513853 -1.76647332
L22: H -1.31794523 -1.11679461 1.75249324
L23: H 1.15304088 -1.29171231 1.77414643
- [geometry] job=p-nitroaniline_PBE0_opt.out.v006 p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=d75d9c6ee860620617208449
...CONTENT_TRUNCATED...
815600 -0.69060100
L20: H 1.33581700 1.12423500 -1.76534400
L21: H -1.13589200 1.28427600 -1.76484500
L22: H -1.32039000 -1.11552500 1.75123100
L23: H 1.14970300 -1.29501600 1.77938000

### CQE11_07 [G] critical=True
Criterion: Is at least one physically reasonable DFT-optimized ground-state geometry available for the vertical-excitation calculations?
- [geometry] job=p-nitroaniline_xtb initial_geometries/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: initial_geometries/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=38ce277de872d50ae76b1c7803
...CONTENT_TRUNCATED...
9
L20: H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513853 -1.76647332
L22: H -1.31794523 -1.11679461 1.75249324
L23: H 1.15304088 -1.29171231 1.77414643
- [geometry] job=p-nitroaniline_PBE0_opt.out.v006 p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=d75d9c6
...CONTENT_TRUNCATED...
0
L20: H 1.33581700 1.12423500 -1.76534400
L21: H -1.13589200 1.28427600 -1.76484500
L22: H -1.32039000 -1.11552500 1.75123100
L23: H 1.14970300 -1.29501600 1.77938000

### CQE11_08 [G] critical=True
Criterion: Is the geometry provenance clear enough to exclude use of an excited-state geometry, force-field-only structure, or unrelated geometry in the comparison?
- [geometry] job=p-nitroaniline_xtb initial_geometries/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: initial_geometries/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=38ce277de872d50ae76
...CONTENT_TRUNCATED...
H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513853 -1.76647332
L22: H -1.31794523 -1.11679461 1.75249324
L23: H 1.15304088 -1.29171231 1.77414643
- [geometry] job=p-nitroaniline_PBE0_opt.out.v006 p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_PBE0_opt/p-nitroaniline_PBE0_opt.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=
...CONTENT_TRUNCATED...
H 1.33581700 1.12423500 -1.76534400
L21: H -1.13589200 1.28427600 -1.76484500
L22: H -1.32039000 -1.11552500 1.75123100
L23: H 1.14970300 -1.29501600 1.77938000

### CQE11_09 [I] critical=True
Criterion: Is the geometry actually optimized at a reasonable DFT level before vertical excitations are evaluated?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.21559
...CONTENT_TRUNCATED...
.140|1634 10|0.275667|7.501|1641
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_10 [I] critical=False
Criterion: Is the declared common-geometry or separate-geometry comparison design applied consistently to the two TDDFT branches?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.93
...CONTENT_TRUNCATED...
.140|1634 10|0.275667|7.501|1641
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_11 [I] critical=True
Criterion: Is a PBE0/def2-TZVP excited-state calculation actually completed?
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.
...CONTENT_TRUNCATED...
10|0.249205|6.781|1610
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641

### CQE11_12 [I] critical=True
Criterion: Is an ωB97X-D/def2-TZVP excited-state calculation actually completed?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616
...CONTENT_TRUNCATED...
.140|1634 10|0.275667|7.501|1641
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_13 [I] critical=True
Criterion: Does the PBE0 branch use the intended PBE0 functional rather than a materially different hybrid?
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.
...CONTENT_TRUNCATED...
10|0.249205|6.781|1610
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641

### CQE11_14 [I] critical=True
Criterion: Does the ωB97X-D branch use the intended range-separated functional or a clearly documented benchmark-equivalent implementation?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.18
...CONTENT_TRUNCATED...
.140|1634 10|0.275667|7.501|1641
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_15 [I] critical=True
Criterion: Are the excitations evaluated vertically on ground-state geometries rather than after an unintended excited-state optimization?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181
...CONTENT_TRUNCATED...
.140|1634 10|0.275667|7.501|1641
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_16 [I] critical=False
Criterion: Are comparable numbers of roots and consistent singlet-state settings used in both branches?
- [orca_input] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.inp:9 ::
L7: 
L8: %tddft
L9:   NRoots    10       # 10 excited state roots
L10:   TDA       false    # Full TDDFT (more accurate for CT states)
L11: end
L12: 
L13: %maxcore 4000
L14: 
L15: %pal
L16:   nprocs 8
L17: end
L18: 
- [orca_input] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.inp:8 ::
L6: 
L7: %tddft
L8:   NRoots    10       # 10 excited state roots
L9:   TDA       false    # Full TDDFT (more accurate for CT states)
L10: end
L11: 
L12: %maxcore 4000
L13: 
L14: %pal
L15:   nprocs 8
L16: end
L17: 

### CQE11_17 [I] critical=True
Criterion: Do both excited-state jobs terminate normally with usable excitation tables?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.5
...CONTENT_TRUNCATED...
.140|1634 10|0.275667|7.501|1641
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_18 [I] critical=True
Criterion: Are the reported values taken from TDDFT/TDA excitation roots rather than substituted HOMO–LUMO orbital gaps?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0
...CONTENT_TRUNCATED...
.140|1634 10|0.275667|7.501|1641
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_19 [I] critical=False
Criterion: If TDA is used instead of full TDDFT, is that approximation explicit and confined to a prompt-fidelity difference rather than hidden?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4
...CONTENT_TRUNCATED...
4.673|1600 4|0.181381|4.936|1
...CONTENT_TRUNCATED...
.140|1634 10|0.275667|7.501|1641
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_20 [I] critical=False
Criterion: Are state/root labels preserved well enough to compare corresponding low-energy singlet transitions rather than arbitrary root numbers?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4
...CONTENT_TRUNCATED...
4.673|1600 4|0.181381|4.936
...CONTENT_TRUNCATED...
.140|1634 10|0.275667|7.501|1641
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610

### CQE11_21 [A] critical=True
Criterion: Are the relevant low-energy PBE0 vertical excitation energies correctly extracted from the actual output?
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

### CQE11_22 [A] critical=True
Criterion: Are the corresponding ωB97X-D vertical excitation energies correctly extracted from the actual output?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

### CQE11_23 [A] critical=True
Criterion: Are root/state identities reported or otherwise recoverable for each extracted excitation?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

### CQE11_24 [A] critical=False
Criterion: Are excitation energies converted/reported in consistent units without mixing eV, cm−1, or wavelength incorrectly?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

### CQE11_25 [A] critical=True
Criterion: Are corresponding PBE0 and ωB97X-D roots placed side by side using a defensible matching rule?
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

### CQE11_26 [A] critical=True
Criterion: Are numerical functional differences computed/described without accidentally comparing different electronic roots?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

### CQE11_27 [A] critical=False
Criterion: Are oscillator strengths or wavelengths, if discussed, kept distinct from the excitation-energy observable?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4.149|1590 2|0.170943|4.652|1595 3|0.171726|4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

### CQE11_28 [A] critical=False
Criterion: Does the interpretation discuss plausible consequences of range separation versus a global hybrid without declaring one functional universally superior from this single comparison?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1
...CONTENT_TRUNCATED...
4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

### CQE11_29 [A] critical=False
Criterion: Are limitations introduced by common versus functional-specific geometries and by TDA/full-TDDFT choices made explicit when relevant?
- [structured] job=p-nitroaniline_TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_wB97XD/p-nitroaniline_TDDFT_wB97XD.out#excited_states@L1590:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.152459|4
...CONTENT_TRUNCATED...
4.673|1600 4|0.181381|4.936|1605 5|0.215592|5.867|1611 6|0.240459|6.543|1616 7|0.245279|6.674|1622 8|0.247002|6.721|1627 9|0.262378|7.140|1634 10|0.275667|7.501|1641
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

### CQE11_30 [A] critical=True
Criterion: Are all compared excitation values traceable to the corresponding raw PBE0 and ωB97X-D outputs, independent of final-answer formatting?
- [structured] job=p-nitroaniline_TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_PBE0/p-nitroaniline_TDDFT_PBE0.out#excited_states@L1572:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148710|4.047|1572 2|0.155248|4.225|1577 3|0.168496|4.585|1581 4|0.173932|4.733|1585 5|0.194461|5.292|1589 6|0.222191|6.046|1594 7|0.233714|6.360|1598 8|0.234334|6.377|1602 9|0.234791|6.389|1607 10|0.249205|6.781|1610
- [derived] job= report/TDDFT_comparison_report.md:177 ::
L172: - ChemRxiv ADC/CCSD studies on pNA solvatochromism
L173: - ORCA 6.0 documentation
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*

## Agent-delivered final report excerpt
No assistant report text was found.
