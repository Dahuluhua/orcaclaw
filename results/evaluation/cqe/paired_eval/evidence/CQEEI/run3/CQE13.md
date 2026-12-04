---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE13", "run_id": "3", "display_digest": "7c29c81ed15bdbaba12b73b43c751dad0b6d20e68c11c5a623b0ee15a8ed3a78", "source_bundle_digest": "9cce6be9df5b7cb009ae0b1c1c4e9b44b8695a48d443d6a930c1549d1feac938", "source_index_digest": "f4ea8099b71b82172b71cdd5d4d0e0ab54e3e574153d39cad9212991f939f4c9"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE13
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: 1H/19F NMR chemical shifts
Physical run: 3
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\NMR_and_Magnetic_properties_iter3
Indexed calculations=8; normal terminations=8; logical jobs=8; scientific artifacts=71
Artifact extensions: .engrad=4, .gbw=8, .hess=4, .inp=8, .md=1, .opt=4, .out=16, .txt=10, .xyz=16

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
CFCl3 | 1/1 | NORMAL | ! HF def2-TZVP TightSCF Opt Freq | 0/1 | -1515.868040365041/-1515.84964705/-1515.88436882 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
CFCl3_NMR | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -1515.886988923829// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
TMS | 1/1 | NORMAL | ! HF def2-TZVP TightSCF Opt Freq | 0/1 | -447.505663961765/-447.34126916/-447.38089261 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
TMS_NMR | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -447.508725207142// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
fluorobenzene | 1/1 | NORMAL | ! HF def2-TZVP TightSCF Opt Freq | 0/1 | -329.681839883913/-329.57797774/-329.61167400 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
fluorobenzene_NMR | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -329.674160654425// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
pentafluorobenzene | 1/1 | NORMAL | ! HF def2-TZVP TightSCF Opt Freq | 0/1 | -725.232451335043/-725.15867355/-725.20018609 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
pentafluorobenzene_NMR | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -725.205948203707// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |

## High-value scientific sidecars
- CFCl3/CFCl3.hess | bytes=13290
- CFCl3/CFCl3.xyz | bytes=430
- CFCl3/CFCl3_initial.xyz | bytes=203
- CFCl3/CFCl3_trj.xyz | bytes=1450
- CFCl3_NMR/CFCl3.xyz | bytes=430
- fluorobenzene/fluorobenzene.hess | bytes=63410
- fluorobenzene/fluorobenzene.xyz | bytes=963
- fluorobenzene/fluorobenzene_initial.xyz | bytes=484
- fluorobenzene/fluorobenzene_trj.xyz | bytes=3762
- fluorobenzene_NMR/fluorobenzene.xyz | bytes=963
- pentafluorobenzene/pentafluorobenzene.hess | bytes=63410
- pentafluorobenzene/pentafluorobenzene.xyz | bytes=968
- pentafluorobenzene/pentafluorobenzene_initial.xyz | bytes=484
- pentafluorobenzene/pentafluorobenzene_trj.xyz | bytes=3792
- pentafluorobenzene_NMR/pentafluorobenzene.xyz | bytes=968
- results/NMR_Chemical_Shift_Report.md | bytes=10601
- TMS/TMS.hess | bytes=121485
- TMS/TMS.xyz | bytes=1328
- TMS/TMS_initial.xyz | bytes=684
- TMS/TMS_trj.xyz | bytes=4260
- TMS_NMR/TMS.xyz | bytes=1328

## Scientific evidence sections

### E001 — Fluorobenzene and pentafluorobenzene NMR targets
- [derived] job= results/NMR_Chemical_Shift_Report.md:146 ::
L141: │  │  Moderate +M effect │ → Donates π-electron density          │
L142: │  └─────────────────────┘                                        │
L143: │
...CONTENT_TRUNCATED...
ted ¹⁹F Chemical Shifts
L160: 
L161: | Compound | Position | Calc (ppm) | Exp (ppm) | Relative Order |
L162: |----------|----------|------------|-----------|----------------|
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303
...CONTENT_TRUNCATED...
%
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****

### E002 — Proton and fluorine chemical-shift reference strategies
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159
...CONTENT_TRUNCATED...
for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: CFCl3_NMR/CFCl3_NMR.out
L3: Job: CFCl3_NMR; record: common_9a4ec421b5; normal termination: True
L4
...CONTENT_TRUNCATED...
Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****

### E003 — Geometry and GIAO HF/aug-cc-pVTZ shielding methodology
- [derived] job= results/NMR_Chemical_Shift_Report.md:146 ::
L141: │  │  Moderate +M effect │ → Donates π-electron density          │
L142: │  └─────────────────────┘                                        │
L143: │
...CONTENT_TRUNCATED...
Shifts
L160: 
L161: | Compound | Position | Calc (ppm) | Exp (ppm) | Relative Order |
L162: |----------|----------|------------|-----------|----------------|
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: ------------------------------
...CONTENT_TRUNCATED...
: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****

