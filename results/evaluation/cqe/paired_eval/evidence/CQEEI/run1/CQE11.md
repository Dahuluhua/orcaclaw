---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE11", "run_id": "1", "display_digest": "1bda88f44b0b2abd6eaa75609f9376b022e7530a74e974d6aa07ebc26a575a3b", "source_bundle_digest": "10d101de6d9b3363092b7473781f8d3bc53cb2103ee1b26bde2eea846a62f2b2", "source_index_digest": "d97aa895563a5077ed9ce035cf9137ea104de075b1245f0a180c9b39dc83d658"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 1
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_States_iter1
Indexed calculations=4; normal terminations=4; logical jobs=3; scientific artifacts=40
Artifact extensions: .engrad=2, .gbw=4, .hess=2, .inp=4, .md=1, .opt=2, .out=8, .sh=1, .txt=5, .xyz=11

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
01_geometry_opt | 2/2 | NORMAL | ! PBE0 def2-SVP def2/J RIJCOSX TightSCF Opt Freq | 0/1 | -491.212597016464/-491.08226720/-491.12455269 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
02_tddft_pbe0 | 1/1 | NORMAL | ! PBE0 def2-TZVP def2/J RIJCOSX TightSCF | 0/1 | -491.607290753692// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |
03_tddft_wB97XD3 | 1/1 | NORMAL | ! WB97X-D3 def2-TZVP def2/J RIJCOSX TightSCF | 0/1 | -492.009011993335// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |

## High-value scientific sidecars
- p-nitroaniline_tddft_study/01_geometry_opt/p-nitroaniline_xtb.xyz | bytes=1320
- p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_distorted.xyz | bytes=512
- p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.hess | bytes=108018
- p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.out.v006.xyz | bytes=24568
- p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.xyz | bytes=1273
- p-nitr
...CONTENT_TRUNCATED...
ne_reopt.xyz | bytes=1270
- p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_reopt_trj.xyz | bytes=11508
- p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_reopt.xyz | bytes=1270
- p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_reopt.xyz | bytes=1270
- p-nitroaniline_tddft_study/p-nitroaniline_initial.xyz | bytes=644
- p-nitroaniline_tddft_study/p-nitroaniline_xtb.xyz | bytes=1320
- p-nitroaniline_tddft_study/TDDFT_comparison_report.md | bytes=7957

## Scientific evidence sections

### E001 — Para-nitroaniline vertical excitation functional comparison
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:171 ::
L166:    primary bright state in p-nitroaniline
L167: 
L168: 2. **PBE0/def2-TZVP provides better agreement with experimental gas-phase data** for this 
L169:    molecule
...CONTENT_TRUNCATED...
ions
L184: 
L185: | Description | Path |
L186: |-------------|------|
L187: | Optimized geometry | `p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_reopt.xyz` |
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:136 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E002 — def2-TZVP basis settings across TDDFT branches
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:91 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684

### E003 — Common and functional-specific ground-state geometry designs
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1
...CONTENT_TRUNCATED...
|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684

