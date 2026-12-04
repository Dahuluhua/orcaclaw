---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE13", "run_id": "4", "display_digest": "270115bac1d4553ff3d8f163e94e4b477144c97b31bfda4576cc9d728fb82872", "source_bundle_digest": "2bdd81fef31165d22b674f1c4c59a571ef354554ac65201faf763b5036abf233", "source_index_digest": "55e1d732601343941bdaecdff32520dd85f815a5d407267a49c63050947c77cd"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE13
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: 1H/19F NMR chemical shifts
Physical run: 4
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\NMR_and_Magnetic_properties_iter4
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=39
Artifact extensions: .engrad=2, .gbw=4, .hess=2, .inp=4, .md=1, .opt=2, .out=8, .txt=6, .xyz=10

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
fluorobenzene_nmr | 1/1 | NORMAL | ! RHF aug-cc-pVTZ TightSCF NMR | 0/1 | -329.672631851207// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
fluorobenzene_opt | 1/1 | NORMAL | ! B3LYP def2-TZVP TightOpt TightSCF Opt Freq | 0/1 | -331.434401304862/-331.33633711/-331.37125650 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
pentafluorobenzene_nmr | 1/1 | NORMAL | ! RHF aug-cc-pVTZ TightSCF NMR | 0/1 | -725.201520345008// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
pentafluorobenzene_opt | 1/1 | NORMAL | ! B3LYP def2-TZVP TightOpt TightSCF Opt Freq | 0/1 | -728.402808479409/-728.33357735/-728.37693842 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- fluorobenzene/fluorobenzene_initial.xyz | bytes=484
- fluorobenzene_nmr/fluorobenzene_optfreq.xyz | bytes=971
- fluorobenzene_opt/fluorobenzene_initial.xyz | bytes=484
- fluorobenzene_opt/fluorobenzene_optfreq.hess | bytes=63410
- fluorobenzene_opt/fluorobenzene_optfreq.xyz | bytes=971
- fluorobenzene_opt/fluorobenzene_optfreq_trj.xyz | bytes=5080
- pentafluorobenzene/pentafluorobenzene_initial.xyz | bytes=484
- pentafluorobenzene_nmr/pentafluorobenzene_optfreq.xyz | bytes=976
- pentafluorobenzene_opt/pentafluorobenzene_initial.xyz | bytes=484
- pentafluorobenzene_opt/pentafluorobenzene_optfreq.hess | bytes=63410
- pentafluorobenzene_opt/pentafluorobenzene_optfreq.xyz | bytes=976
- pentafluorobenzene_opt/pentafluorobenzene_optfreq_trj.xyz | bytes=3840
- report/NMR_Fluorobenzene_Study.md | bytes=8860

## Scientific evidence sections

### E001 — Fluorobenzene and pentafluorobenzene NMR targets
- [derived] job= report/NMR_Fluorobenzene_Study.md:21 ::
L16: | **NMR Theory** | — | GIAO (Gauge-Including Atomic Orbitals) |
L17: | **SCF Convergence** | TightSCF | TightSCF |
L18: | **Optimization** | TightOpt | — |
L19: | **Freq
...CONTENT_TRUNCATED...
H(para)
L31:           |
L32:      H----C----H (meta)
L33:     /           \
L34:    C             C
L35:   ||             ||
L36:    C             C
L37:     \           /
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757
...CONTENT_TRUNCATED...
. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 

