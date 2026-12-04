---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE11", "run_id": "2", "display_digest": "bccff1d576a33e6adeb9ccfb2f2e995ce8dc533a2c5680c2fcba3dedc6e9139c", "source_bundle_digest": "f44921b9fba4e317012069cedd994c33b670410d7ae53513bc7ab61a29c130e1", "source_index_digest": "59b14165716c8ede2e1293fa1b1f8f37dd883b3004f0fbb38be5d0a8e3ffd230"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 2
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_States_iter2
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=40
Artifact extensions: .engrad=2, .gbw=4, .hess=2, .inp=4, .md=1, .opt=2, .out=8, .txt=5, .xyz=12

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
TDDFT_PBE0 | 1/1 | NORMAL | ! PBE0 RIJCOSX def2-TZVP def2/J TightSCF | 0/1 | -491.609269703302// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |
TDDFT_wB97XD | 1/1 | NORMAL | ! WB97X-D3 def2-TZVP def2/J RIJCOSX TightSCF | 0/1 | -492.011122309601// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |
p-nitroaniline_opt_PBE0 | 1/1 | NORMAL | ! PBE0 RIJCOSX def2-TZVP def2/J TightSCF Opt Freq XYZFile | 0/1 | -491.758509131098/-491.62988548/-491.67143958 | -289.78;1 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
p-nitroaniline_opt_PBE0_v2 | 1/1 | NORMAL | ! PBE0 RIJCOSX def2-TZVP def2/J TightSCF Opt Freq XYZFile | 0/1 | -491.758807440195/-491.62908805/-491.67115373 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- p-nitroaniline_TDDFT_comparison/p-nitroaniline_initial.xyz | bytes=644
- p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_distorted.xyz | bytes=512
- p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.hess | bytes=108018
- p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.out.v006.xyz | bytes=24568
- p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nit
...CONTENT_TRUNCATED...
v2/p-nitroaniline_opt_PBE0_v2.xyz | bytes=1276
- p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0_v2/p-nitroaniline_opt_PBE0_v2_trj.xyz | bytes=10764
- p-nitroaniline_TDDFT_comparison/p-nitroaniline_xtb.xyz | bytes=1320
- p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md | bytes=7171
- p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/p-nitroaniline_opt_PBE0_v2.xyz | bytes=1276
- p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/p-nitroaniline_opt_PBE0_v2.xyz | bytes=1276

## Scientific evidence sections

