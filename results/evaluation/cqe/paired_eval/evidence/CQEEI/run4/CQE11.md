---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE11", "run_id": "4", "display_digest": "6397504d76c86d2b1e552cc6c2c8167fb5c7213d005b47dc0655d165c37c6be8", "source_bundle_digest": "2e300d43decd61a3f45909bc4c095e04bbb30f04c1fdea11d7a88d0395093ce8", "source_index_digest": "b7092ea7e1ae861db03ba3f6edb9124f9a799c0c417c43862f3fa6f7154a2208"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE11
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: p-nitroaniline TDDFT comparison
Physical run: 4
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_States_iter4
Indexed calculations=4; normal terminations=4; logical jobs=3; scientific artifacts=40
Artifact extensions: .engrad=2, .gbw=4, .hess=2, .inp=4, .md=1, .opt=2, .out=8, .txt=6, .xyz=11

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
pna_opt_pbe0 | 2/2 | NORMAL | ! PBE0 def2-TZVP def2/J RIJCOSX TightSCF Opt Freq | 0/1 | -491.758811565014/-491.62909406/-491.67116807 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
tddft_pbe0 | 1/1 | NORMAL | ! PBE0 def2-TZVP def2/J RIJCOSX TightSCF | 0/1 | -491.610110263776// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |
tddft_wb97xd3bj | 1/1 | NORMAL | ! wB97X-D3BJ def2-TZVP def2/J RIJCOSX TightSCF | 0/1 | -492.311107926773// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |

## High-value scientific sidecars
- pna_tddft_comparison/p-nitroaniline_initial.xyz | bytes=644
- pna_tddft_comparison/p-nitroaniline_xtb.xyz | bytes=1320
- pna_tddft_comparison/pna_opt_pbe0/p-nitroaniline_xtb.xyz | bytes=1320
- pna_tddft_comparison/pna_opt_pbe0/pna_distorted.xyz | bytes=511
- pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.hess | bytes=108018
- pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.out.v006.xyz | bytes=24568
- pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.xyz | bytes=1262
- pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq_trj.xyz | bytes=5698
- pna_tddft_comparison/pna_opt_pbe0/pna_reopt_freq.hess | bytes=108018
- pna_tddft_comparison/pna_opt_pbe0/pna_reopt_freq.xyz | bytes=1264
- pna_tddft_comparison/pna_opt_pbe0/pna_reopt_freq_trj.xyz | bytes=10608
- pna_tddft_comparison/TDDFT_Comparison_Report.md | bytes=7003
- pna_tddft_comparison/tddft_pbe0/pna_reopt_freq.xyz | bytes=1264
- pna_tddft_comparison/tddft_wb97xd3bj/pna_reopt_freq.xyz | bytes=1264

## Scientific evidence sections

### E001 — Para-nitroaniline vertical excitation functional comparison
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor systems), range-
...CONTENT_TRUNCATED...
│   ├── tddft_pbe0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:130 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E002 — def2-TZVP basis settings across TDDFT branches
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor systems), range-separated f
...CONTENT_TRUNCATED...
be0/
L154: │   ├── tddft_pbe0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:93 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620

### E003 — Common and functional-specific ground-state geometry designs
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor
...CONTENT_TRUNCATED...
0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_
...CONTENT_TRUNCATED...
|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620

### E004 — Singlet-root settings for cross-functional state matching
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor systems), ra
...CONTENT_TRUNCATED...
├── tddft_pbe0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:93 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|
...CONTENT_TRUNCATED...
|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620

### E005 — Para-nitroaniline connectivity and substituent placement
- [geometry] job=p-nitroaniline_xtb pna_tddft_comparison/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pna_tddft_comparison/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=6d15dad46126e8f7b5c1f06b06b2b709644
...CONTENT_TRUNCATED...
-0.84971475
L20: H -1.09226792 -1.12887705 -1.91786572
L21: H 1.37167757 -0.88375659 -1.84198748
L22: H 1.07250294 1.12260924 1.90922418
L23: H -1.39264429 0.88622078 1.84968280
- [geometry] job=pna_opt_freq.out.v006 pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=5c73ba56001d1fcef22
...CONTENT_TRUNCATED...
-0.84559300
L20: H -1.08835500 -1.13168400 -1.92412200
L21: H 1.37356400 -0.88329300 -1.84138400
L22: H 1.07482400 1.12227200 1.90849100
L23: H -1.38954100 0.88995300 1.85587800