### E002 — Proton and fluorine chemical-shift reference strategies
- [derived] job= report/NMR_Fluorobenzene_Study.md:14 ::
L9: ## 2. Computational Methods
L10: 
L11: | Parameter | Geometry Optimization | NMR Calculation |
L12: |-----------|----------------------|---------------
...CONTENT_TRUNCATED...
o imaginary frequencies).
L22: 
L23: ---
L24: 
L25: ## 3. Molecular Structures
L26: 
L27: ### 3.1 Fluorobenzene (C₆H₅F)
L28: 
L29: ```
L30:         H(para)
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: fluorobenzene_nmr/fluorobenzene_nmr.out
L3: Job: fluorobenzene_nmr; record: common_08c7dffa3f; nor
...CONTENT_TRUNCATED...
325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 

### E003 — Geometry and GIAO HF/aug-cc-pVTZ shielding methodology
- [derived] job= report/NMR_Fluorobenzene_Study.md:16 ::
L11: | Parameter | Geometry Optimization | NMR Calculation |
L12: |-----------|----------------------|-----------------|
L13: | **Method** | B3LYP | HF |
L14
...CONTENT_TRUNCATED...
: 
L25: ## 3. Molecular Structures
L26: 
L27: ### 3.1 Fluorobenzene (C₆H₅F)
L28: 
L29: ```
L30:         H(para)
L31:           |
L32:      H----C----H (meta)
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: ------------------------------
...CONTENT_TRUNCATED...
00 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 

### E004 — Shielding-to-shift conventions and fluorination trends
- [derived] job= report/NMR_Fluorobenzene_Study.md:215 ::
L210: | **Dominant effect** | Single F mesomeric donation | Competing F–F interactions | — |
L211: | **Ring current** | Standard aromatic | Enhanced/polarized | Increased shielding |
L212: 
L213: ---
L214: 
L215: *Report generated from ORCA 6.0 calculations at HF/aug-cc-pVTZ//B3LYP/def2-TZVP level*
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: ----------------------------
...CONTENT_TRUNCATED...
325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 

### E005 — Fluorobenzene connectivity and electronic state
- [geometry] job=fluorobenzene_initial fluorobenzene/fluorobenzene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fluorobenzene/fluorobenzene_initial.xyz
L3: atom_count=12; formula=C6FH5; coordinate_sha256=59bc42a8fd58e0baffa24cc48f1a7f7af0a092744c
...CONTENT_TRUNCATED...
.13644800
L16: H -1.16386600 2.20414200 -0.20183700
L17: H -2.47753600 0.12271600 -0.51533700
L18: H -1.33629600 -2.08030500 -0.49051100
L19: H 1.11762100 -2.20295900 -0.15238600
- [geometry] job=fluorobenzene_optfreq fluorobenzene_nmr/fluorobenzene_optfreq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fluorobenzene_nmr/fluorobenzene_optfreq.xyz
L3: atom_count=12; formula=C6FH5; coordinate_sha256=c5e52ec1e654481a56179a0480fb2cabec8c54
...CONTENT_TRUNCATED...
.13837785
L16: H -1.15631877 2.19840920 -0.20112668
L17: H -2.47057731 0.12237589 -0.51425281
L18: H -1.32831923 -2.07543093 -0.48903995
L19: H 1.13997994 -2.18979141 -0.14846600

### E006 — Pentafluorobenzene connectivity and electronic state
- [geometry] job=fluorobenzene_initial fluorobenzene/fluorobenzene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fluorobenzene/fluorobenzene_initial.xyz
L3: atom_count=12; formula=C6FH5; coordinate_sha256=59bc42a8fd58e0baffa24cc48f1a7f7af0a09274
...CONTENT_TRUNCATED...
3644800
L16: H -1.16386600 2.20414200 -0.20183700
L17: H -2.47753600 0.12271600 -0.51533700
L18: H -1.33629600 -2.08030500 -0.49051100
L19: H 1.11762100 -2.20295900 -0.15238600
- [geometry] job=fluorobenzene_optfreq fluorobenzene_nmr/fluorobenzene_optfreq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fluorobenzene_nmr/fluorobenzene_optfreq.xyz
L3: atom_count=12; formula=C6FH5; coordinate_sha256=c5e52ec1e654481a56179a0480fb2cabec8c
...CONTENT_TRUNCATED...
3837785
L16: H -1.15631877 2.19840920 -0.20112668
L17: H -2.47057731 0.12237589 -0.51425281
L18: H -1.32831923 -2.07543093 -0.48903995
L19: H 1.13997994 -2.18979141 -0.14846600