### E004 — Singlet-root settings for cross-functional state matching
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:174 ::
L169:    molecule (λ = 282.5 nm vs exp. 292 nm, error +0.14 eV)
L170: 
L171: 3. **ωB97X-D3/def2-TZVP significantly overestimates** the CT excitation energy 
L172:
...CONTENT_TRUNCATED...
tput | `p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out` |
L190: | Combine
...CONTENT_TRUNCATED...
ferences.bibtex` |
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:91 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684

### E005 — Para-nitroaniline connectivity and substituent placement
- [geometry] job=p-nitroaniline_xtb p-nitroaniline_tddft_study/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_tddft_study/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=b6ac1eba29d2eec963e4b0daf6f5b
...CONTENT_TRUNCATED...
6 0.11907768
L20: H 0.97469904 1.93815713 -1.19963666
L21: H -1.48064876 1.71726224 -0.95610268
L22: H -0.95548970 -1.92856027 1.19303868
L23: H 1.50204528 -1.72354139 0.95886892
- [geometry] job=p_nitroaniline_opt_freq.out.v006 p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256
...CONTENT_TRUNCATED...
0 0.11616500
L20: H 0.97531900 1.95635700 -1.21022300
L21: H -1.49666700 1.72427500 -0.95972300
L22: H -0.96921400 -1.93843800 1.19925600
L23: H 1.50767400 -1.74126200 0.96878000

### E006 — Ground-state molecular charge and spin multiplicity
- [geometry] job=p-nitroaniline_xtb p-nitroaniline_tddft_study/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_tddft_study/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=b6ac1eba29d2eec963e4b0daf6f5b3c103c
...CONTENT_TRUNCATED...
5662966 0.11907768
L20: H 0.97469904 1.93815713 -1.19963666
L21: H -1.48064876 1.71726224 -0.95610268
L22: H -0.95548970 -1.92856027 1.19303868
L23: H 1.50204528 -1.72354139 0.95886892
- [geometry] job=p_nitroaniline_opt_freq.out.v006 p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=703cf
...CONTENT_TRUNCATED...
5413100 0.11616500
L20: H 0.97531900 1.95635700 -1.21022300
L21: H -1.49666700 1.72427500 -0.95972300
L22: H -0.96921400 -1.93843800 1.19925600
L23: H 1.50767400 -1.74126200 0.96878000

### E007 — Ground-state geometry for vertical-excitation calculations
- [geometry] job=p-nitroaniline_xtb p-nitroaniline_tddft_study/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_tddft_study/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=b6ac1eba29d2eec963
...CONTENT_TRUNCATED...
8
L20: H 0.97469904 1.93815713 -1.19963666
L21: H -1.48064876 1.71726224 -0.95610268
L22: H -0.95548970 -1.92856027 1.19303868
L23: H 1.50204528 -1.72354139 0.95886892
- [geometry] job=p_nitroaniline_opt_freq.out.v006 p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordi
...CONTENT_TRUNCATED...
0
L20: H 0.97531900 1.95635700 -1.21022300
L21: H -1.49666700 1.72427500 -0.95972300
L22: H -0.96921400 -1.93843800 1.19925600
L23: H 1.50767400 -1.74126200 0.96878000

### E008 — Geometry source and electronic-state provenance
- [geometry] job=p-nitroaniline_xtb p-nitroaniline_tddft_study/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_tddft_study/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=b6ac1eba29d
...CONTENT_TRUNCATED...
H 0.97469904 1.93815713 -1.19963666
L21: H -1.48064876 1.71726224 -0.95610268
L22: H -0.95548970 -1.92856027 1.19303868
L23: H 1.50204528 -1.72354139 0.95886892
- [geometry] job=p_nitroaniline_opt_freq.out.v006 p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_tddft_study/01_geometry_opt/p_nitroaniline_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2;
...CONTENT_TRUNCATED...
H 0.97531900 1.95635700 -1.21022300
L21: H -1.49666700 1.72427500 -0.95972300
L22: H -0.96921400 -1.93843800 1.19925600
L23: H 1.50767400 -1.74126200 0.96878000

### E009 — DFT ground-state geometry optimization records
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.
...CONTENT_TRUNCATED...
92|1677 10|0.276183|7.515|1684
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E010 — Geometry assignment across PBE0 and ωB97X-D branches
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404
...CONTENT_TRUNCATED...
92|1677 10|0.276183|7.515|1684
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E011 — PBE0/def2-TZVP TDDFT calculation records
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|
...CONTENT_TRUNCATED...
248587|6.764|1601
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684

### E012 — ωB97X-D/def2-TZVP TDDFT calculation records
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567
...CONTENT_TRUNCATED...
92|1677 10|0.276183|7.515|1684
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E013 — PBE0 functional specification
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|
...CONTENT_TRUNCATED...
248587|6.764|1601
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684

### E014 — Range-separated functional specification and implementation
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4
...CONTENT_TRUNCATED...
92|1677 10|0.276183|7.515|1684
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E015 — Vertical and relaxed excitation geometry definitions
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|
...CONTENT_TRUNCATED...
92|1677 10|0.276183|7.515|1684
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E016 — Root counts and singlet-state settings
- [orca_input] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.inp:8 ::
L6: 
L7: %tddft
L8:   NRoots 10
L9:   TDA True
L10: end
L11: 
L12: %pal nprocs 8 end
L13: %maxcore 4000
L14: 
L15: * xyzfile 0 1 p_nitroaniline_reopt.xyz
- [orca_input] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.inp:8 ::
L6: 
L7: %tddft
L8:   NRoots 10
L9:   TDA True
L10: end
L11: 
L12: %pal nprocs 8 end
L13: %maxcore 4000
L14: 
L15: * xyzfile 0 1 p_nitroaniline_reopt.xyz

### E017 — Excited-state job termination and excitation tables
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.24134
...CONTENT_TRUNCATED...
92|1677 10|0.276183|7.515|1684
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E018 — Excitation roots and orbital-gap observables
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|164
...CONTENT_TRUNCATED...
92|1677 10|0.276183|7.515|1684
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E019 — Tamm–Dancoff approximation settings
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:157 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.
...CONTENT_TRUNCATED...
4.798|1643 4|0.182404|4
...CONTENT_TRUNCATED...
92|1677 10|0.276183|7.515|1684
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E020 — Electronic-state labels and root-matching provenance
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.
...CONTENT_TRUNCATED...
4.798|1643 4|0.182404
...CONTENT_TRUNCATED...
92|1677 10|0.276183|7.515|1684
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601

### E021 — PBE0 low-energy vertical excitation energies
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

### E022 — ωB97X-D low-energy vertical excitation energies
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

### E023 — State identity of extracted excitation energies
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

### E024 — Excitation-energy units and wavelength conversions
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

### E025 — Cross-functional matching of singlet transitions
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:145 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

### E026 — Functional-dependent excitation-energy differences
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

### E027 — Oscillator strengths, wavelengths, and excitation energies
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.211|1633 2|0.173368|4.718|1638 3|0.176308|4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

### E028 — Range separation and global-hybrid interpretation
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|
...CONTENT_TRUNCATED...
4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

### E029 — Geometry and TDDFT-approximation limitations
- [structured] job=03_tddft_wB97XD3 normal=True p-nitroaniline_tddft_study/03_tddft_wB97XD3/p_nitroaniline_tddft_wb97xd3.out#excited_states@L1633:154 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.154768|4.
...CONTENT_TRUNCATED...
4.798|1643 4|0.182404|4.963|1648 5|0.224252|6.102|1654 6|0.241345|6.567|1658 7|0.247659|6.739|1666 8|0.266228|7.244|1673 9|0.275342|7.492|1677 10|0.276183|7.515|1684
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

### E030 — Raw-output provenance of paired excitation values
- [structured] job=02_tddft_pbe0 normal=True p-nitroaniline_tddft_study/02_tddft_pbe0/p_nitroaniline_tddft_pbe0.out#excited_states@L1559:148 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=True;IRoot=unset
root|au|eV|RAW_L 1|0.150823|4.104|1559 2|0.161287|4.389|1564 3|0.169934|4.624|1568 4|0.174191|4.740|1573 5|0.199343|5.424|1578 6|0.219483|5.972|1585 7|0.234504|6.381|1589 8|0.237757|6.470|1592 9|0.247925|6.746|1597 10|0.248587|6.764|1601
- [derived] job= p-nitroaniline_tddft_study/TDDFT_comparison_report.md:205 ::
L200: - DFT-D3 dispersion correction
L201: - Functional development papers
L202: 
L203: ---
L204: 
L205: *Report generated automatically from ORCA 6.0 TDDFT calculations.*

## Agent-delivered final report excerpt
No assistant report text was found.