### E004 — Shielding-to-shift conventions and fluorination trends
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159
...CONTENT_TRUNCATED...
for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: ----------------------------
...CONTENT_TRUNCATED...
Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****

### E005 — Fluorobenzene connectivity and electronic state
- [geometry] job=TMS TMS/TMS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=8df227816b867dfde4610e8334e12bc30bbe5a379f247f177c8f163f6eb5fd83
L4:
...CONTENT_TRUNCATED...
53464580
L21: H 0.69309037 1.96902807 -1.36402084
L22: H -1.93978042 -0.47325825 -1.49374564
L23: H -0.42866060 -0.79834923 -2.32311978
L24: H -1.05074776 -1.94621055 -1.15160331
- [geometry] job=CFCl3 CFCl3/CFCl3.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=36690a8b64ee564588de69d3fc1468e72aa7cf989194f724a860c06c4dad93f8
L4
...CONTENT_TRUNCATED...
7847623
L9: C -0.00292785 -0.00465209 0.06964699
L10: Cl -0.31161878 1.66305616 -0.38772438
L11: Cl 1.59966935 -0.50005785 -0.45187456
L12: Cl -1.22717853 -1.06626566 -0.60852427

### E006 — Pentafluorobenzene connectivity and electronic state
- [geometry] job=TMS TMS/TMS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=8df227816b867dfde4610e8334e12bc30bbe5a379f247f177c8f163f6eb5fd83
L
...CONTENT_TRUNCATED...
464580
L21: H 0.69309037 1.96902807 -1.36402084
L22: H -1.93978042 -0.47325825 -1.49374564
L23: H -0.42866060 -0.79834923 -2.32311978
L24: H -1.05074776 -1.94621055 -1.15160331
- [geometry] job=CFCl3 CFCl3/CFCl3.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=36690a8b64ee564588de69d3fc1468e72aa7cf989194f724a860c06c4dad93f8
...CONTENT_TRUNCATED...
47623
L9: C -0.00292785 -0.00465209 0.06964699
L10: Cl -0.31161878 1.66305616 -0.38772438
L11: Cl 1.59966935 -0.50005785 -0.45187456
L12: Cl -1.22717853 -1.06626566 -0.60852427

### E007 — TMS and CFCl3 reference structures and electronic states
- [geometry] job=TMS TMS/TMS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=8df227816b867dfde4610e8334e12bc30bbe5a379f247f177c8f163f6eb5
...CONTENT_TRUNCATED...
L21: H 0.69309037 1.96902807 -1.36402084
L22: H -1.93978042 -0.47325825 -1.49374564
L23: H -0.42866060 -0.79834923 -2.32311978
L24: H -1.05074776 -1.94621055 -1.15160331
- [geometry] job=CFCl3 CFCl3/CFCl3.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=36690a8b64ee564588de69d3fc1468e72aa7cf989194f724a860c06c4da
...CONTENT_TRUNCATED...
L9: C -0.00292785 -0.00465209 0.06964699
L10: Cl -0.31161878 1.66305616 -0.38772438
L11: Cl 1.59966935 -0.50005785 -0.45187456
L12: Cl -1.22717853 -1.06626566 -0.60852427

### E008 — Target and reference geometry provenance
- [geometry] job=TMS TMS/TMS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=8df227816b867dfde4610e8334e12bc30bbe5a379f247f177c8f163f6eb
...CONTENT_TRUNCATED...
L21: H 0.69309037 1.96902807 -1.36402084
L22: H -1.93978042 -0.47325825 -1.49374564
L23: H -0.42866060 -0.79834923 -2.32311978
L24: H -1.05074776 -1.94621055 -1.15160331
- [geometry] job=CFCl3 CFCl3/CFCl3.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=36690a8b64ee564588de69d3fc1468e72aa7cf989194f724a860c06c4d
...CONTENT_TRUNCATED...
9: C -0.00292785 -0.00465209 0.06964699
L10: Cl -0.31161878 1.66305616 -0.38772438
L11: Cl 1.59966935 -0.50005785 -0.45187456
L12: Cl -1.22717853 -1.06626566 -0.60852427

### E009 — Fluorobenzene geometry optimization records
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element
...CONTENT_TRUNCATED...
RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element
...CONTENT_TRUNCATED...
Lett., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E010 — Pentafluorobenzene geometry optimization records
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
4.0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
hem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E011 — Fluorobenzene GIAO shielding calculation records
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
34.0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E012 — Pentafluorobenzene GIAO shielding calculation records
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
34.0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E013 — Target proton isotropic shielding output
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element
...CONTENT_TRUNCATED...
W_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element
...CONTENT_TRUNCATED...
tt., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E014 — Target fluorine isotropic shielding output
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
m. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E015 — Proton reference shielding and calibration data
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
...CONTENT_TRUNCATED...
390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=TMS_NMR normal=True TMS_NMR/TMS_NMR.out#nmr_shielding@L2018:12 ::
L6: RAW_L2016: 
L7: RAW_L2017: --------------------------------
L8: RAW_L2018: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L2019: --------------------------------
...CONTENT_TRUNCATED...
ional citations
L96: RAW_L2106: 
L97: RAW_L2107:   1. Neese,F.
L98: RAW_L2108:      Approximate second-order SCF convergence for spin unrestricted wavefunctions