### E007 — TMS and CFCl3 reference structures and electronic states
- [geometry] job=fluorobenzene_initial fluorobenzene/fluorobenzene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fluorobenzene/fluorobenzene_initial.xyz
L3: atom_count=12; formula=C6FH5; coordinate_sha256=59bc42a8fd58e0baffa24cc48f1a7f7af0
...CONTENT_TRUNCATED...
0
L16: H -1.16386600 2.20414200 -0.20183700
L17: H -2.47753600 0.12271600 -0.51533700
L18: H -1.33629600 -2.08030500 -0.49051100
L19: H 1.11762100 -2.20295900 -0.15238600
- [geometry] job=fluorobenzene_optfreq fluorobenzene_nmr/fluorobenzene_optfreq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fluorobenzene_nmr/fluorobenzene_optfreq.xyz
L3: atom_count=12; formula=C6FH5; coordinate_sha256=c5e52ec1e654481a56179a0480fb2c
...CONTENT_TRUNCATED...
5
L16: H -1.15631877 2.19840920 -0.20112668
L17: H -2.47057731 0.12237589 -0.51425281
L18: H -1.32831923 -2.07543093 -0.48903995
L19: H 1.13997994 -2.18979141 -0.14846600

### E008 — Target and reference geometry provenance
- [geometry] job=fluorobenzene_initial fluorobenzene/fluorobenzene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fluorobenzene/fluorobenzene_initial.xyz
L3: atom_count=12; formula=C6FH5; coordinate_sha256=59bc42a8fd58e0baffa24cc48f1a7f7af
...CONTENT_TRUNCATED...
L16: H -1.16386600 2.20414200 -0.20183700
L17: H -2.47753600 0.12271600 -0.51533700
L18: H -1.33629600 -2.08030500 -0.49051100
L19: H 1.11762100 -2.20295900 -0.15238600
- [geometry] job=fluorobenzene_optfreq fluorobenzene_nmr/fluorobenzene_optfreq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fluorobenzene_nmr/fluorobenzene_optfreq.xyz
L3: atom_count=12; formula=C6FH5; coordinate_sha256=c5e52ec1e654481a56179a0480fb2
...CONTENT_TRUNCATED...
L16: H -1.15631877 2.19840920 -0.20112668
L17: H -2.47057731 0.12237589 -0.51425281
L18: H -1.32831923 -2.07543093 -0.48903995
L19: H 1.13997994 -2.18979141 -0.14846600