### E006 — Ground-state molecular charge and spin multiplicity
- [geometry] job=p-nitroaniline_xtb pna_tddft_comparison/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pna_tddft_comparison/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=6d15dad46126e8f7b5c1f06b06b2b7096441ed644
...CONTENT_TRUNCATED...
534080 -0.84971475
L20: H -1.09226792 -1.12887705 -1.91786572
L21: H 1.37167757 -0.88375659 -1.84198748
L22: H 1.07250294 1.12260924 1.90922418
L23: H -1.39264429 0.88622078 1.84968280
- [geometry] job=pna_opt_freq.out.v006 pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=5c73ba56001d1fcef225f9381
...CONTENT_TRUNCATED...
431300 -0.84559300
L20: H -1.08835500 -1.13168400 -1.92412200
L21: H 1.37356400 -0.88329300 -1.84138400
L22: H 1.07482400 1.12227200 1.90849100
L23: H -1.38954100 0.88995300 1.85587800

### E007 — Ground-state geometry for vertical-excitation calculations
- [geometry] job=p-nitroaniline_xtb pna_tddft_comparison/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pna_tddft_comparison/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=6d15dad46126e8f7b5c1f06b
...CONTENT_TRUNCATED...
5
L20: H -1.09226792 -1.12887705 -1.91786572
L21: H 1.37167757 -0.88375659 -1.84198748
L22: H 1.07250294 1.12260924 1.90922418
L23: H -1.39264429 0.88622078 1.84968280
- [geometry] job=pna_opt_freq.out.v006 pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=5c73ba56
...CONTENT_TRUNCATED...
0
L20: H -1.08835500 -1.13168400 -1.92412200
L21: H 1.37356400 -0.88329300 -1.84138400
L22: H 1.07482400 1.12227200 1.90849100
L23: H -1.38954100 0.88995300 1.85587800

### E008 — Geometry source and electronic-state provenance
- [geometry] job=p-nitroaniline_xtb pna_tddft_comparison/p-nitroaniline_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pna_tddft_comparison/p-nitroaniline_xtb.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=6d15dad46126e8f7b
...CONTENT_TRUNCATED...
H -1.09226792 -1.12887705 -1.91786572
L21: H 1.37167757 -0.88375659 -1.84198748
L22: H 1.07250294 1.12260924 1.90922418
L23: H -1.39264429 0.88622078 1.84968280
- [geometry] job=pna_opt_freq.out.v006 pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pna_tddft_comparison/pna_opt_pbe0/pna_opt_freq.out.v006.xyz
L3: atom_count=16; formula=C6H6N2O2; coordinate_sha256=5
...CONTENT_TRUNCATED...
H -1.08835500 -1.13168400 -1.92412200
L21: H 1.37356400 -0.88329300 -1.84138400
L22: H 1.07482400 1.12227200 1.90849100
L23: H -1.38954100 0.88995300 1.85587800

### E009 — DFT ground-state geometry optimization records
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588
...CONTENT_TRUNCATED...
|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E010 — Geometry assignment across PBE0 and ωB97X-D branches
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.22
...CONTENT_TRUNCATED...
|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E011 — PBE0/def2-TZVP TDDFT calculation records
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620

### E012 — ωB97X-D/def2-TZVP TDDFT calculation records
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E013 — PBE0 functional specification
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.23
...CONTENT_TRUNCATED...
0|6.389|1605 10|0.249178|6.780|1608
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620

### E014 — Range-separated functional specification and implementation
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4
...CONTENT_TRUNCATED...
7|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.
...CONTENT_TRUNCATED...
|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E015 — Vertical and relaxed excitation geometry definitions
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4
...CONTENT_TRUNCATED...
7|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.0
...CONTENT_TRUNCATED...
|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E016 — Root counts and singlet-state settings
- [orca_input] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.inp:11 ::
L9: 
L10: %tddft
L11:   NRoots   10
L12:   TDA      false
L13:   Triplets false
L14: end
L15: 
L16: * xyzfile 0 1 pna_reopt_freq.xyz
- [orca_input] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.inp:11 ::
L9: 
L10: %tddft
L11:   NRoots   10
L12:   TDA      false
L13:   Triplets false
L14: end
L15: 
L16: * xyzfile 0 1 pna_reopt_freq.xyz

### E017 — Excited-state job termination and excitation tables
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E018 — Excitation roots and orbital-gap observables
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026
...CONTENT_TRUNCATED...
|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E019 — Tamm–Dancoff approximation settings
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:158 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461
...CONTENT_TRUNCATED...
4.745|1578 4|0.183342|4.989|1583 5|0.221460|
...CONTENT_TRUNCATED...
|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E020 — Electronic-state labels and root-matching provenance
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461
...CONTENT_TRUNCATED...
4.745|1578 4|0.183342|4.989|1583 5|0.22146
...CONTENT_TRUNCATED...
|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608

### E021 — PBE0 low-energy vertical excitation energies
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor systems), range-se
...CONTENT_TRUNCATED...
: │   ├── tddft_pbe0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors

### E022 — ωB97X-D low-energy vertical excitation energies
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:136 ::
L131: 
L132: ## 5. Conclusions
L133: 
L134: 1. **For planar p-nitroaniline, PBE0 provides excellent agreement with experimental gas-phase excitation energies** (error: 0.03
...CONTENT_TRUNCATED...
_freq.xyz           # Optimized geometry (true minimum)
L151: │   ├── pna_reopt_freq.out           # Optimization output
L152: │   └── pna_reopt_freq.hess          # Hessian

### E023 — State identity of extracted excitation energies
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:136 ::
L131: 
L132: ## 5. Conclusions
L133: 
L134: 1. **For planar p-nitroaniline, PBE0 provides excellent agreement with experimental gas-phase excitation energies** (error: 0.03 eV)
...CONTENT_TRUNCATED...
opt_freq.xyz           # Optimized geometry (true minimum)
L151: │   ├── pna_reopt_freq.out           # Optimization output
L152: │   └── pna_reopt_freq.hess          # Hessian

### E024 — Excitation-energy units and wavelength conversions
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:136 ::
L131: 
L132: ## 5. Conclusions
L133: 
L134: 1. **For planar p-nitroaniline, PBE0 provides excellent agreement with experimental gas-phase excitation energies** (error: 0.
...CONTENT_TRUNCATED...
eq.xyz           # Optimized geometry (true minimum)
L151: │   ├── pna_reopt_freq.out           # Optimization output
L152: │   └── pna_reopt_freq.hess          # Hessian

### E025 — Cross-functional matching of singlet transitions
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:139 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor systems), range-separ
...CONTENT_TRUNCATED...
154: │   ├── tddft_pbe0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors

### E026 — Functional-dependent excitation-energy differences
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor systems), range-
...CONTENT_TRUNCATED...
│   ├── tddft_pbe0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors

### E027 — Oscillator strengths, wavelengths, and excitation energies
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461|4.203|1568 2|0.173525|4.722|1573 3|0.174367|4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:136 ::
L131: 
L132: ## 5. Conclusions
L133: 
L134: 1. **For planar p-nitroaniline, PBE0 provides excellent agreement with experimental gas-phase excitation energies** (error: 0.03
...CONTENT_TRUNCATED...
freq.xyz           # Optimized geometry (true minimum)
L151: │   ├── pna_reopt_freq.out           # Optimization output
L152: │   └── pna_reopt_freq.hess          # Hessian

### E028 — Range separation and global-hybrid interpretation
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L
...CONTENT_TRUNCATED...
4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor
...CONTENT_TRUNCATED...
e0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors

### E029 — Geometry and TDDFT-approximation limitations
- [structured] job=tddft_wb97xd3bj normal=True pna_tddft_comparison/tddft_wb97xd3bj/tddft_wb97xd3bj.out#excited_states@L1568:156 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES wB97X-D3BJ/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.154461
...CONTENT_TRUNCATED...
4.745|1578 4|0.183342|4.989|1583 5|0.221460|6.026|1588 6|0.240069|6.533|1593 7|0.246659|6.712|1600 8|0.247071|6.723|1608 9|0.264347|7.193|1614 10|0.279135|7.596|1620
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor systems), r
...CONTENT_TRUNCATED...
── tddft_pbe0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors

### E030 — Raw-output provenance of paired excitation values
- [structured] job=tddft_pbe0 normal=True pna_tddft_comparison/tddft_pbe0/tddft_pbe0.out#excited_states@L1570:144 ::
Exact ORCA result section: excited_states
TD-DFT/TDA EXCITED STATES PBE0/def2-TZVP;cycle=unlabelled;table=1/1;TDA=false;IRoot=unset
root|au|eV|RAW_L 1|0.148701|4.046|1570 2|0.155196|4.223|1575 3|0.168497|4.585|1579 4|0.173827|4.730|1583 5|0.194366|5.289|1587 6|0.222122|6.044|1592 7|0.233690|6.359|1596 8|0.234174|6.372|1600 9|0.234790|6.389|1605 10|0.249178|6.780|1608
- [derived] job= pna_tddft_comparison/TDDFT_Comparison_Report.md:140 ::
L135: 
L136: 2. **This result is specific to moderate CT systems.** For strongly charge-separated states (e.g., twisted geometries, donor-bridge-acceptor systems), r
...CONTENT_TRUNCATED...
── tddft_pbe0.inp               # Input file
L155: │   ├── tddft_pbe0.out               # Output file
L156: │   └── tddft_pbe0.cis               # TDDFT eigenvectors

## Agent-delivered final report excerpt
No assistant report text was found.