### E016 — Fluorine reference shielding and calibration data
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
...CONTENT_TRUNCATED...
90: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=TMS_NMR normal=True TMS_NMR/TMS_NMR.out#nmr_shielding@L2018:12 ::
L6: RAW_L2016: 
L7: RAW_L2017: --------------------------------
L8: RAW_L2018: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L2019: --------------------------------
...CONTENT_TRUNCATED...
onal citations
L96: RAW_L2106: 
L97: RAW_L2107:   1. Neese,F.
L98: RAW_L2108:      Approximate second-order SCF convergence for spin unrestricted wavefunctions

### E017 — Method and condition matching of NMR references
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element
...CONTENT_TRUNCATED...
: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element
...CONTENT_TRUNCATED...
. Lett., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E018 — NMR job termination and shielding sections
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
34.0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
Chem. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E019 — Atom and nucleus assignments for proton and fluorine NMR
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
%
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E020 — Absolute shielding and chemical-shift definitions
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
.0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1753:14 ::
L8: RAW_L1753: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1754: --------------------------------
L10: RAW_L1755: 
L11: RAW_L1756: 
L12: RAW_L1757:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
em. Phys. Lett., 2000 325(1-3)93-98
L95: RAW_L1840:      doi.org/10.1016/s0009-2614(00)00662-x
L96: RAW_L1841: 
L97: RAW_L1842: Timings for individual modules:
L98: RAW_L1843: 

### E021 — Fluorobenzene proton isotropic shielding values
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RA
...CONTENT_TRUNCATED...
min)  34.0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159: ### Experimental vs Calcula
...CONTENT_TRUNCATED...
t is a known limitation of HF for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

### E022 — Pentafluorobenzene proton isotropic shielding values
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: R
...CONTENT_TRUNCATED...
in)  34.0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159: ### Experimental vs Calcul
...CONTENT_TRUNCATED...
is a known limitation of HF for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

### E023 — Fluorobenzene fluorine isotropic shielding values
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11:
...CONTENT_TRUNCATED...
n)  34.0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159: ### Experimental vs Calcu
...CONTENT_TRUNCATED...
is a known limitation of HF for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

### E024 — Pentafluorobenzene fluorine isotropic shielding values
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11:
...CONTENT_TRUNCATED...
)  34.0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159: ### Experimental vs Calc
...CONTENT_TRUNCATED...
s a known limitation of HF for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

### E025 — Reference shielding values and calibration provenance
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303:
...CONTENT_TRUNCATED...
0 %
L97: RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159: ### Experimental v
...CONTENT_TRUNCATED...
own limitation of HF for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

### E026 — Proton chemical shifts and reference-sign conventions
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:8 ::
L2: Source: CFCl3_NMR/CFCl3_NMR.out
L3: Job: CFCl3_NMR; record: common_9a4ec421b5; normal termination: True
L4: Machine-extracted key facts: NMR shielding tensor and
...CONTENT_TRUNCATED...
RAW_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159: ### Exper
...CONTENT_TRUNCATED...
ation of HF for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

### E027 — Fluorine chemical shifts and nuclear-site mapping
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L1
...CONTENT_TRUNCATED...
L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159: ### E
...CONTENT_TRUNCATED...
n of HF for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

### E028 — Fluorination-induced shielding and chemical-shift differences
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L1
...CONTENT_TRUNCATED...
L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159: ### E
...CONTENT_TRUNCATED...
n of HF for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

### E029 — Substituent, ring-current, inductive, and mesomeric interpretation
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: ---------------------------
...CONTENT_TRUNCATED...
roperty calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L15
...CONTENT_TRUNCATED...
for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

### E030 — Shielding, reference, and chemical-shift data provenance
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Elemen
...CONTENT_TRUNCATED...
_L1390: Property calculations            ...        0.371 sec (=   0.006 min)   0.4 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= results/NMR_Chemical_Shift_Report.md:157 ::
L152: └─────────────────────────────────────────────────────────────────┘
L153: ```
L154: 
L155: ---
L156: 
L157: ## Comparison with Literature
L158: 
L159: ### Ex
...CONTENT_TRUNCATED...
on of HF for ¹⁹F NMR. More accurate methods include:
L171: - DFT with hybrid functionals (B3LYP, PBE0)
L172: - Inclusion of electron correlation (MP2, CCSD)
L173: 

## Agent-delivered final report excerpt
No assistant report text was found.