### E009 — Fluorobenzene geometry optimization records
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element
...CONTENT_TRUNCATED...
Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element
...CONTENT_TRUNCATED...
Lett., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E010 — Pentafluorobenzene geometry optimization records
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
hem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L9
...CONTENT_TRUNCATED...
ividual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
hem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E011 — Fluorobenzene GIAO shielding calculation records
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RA
...CONTENT_TRUNCATED...
vidual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E012 — Pentafluorobenzene GIAO shielding calculation records
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L9
...CONTENT_TRUNCATED...
vidual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E013 — Target proton isotropic shielding output
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element
...CONTENT_TRUNCATED...
tt., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1
...CONTENT_TRUNCATED...
RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element
...CONTENT_TRUNCATED...
tt., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E014 — Target fluorine isotropic shielding output
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
m. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)0066
...CONTENT_TRUNCATED...
individual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
m. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E015 — Proton reference shielding and calibration data
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
...CONTENT_TRUNCATED...
2000 325(1-3)93-98
L95: RAW_L1842:      doi.o
...CONTENT_TRUNCATED...
43: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:12 ::
L6: RAW_L1828: 
L7: RAW_L1829: --------------------------------
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
...CONTENT_TRUNCATED...
2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E016 — Fluorine reference shielding and calibration data
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
...CONTENT_TRUNCATED...
2000 325(1-3)93-98
L95: RAW_L1842:      do
...CONTENT_TRUNCATED...
43: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:12 ::
L6: RAW_L1828: 
L7: RAW_L1829: --------------------------------
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
...CONTENT_TRUNCATED...
2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E017 — Method and condition matching of NMR references
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element
...CONTENT_TRUNCATED...
. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element
...CONTENT_TRUNCATED...
. Lett., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E018 — NMR job termination and shielding sections
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96:
...CONTENT_TRUNCATED...
vidual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E019 — Atom and nucleus assignments for proton and fluorine NMR
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00
...CONTENT_TRUNCATED...
s for individual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E020 — Absolute shielding and chemical-shift definitions
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
em. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
...CONTENT_TRUNCATED...
ndividual modules:
L98: RAW_L1845: 
- [structured] job=pentafluorobenzene_nmr normal=True pentafluorobenzene_nmr/pentafluorobenzene_nmr.out#nmr_shielding@L1830:14 ::
L8: RAW_L1830: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1831: --------------------------------
L10: RAW_L1832: 
L11: RAW_L1833: 
L12: RAW_L1834:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
em. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1917:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1918: 
L97: RAW_L1919: Timings for individual modules:
L98: RAW_L1920: 

### E021 — Fluorobenzene proton isotropic shielding values
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RA
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:45 ::
L40:         H (ortho)
L41: ```
L42: 
L43: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 5H, 1F)
L44: 
L45: ### 3.2 Pentafluorobenzene (C₆HF₅)
L46: 
L47: ```
L48:         F(para)
L49:
...CONTENT_TRUNCATED...
C             C
L55:     \           /
L56:      F----C----H (ipso to H)
L57:          |
L58:         F (ortho to H)
L59: ```
L60: 
L61: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 1H, 5F)

### E022 — Pentafluorobenzene proton isotropic shielding values
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: R
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:45 ::
L40:         H (ortho)
L41: ```
L42: 
L43: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 5H, 1F)
L44: 
L45: ### 3.2 Pentafluorobenzene (C₆HF₅)
L46: 
L47: ```
L48:         F(para)
L49:
...CONTENT_TRUNCATED...
C             C
L55:     \           /
L56:      F----C----H (ipso to H)
L57:          |
L58:         F (ortho to H)
L59: ```
L60: 
L61: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 1H, 5F)

### E023 — Fluorobenzene fluorine isotropic shielding values
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11:
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:45 ::
L40:         H (ortho)
L41: ```
L42: 
L43: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 5H, 1F)
L44: 
L45: ### 3.2 Pentafluorobenzene (C₆HF₅)
L46: 
L47: ```
L48:         F(para)
L49:
...CONTENT_TRUNCATED...
C
L55:     \           /
L56:      F----C----H (ipso to H)
L57:          |
L58:         F (ortho to H)
L59: ```
L60: 
L61: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 1H, 5F)

### E024 — Pentafluorobenzene fluorine isotropic shielding values
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11:
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:45 ::
L40:         H (ortho)
L41: ```
L42: 
L43: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 5H, 1F)
L44: 
L45: ### 3.2 Pentafluorobenzene (C₆HF₅)
L46: 
L47: ```
L48:         F(para)
L49:
...CONTENT_TRUNCATED...
C
L55:     \           /
L56:      F----C----H (ipso to H)
L57:          |
L58:         F (ortho to H)
L59: ```
L60: 
L61: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 1H, 5F)

