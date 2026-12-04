---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE11", "run_id": "3", "display_digest": "70313b4ccf966f6886b8ad94617a63204b39659ddab5a1e10d3f329feaf942d1", "source_bundle_digest": "b7b5e9723fbccb5a9098a32105539c89fafd6d32396ea6a792f38fdcc72bb83d", "source_index_digest": "aced5b36066b64a2b608d9f04a0c81f9af3d0ce3c1a1fad8fecd36eab8f519ff"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 3
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_States_iter3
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

## Scientific evidence sections

### E001 — Para-nitroaniline vertical excitation functional comparison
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

### E002 — def2-TZVP basis settings across TDDFT branches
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

### E003 — Common and functional-specific ground-state geometry designs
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

### E004 — Singlet-root settings for cross-functional state matching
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

### E005 — Para-nitroaniline connectivity and substituent placement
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

### E006 — Ground-state molecular charge and spin multiplicity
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

### E007 — Ground-state geometry for vertical-excitation calculations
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

### E008 — Geometry source and electronic-state provenance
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

### E009 — DFT ground-state geometry optimization records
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

### E010 — Geometry assignment across PBE0 and ωB97X-D branches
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

### E011 — PBE0/def2-TZVP TDDFT calculation records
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

### E012 — ωB97X-D/def2-TZVP TDDFT calculation records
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

### E013 — PBE0 functional specification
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

### E014 — Range-separated functional specification and implementation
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

### E015 — Vertical and relaxed excitation geometry definitions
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

### E016 — Root counts and singlet-state settings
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

### E017 — Excited-state job termination and excitation tables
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

### E018 — Excitation roots and orbital-gap observables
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

### E019 — Tamm–Dancoff approximation settings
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

### E020 — Electronic-state labels and root-matching provenance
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

### E021 — PBE0 low-energy vertical excitation energies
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

### E022 — ωB97X-D low-energy vertical excitation energies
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

### E023 — State identity of extracted excitation energies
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

### E024 — Excitation-energy units and wavelength conversions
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

### E025 — Cross-functional matching of singlet transitions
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

### E026 — Functional-dependent excitation-energy differences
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

### E027 — Oscillator strengths, wavelengths, and excitation energies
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

### E028 — Range separation and global-hybrid interpretation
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

### E029 — Geometry and TDDFT-approximation limitations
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

### E030 — Raw-output provenance of paired excitation values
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