### E001 — Para-nitroaniline vertical excitation functional comparison
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agreement
...CONTENT_TRUNCATED...
niline_opt_PBE0_v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:135 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E002 — def2-TZVP basis settings across TDDFT branches
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agreement with ADC(2
...CONTENT_TRUNCATED...
v2/p-nitroaniline_opt_PBE0_v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:90 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652

### E003 — Common and functional-specific ground-state geometry designs
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in ex
...CONTENT_TRUNCATED...
2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:153 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L
...CONTENT_TRUNCATED...
|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652

### E004 — Singlet-root settings for cross-functional state matching
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agree
...CONTENT_TRUNCATED...
ne_opt_PBE0_v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:90 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.
...CONTENT_TRUNCATED...
|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652

### E005 — Para-nitroaniline connectivity and substituent placement
- [geometry] job=p-nitroaniline_xtb p-nitroaniline_TDDFT_comparison/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_TDDFT_comparison/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=9d5c86d326609024ad228e0e
...CONTENT_TRUNCATED...
-0.69446249
L20: H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513854 -1.76647332
L22: H -1.31794523 -1.
...CONTENT_TRUNCATED...
231 1.77414643
- [geometry] job=p-nitroaniline_opt_PBE0.out.v006 p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coor
...CONTENT_TRUNCATED...
-0.69048300
L20: H 1.33580700 1.12461900 -1.76588200
L21: H -1.13558800 1.28468400 -1.76546800
L22: H -1.32014600 -1.11597600 1.75185500
L23: H 1.14963800 -1.29538500 1.77992100

### E006 — Ground-state molecular charge and spin multiplicity
- [geometry] job=p-nitroaniline_xtb p-nitroaniline_TDDFT_comparison/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_TDDFT_comparison/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=9d5c86d326609024ad228e0e61529f
...CONTENT_TRUNCATED...
190089 -0.69446249
L20: H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513854 -1.76647332
L22: H -1.31794523 -1.11679461 1.75
...CONTENT_TRUNCATED...
3
- [geometry] job=p-nitroaniline_opt_PBE0.out.v006 p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate
...CONTENT_TRUNCATED...
794800 -0.69048300
L20: H 1.33580700 1.12461900 -1.76588200
L21: H -1.13558800 1.28468400 -1.76546800
L22: H -1.32014600 -1.11597600 1.75185500
L23: H 1.14963800 -1.29538500 1.77992100

### E007 — Ground-state geometry for vertical-excitation calculations
- [geometry] job=p-nitroaniline_xtb p-nitroaniline_TDDFT_comparison/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_TDDFT_comparison/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=9d5c86d326609
...CONTENT_TRUNCATED...
9
L20: H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513854 -1.76647332
L2
...CONTENT_TRUNCATED...
H 1.15304088 -1.29171231 1.77414643
- [geometry] job=p-nitroaniline_opt_PBE0.out.v006 p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.out.v006.xyz
L3: atom_count=16; formula=C6H
...CONTENT_TRUNCATED...
0
L20: H 1.33580700 1.12461900 -1.76588200
L21: H -1.13558800 1.28468400 -1.76546800
L22: H -1.32014600 -1.11597600 1.75185500
L23: H 1.14963800 -1.29538500 1.77992100

### E008 — Geometry source and electronic-state provenance
- [geometry] job=p-nitroaniline_xtb p-nitroaniline_TDDFT_comparison/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_TDDFT_comparison/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=9d5c86
...CONTENT_TRUNCATED...
H 1.33871479 1.12068432 -1.76013481
L21: H -1.13297738 1.28513854
...CONTENT_TRUNCATED...
75249324
L23: H 1.15304088 -1.29171231 1.77414643
- [geometry] job=p-nitroaniline_opt_PBE0.out.v006 p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.out.v006.xyz
L3: atom_count=16; form
...CONTENT_TRUNCATED...
H 1.33580700 1.12461900 -1.76588200
L21: H -1.13558800 1.28468400 -1.76546800
L22: H -1.32014600 -1.11597600 1.75185500
L23: H 1.14963800 -1.29538500 1.77992100

### E009 — DFT ground-state geometry optimization records
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624
...CONTENT_TRUNCATED...
9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E010 — Geometry assignment across PBE0 and ωB97X-D branches
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.22
...CONTENT_TRUNCATED...
9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E011 — PBE0/def2-TZVP TDDFT calculation records
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652

### E012 — ωB97X-D/def2-TZVP TDDFT calculation records
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E013 — PBE0 functional specification
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|
...CONTENT_TRUNCATED...
0|6.752|1588 10|0.249230|6.782|1594
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652

### E014 — Range-separated functional specification and implementation
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|16
...CONTENT_TRUNCATED...
9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E015 — Vertical and relaxed excitation geometry definitions
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|161
...CONTENT_TRUNCATED...
9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E016 — Root counts and singlet-state settings
- [orca_input] job=p-nitroaniline_opt_PBE0 normal=True p-nitroaniline_TDDFT_comparison/p-nitroaniline_opt_PBE0/p-nitroaniline_opt_PBE0.inp:1 ::
L1: # ORCA 6.0 input file for ground state geometry optimization of p-nitroaniline
L2: # Method: PBE0/def2-TZVP with RIJCOSX approximation
L3: # Task: Geometry optimization followed by frequency analysis
L4: 
L5: ! PBE0 RIJCOSX def2-TZVP def2/J TightSCF Opt Freq XYZFile
L6: 
L7: %pal nprocs 4 end
L8: %maxcore 4000
L9: 
L10: * xyzfile 0 1 p-nitroaniline_xtb.xyz
- [orca_input] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.inp:10 ::
L8: 
L9: %tddft
L10:   NRoots 10
L11: end
L12: 
L13: * xyzfile 0 1 p-nitroaniline_opt_PBE0_v2.xyz
L14: 

### E017 — Excited-state job termination and excitation tables
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E018 — Excitation roots and orbital-gap observables
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132
...CONTENT_TRUNCATED...
9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E019 — Tamm–Dancoff approximation settings
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:155 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4
...CONTENT_TRUNCATED...
4.839|1613 4|0.184470|5.020|1618 5|0.22533
...CONTENT_TRUNCATED...
9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E020 — Electronic-state labels and root-matching provenance
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:153 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4
...CONTENT_TRUNCATED...
4.839|1613 4|0.184470|5.020|1618 5|0.225
...CONTENT_TRUNCATED...
9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594

### E021 — PBE0 low-energy vertical excitation energies
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agreement w
...CONTENT_TRUNCATED...
oaniline_opt_PBE0_v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |

### E022 — ωB97X-D low-energy vertical excitation energies
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:153 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agreement wi
...CONTENT_TRUNCATED...
roaniline_opt_PBE0_v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |

### E023 — State identity of extracted excitation energies
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:153 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:155 ::
L150: 
L151: ---
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellen
...CONTENT_TRUNCATED...
# 7. Files Generated
L168: 
L169: | File | Description |
L170: |------|-------------|
L171: | `p-nitroaniline_opt_PBE0_v2/p-nitroaniline_opt_PBE0_v2.xyz` | Optimized geometry |

### E024 — Excitation-energy units and wavelength conversions
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:153 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:155 ::
L150: 
L151: ---
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in ex
...CONTENT_TRUNCATED...
iles Generated
L168: 
L169: | File | Description |
L170: |------|-------------|
L171: | `p-nitroaniline_opt_PBE0_v2/p-nitroaniline_opt_PBE0_v2.xyz` | Optimized geometry |

### E025 — Cross-functional matching of singlet transitions
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agreement with
...CONTENT_TRUNCATED...
itroaniline_opt_PBE0_v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |

### E026 — Functional-dependent excitation-energy differences
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:153 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agreement
...CONTENT_TRUNCATED...
niline_opt_PBE0_v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |

### E027 — Oscillator strengths, wavelengths, and excitation energies
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:153 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4.175|1603 2|0.172956|4.706|1608 3|0.177835|4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:140 ::
L135: - Predicts additional bright states at higher energies (S₁₀ at 7.57 eV with f=0.83)
L136: - The long-range correction, while beneficial for extended CT systems, appea
...CONTENT_TRUNCATED...
nergy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agreement with ADC(2) benchmarks (4.41 eV) and estimated gas-phase experimental values (~4.2-4.3 eV).
L156: 

### E028 — Range separation and global-hybrid interpretation
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:153 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1
...CONTENT_TRUNCATED...
4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in exc
...CONTENT_TRUNCATED...
v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |

### E029 — Geometry and TDDFT-approximation limitations
- [structured] job=TDDFT_wB97XD normal=True p-nitroaniline_TDDFT_comparison/TDDFT_wB97XD/TDDFT_wB97XD.out#excited_states@L1603:153 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES WB97X-D3/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.153445|4
...CONTENT_TRUNCATED...
4.839|1613 4|0.184470|5.020|1618 5|0.225339|6.132|1624 6|0.243815|6.635|1628 7|0.250718|6.822|1635 8|0.265513|7.225|1642 9|0.276198|7.516|1646 10|0.278051|7.566|1652
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agre
...CONTENT_TRUNCATED...
e_opt_PBE0_v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |

### E030 — Raw-output provenance of paired excitation values
- [structured] job=TDDFT_PBE0 normal=True p-nitroaniline_TDDFT_comparison/TDDFT_PBE0/TDDFT_PBE0.out#excited_states@L1550:150 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=unset;IRoot=unset
root|au|eV|RAW_L 1|0.149538|4.069|1550 2|0.162432|4.420|1555 3|0.169506|4.612|1560 4|0.175662|4.780|1564 5|0.200760|5.463|1569 6|0.222968|6.067|1576 7|0.234864|6.391|1580 8|0.240238|6.537|1583 9|0.248130|6.752|1588 10|0.249230|6.782|1594
- [derived] job= p-nitroaniline_TDDFT_comparison/TDDFT_Comparison_Report.md:157 ::
L152: 
L153: ## 6. Conclusions
L154: 
L155: 1. **PBE0/def2-TZVP** yields the main CT excitation energy of p-nitroaniline at **4.42 eV (280.5 nm)**, in excellent agre
...CONTENT_TRUNCATED...
e_opt_PBE0_v2.xyz` | Optimized geometry |
L172: | `TDDFT_PBE0/TDDFT_PBE0.out` | PBE0 TDDFT output |
L173: | `TDDFT_wB97XD/TDDFT_wB97XD.out` | ωB97X-D3 TDDFT output |

## Agent-delivered final report excerpt
No assistant report text was found.