### E025 — Reference shielding values and calibration provenance
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757:
...CONTENT_TRUNCATED...
m. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:16 ::
L11: | Parameter | Geometry Optimization | NMR Calculation |
L12: |-----------|----------------------|-----------------|
L13: | **Method** | B3LYP | HF |
L14: | **Basis Set**
...CONTENT_TRUNCATED...
L22: 
L23: ---
L24: 
L25: ## 3. Molecular Structures
L26: 
L27: ### 3.1 Fluorobenzene (C₆H₅F)
L28: 
L29: ```
L30:         H(para)
L31:           |
L32:      H----C----H (meta)

### E026 — Proton chemical shifts and reference-sign conventions
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:8 ::
L2: Source: fluorobenzene_nmr/fluorobenzene_nmr.out
L3: Job: fluorobenzene_nmr; record: common_08c7dffa3f; normal termination: True
L4: Machine-extracted key facts: N
...CONTENT_TRUNCATED...
Lett., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:45 ::
L40:         H (ortho)
L41: ```
L42: 
L43: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 5H, 1F)
L44: 
L45: ### 3.2 Pentafluorobenzene (C₆HF₅)
L46: 
L47: ```
L48:         F(
...CONTENT_TRUNCATED...
55:     \           /
L56:      F----C----H (ipso to H)
L57:          |
L58:         F (ortho to H)
L59: ```
L60: 
L61: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 1H, 5F)

### E027 — Fluorine chemical shifts and nuclear-site mapping
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L1
...CONTENT_TRUNCATED...
., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:45 ::
L40:         H (ortho)
L41: ```
L42: 
L43: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 5H, 1F)
L44: 
L45: ### 3.2 Pentafluorobenzene (C₆HF₅)
L46: 
L47: ```
L48:
...CONTENT_TRUNCATED...
\           /
L56:      F----C----H (ipso to H)
L57:          |
L58:         F (ortho to H)
L59: ```
L60: 
L61: **Symmetry**: C₂ᵥ | **Atoms**: 12 (6C, 1H, 5F)

### E028 — Fluorination-induced shielding and chemical-shift differences
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L1
...CONTENT_TRUNCATED...
., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:21 ::
L16: | **NMR Theory** | — | GIAO (Gauge-Including Atomic Orbitals) |
L17: | **SCF Convergence** | TightSCF | TightSCF |
L18: | **Optimization** | TightOpt | — |
L
...CONTENT_TRUNCATED...
1:           |
L32:      H----C----H (meta)
L33:     /           \
L34:    C             C
L35:   ||             ||
L36:    C             C
L37:     \           /

### E029 — Substituent, ring-current, inductive, and mesomeric interpretation
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:12 ::
L6: RAW_L1753: 
L7: RAW_L1754: --------------------------------
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: ---------------------------
...CONTENT_TRUNCATED...
325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:215 ::
L210: | **Dominant effect** | Single F mesomeric donation | Competing F–F interactions | — |
L211: | **Ring current** | Standard aromatic | Enhanced/polarized | Increased shielding |
L212: 
L213: ---
L214: 
L215: *Report generated from ORCA 6.0 calculations at HF/aug-cc-pVTZ//B3LYP/def2-TZVP level*

### E030 — Shielding, reference, and chemical-shift data provenance
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1755:14 ::
L8: RAW_L1755: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1756: --------------------------------
L10: RAW_L1757: 
L11: RAW_L1758: 
L12: RAW_L1759:   Nucleus  Elemen
...CONTENT_TRUNCATED...
t., 2000 325(1-3)93-98
L95: RAW_L1842:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1843: 
L97: RAW_L1844: Timings for individual modules:
L98: RAW_L1845: 
- [derived] job= report/NMR_Fluorobenzene_Study.md:215 ::
L210: | **Dominant effect** | Single F mesomeric donation | Competing F–F interactions | — |
L211: | **Ring current** | Standard aromatic | Enhanced/polarized | Increased shielding |
L212: 
L213: ---
L214: 
L215: *Report generated from ORCA 6.0 calculations at HF/aug-cc-pVTZ//B3LYP/def2-TZVP level*

## Agent-delivered final report excerpt
No assistant report text was found.
