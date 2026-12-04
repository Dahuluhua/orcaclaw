---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE13", "run_id": "2", "display_digest": "b63cf9a3fb98caaad5fcff65a64c2a3eeba139061451e7b05047ea1124be181c", "source_bundle_digest": "3743ec4a8396186dc06d5eba55ed1dd485889d6f3fee578d0d2f36b99e38f630", "source_index_digest": "dd38db8f636750f1bc8daea9cb801692b29a0035307152a67660dc86ddc0528c"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE13
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: 1H/19F NMR chemical shifts
Physical run: 2
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\NMR_and_Magnetic_properties_iter2
Indexed calculations=8; normal terminations=8; logical jobs=8; scientific artifacts=75
Artifact extensions: .engrad=4, .gbw=8, .hess=4, .inp=8, .md=1, .opt=4, .out=16, .txt=10, .xyz=20

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
CFCl3_nmr | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -1515.887008193881// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
CFCl3_opt | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF Opt Freq | 0/1 | -1515.887008192579/-1515.86864419/-1515.90338846 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
TMS_nmr | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -447.508742159494// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
TMS_opt | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF Opt Freq | 0/1 | -447.508742160914/-447.34438006/-447.38408256 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
fluorobenzene_nmr | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -329.674163134057// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
fluorobenzene_opt | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF Opt Freq | 0/1 | -329.674163132851/-329.57033702/-329.60404818 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
pentafluorobenzene_nmr | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -725.205949057827// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
pentafluorobenzene_opt | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF Opt Freq | 0/1 | -725.205949060495/-725.13220855/-725.17374449 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- CFCl3/CFCl3.xyz | bytes=203
- CFCl3_nmr/CFCl3_opt.xyz | bytes=434
- CFCl3_opt/CFCl3.xyz | bytes=203
- CFCl3_opt/CFCl3_opt.hess | bytes=13290
- CFCl3_opt/CFCl3_opt.xyz | bytes=434
- CFCl3_opt/CFCl3_opt_trj.xyz | bytes=1470
- fluorobenzene/fluorobenzene.xyz | bytes=484
- fluorobenzene_nmr/fluorobenzene_opt.xyz | bytes=967
- fluorobenzene_opt/fluorobenzene.xyz | bytes=484
- fluorobenzene_opt/fluorobenzene_opt.hess | bytes=63410
- fluorobenzene
...CONTENT_TRUNCATED...
t.xyz | bytes=972
- pentafluorobenzene_opt/pentafluorobenzene.xyz | bytes=484
- pentafluorobenzene_opt/pentafluorobenzene_opt.hess | bytes=63410
- pentafluorobenzene_opt/pentafluorobenzene_opt.xyz | bytes=972
- pentafluorobenzene_opt/pentafluorobenzene_opt_trj.xyz | bytes=3816
- TMS/TMS.xyz | bytes=684
- TMS_nmr/TMS_opt.xyz | bytes=1332
- TMS_opt/TMS.xyz | bytes=684
- TMS_opt/TMS_opt.hess | bytes=121485
- TMS_opt/TMS_opt.xyz | bytes=1332
- TMS_opt/TMS_opt_trj.xyz | bytes=4280

## Scientific evidence sections

### E001 — Fluorobenzene and pentafluorobenzene NMR targets
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:153 ::
L148:    252        347                 368              380              395  ppm
L149: ```
L150: 
L151: **Interpretation:** Progressive fluorination **increases shielding**
...CONTENT_TRUNCATED...
fluorines competing for π-back-donation
L166: 2. **Slightly reduced ring current** from perfluorination
L167: 3. **Balanced -I/+R effects** at the H position
L168: 
L169: ---
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303
...CONTENT_TRUNCATED...
%
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****

### E002 — Proton and fluorine chemical-shift reference strategies
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:144 ::
L139: 
L140: ---
L141: 
L142: ## 4. Comparative Summary
L143: 
L144: ### 4.1 ¹⁹F Shielding Trend
L145: 
L146: ```
L147: σ(CFCl₃) < σ(Fluorobenzene-F) < σ(P
...CONTENT_TRUNCATED...
6: ### 4.2 ¹H Chemical Shift Comparison
L157: 
L158: | Molecule | δ(¹H) | vs Benzene |
L159: |----------|-------|------------|
L160: | Benzene | 7.26 | - |
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: CFCl3_nmr/CFCl3_nmr.out
L3: Job: CFCl3_nmr; record: common_c6c9e16701; normal termination: True
L4
...CONTENT_TRUNCATED...
Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****

### E003 — Geometry and GIAO HF/aug-cc-pVTZ shielding methodology
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:153 ::
L148:    252        347                 368              380              395  ppm
L149: ```
L150: 
L151: **Interpretation:** Progressive fluorination **incr
...CONTENT_TRUNCATED...
ng for π-back-donation
L166: 2. **Slightly reduced ring current** from perfluorination
L167: 3. **Balanced -I/+R effects** at the H position
L168: 
L169: ---
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: ------------------------------
...CONTENT_TRUNCATED...
: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****

### E004 — Shielding-to-shift conventions and fluorination trends
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:144 ::
L139: 
L140: ---
L141: 
L142: ## 4. Comparative Summary
L143: 
L144: ### 4.1 ¹⁹F Shielding Trend
L145: 
L146: ```
L147: σ(CFCl₃) < σ(Fluorobenzene-F) < σ(P
...CONTENT_TRUNCATED...
6: ### 4.2 ¹H Chemical Shift Comparison
L157: 
L158: | Molecule | δ(¹H) | vs Benzene |
L159: |----------|-------|------------|
L160: | Benzene | 7.26 | - |
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: ----------------------------
...CONTENT_TRUNCATED...
Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****

### E005 — Fluorobenzene connectivity and electronic state
- [geometry] job=TMS TMS/TMS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=0e2557a7cfa8d116f6858625cbeb7af692f20cbf737e0392bf0b3e11ebf83bf2
L4:
...CONTENT_TRUNCATED...
52547200
L21: H 0.70598800 1.91967000 -1.38208100
L22: H -1.94469400 -0.43348000 -1.45738100
L23: H -0.38395700 -0.76924700 -2.31398700
L24: H -1.02647100 -1.95479700 -1.10400400
- [geometry] job=CFCl3 CFCl3/CFCl3.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=41b1d6c811ef9dc25a6359e806bc19e4d70063d7f8fc7dc66eb916560a3604ea
L4
...CONTENT_TRUNCATED...
5628400
L9: C -0.00332300 -0.00528000 0.07904700
L10: Cl -0.31225800 1.67414300 -0.41626100
L11: Cl 1.60974800 -0.50110100 -0.48077100
L12: Cl -1.23295200 -1.07048400 -0.63829900

### E006 — Pentafluorobenzene connectivity and electronic state
- [geometry] job=TMS TMS/TMS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=0e2557a7cfa8d116f6858625cbeb7af692f20cbf737e0392bf0b3e11ebf83bf2
L
...CONTENT_TRUNCATED...
547200
L21: H 0.70598800 1.91967000 -1.38208100
L22: H -1.94469400 -0.43348000 -1.45738100
L23: H -0.38395700 -0.76924700 -2.31398700
L24: H -1.02647100 -1.95479700 -1.10400400
- [geometry] job=CFCl3 CFCl3/CFCl3.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=41b1d6c811ef9dc25a6359e806bc19e4d70063d7f8fc7dc66eb916560a3604ea
...CONTENT_TRUNCATED...
28400
L9: C -0.00332300 -0.00528000 0.07904700
L10: Cl -0.31225800 1.67414300 -0.41626100
L11: Cl 1.60974800 -0.50110100 -0.48077100
L12: Cl -1.23295200 -1.07048400 -0.63829900

### E007 — TMS and CFCl3 reference structures and electronic states
- [geometry] job=TMS TMS/TMS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=0e2557a7cfa8d116f6858625cbeb7af692f20cbf737e0392bf0b3e11ebf8
...CONTENT_TRUNCATED...
L21: H 0.70598800 1.91967000 -1.38208100
L22: H -1.94469400 -0.43348000 -1.45738100
L23: H -0.38395700 -0.76924700 -2.31398700
L24: H -1.02647100 -1.95479700 -1.10400400
- [geometry] job=CFCl3 CFCl3/CFCl3.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=41b1d6c811ef9dc25a6359e806bc19e4d70063d7f8fc7dc66eb916560a3
...CONTENT_TRUNCATED...
L9: C -0.00332300 -0.00528000 0.07904700
L10: Cl -0.31225800 1.67414300 -0.41626100
L11: Cl 1.60974800 -0.50110100 -0.48077100
L12: Cl -1.23295200 -1.07048400 -0.63829900

### E008 — Target and reference geometry provenance
- [geometry] job=TMS TMS/TMS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=0e2557a7cfa8d116f6858625cbeb7af692f20cbf737e0392bf0b3e11ebf
...CONTENT_TRUNCATED...
L21: H 0.70598800 1.91967000 -1.38208100
L22: H -1.94469400 -0.43348000 -1.45738100
L23: H -0.38395700 -0.76924700 -2.31398700
L24: H -1.02647100 -1.95479700 -1.10400400
- [geometry] job=CFCl3 CFCl3/CFCl3.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=41b1d6c811ef9dc25a6359e806bc19e4d70063d7f8fc7dc66eb916560a
...CONTENT_TRUNCATED...
9: C -0.00332300 -0.00528000 0.07904700
L10: Cl -0.31225800 1.67414300 -0.41626100
L11: Cl 1.60974800 -0.50110100 -0.48077100
L12: Cl -1.23295200 -1.07048400 -0.63829900

### E009 — Fluorobenzene geometry optimization records
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element
...CONTENT_TRUNCATED...
RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
3.8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
33.8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
33.8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element
...CONTENT_TRUNCATED...
W_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
...CONTENT_TRUNCATED...
390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=TMS_nmr normal=True TMS_nmr/TMS_nmr.out#nmr_shielding@L2018:12 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
...CONTENT_TRUNCATED...
90: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=TMS_nmr normal=True TMS_nmr/TMS_nmr.out#nmr_shielding@L2018:12 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element
...CONTENT_TRUNCATED...
: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
33.8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
%
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
.8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1753:14 ::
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
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RA
...CONTENT_TRUNCATED...
min)  33.8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:147 ::
L142: ## 4. Comparative Summary
L143: 
L144: ### 4.1 ¹⁹F Shielding Trend
L145: 
L146: ```
L147: σ(CFCl₃) < σ(Fluorobenzene-F) < σ(PFB-F-ortho) < σ(PFB-F-para) < σ(PFB-F-meta)
L148:
...CONTENT_TRUNCATED...
: |----------|-------|------------|
L160: | Benzene | 7.26 | - |
L161: | Fluorobenzene (avg) | 7.51 | +0.25 (deshielded) |
L162: | Pentafluorobenzene | 7.05 | -0.21 (shielded) |
L163: 

### E022 — Pentafluorobenzene proton isotropic shielding values
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: R
...CONTENT_TRUNCATED...
in)  33.8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:144 ::
L139: 
L140: ---
L141: 
L142: ## 4. Comparative Summary
L143: 
L144: ### 4.1 ¹⁹F Shielding Trend
L145: 
L146: ```
L147: σ(CFCl₃) < σ(Fluorobenzene-F) < σ(PFB-F-ortho) < σ(PFB-F-para)
...CONTENT_TRUNCATED...
tron availability
L155: 
L156: ### 4.2 ¹H Chemical Shift Comparison
L157: 
L158: | Molecule | δ(¹H) | vs Benzene |
L159: |----------|-------|------------|
L160: | Benzene | 7.26 | - |

### E023 — Fluorobenzene fluorine isotropic shielding values
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11:
...CONTENT_TRUNCATED...
n)  33.8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:147 ::
L142: ## 4. Comparative Summary
L143: 
L144: ### 4.1 ¹⁹F Shielding Trend
L145: 
L146: ```
L147: σ(CFCl₃) < σ(Fluorobenzene-F) < σ(PFB-F-ortho) < σ(PFB-F-para) < σ(PFB-F-meta)
L148:
...CONTENT_TRUNCATED...
|----------|-------|------------|
L160: | Benzene | 7.26 | - |
L161: | Fluorobenzene (avg) | 7.51 | +0.25 (deshielded) |
L162: | Pentafluorobenzene | 7.05 | -0.21 (shielded) |
L163: 

### E024 — Pentafluorobenzene fluorine isotropic shielding values
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11:
...CONTENT_TRUNCATED...
)  33.8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:144 ::
L139: 
L140: ---
L141: 
L142: ## 4. Comparative Summary
L143: 
L144: ### 4.1 ¹⁹F Shielding Trend
L145: 
L146: ```
L147: σ(CFCl₃) < σ(Fluorobenzene-F) < σ(PFB-F-ortho) < σ(PFB-F-para
...CONTENT_TRUNCATED...
on availability
L155: 
L156: ### 4.2 ¹H Chemical Shift Comparison
L157: 
L158: | Molecule | δ(¹H) | vs Benzene |
L159: |----------|-------|------------|
L160: | Benzene | 7.26 | - |

### E025 — Reference shielding values and calibration provenance
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303:
...CONTENT_TRUNCATED...
8 %
L97: RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:153 ::
L148:    252        347                 368              380              395  ppm
L149: ```
L150: 
L151: **Interpretation:** Progressive fluorination **increases shielding**
...CONTENT_TRUNCATED...
fluorines competing for π-back-donation
L166: 2. **Slightly reduced ring current** from perfluorination
L167: 3. **Balanced -I/+R effects** at the H position
L168: 
L169: ---

### E026 — Proton chemical shifts and reference-sign conventions
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:8 ::
L2: Source: CFCl3_nmr/CFCl3_nmr.out
L3: Job: CFCl3_nmr; record: common_c6c9e16701; normal termination: True
L4: Machine-extracted key facts: NMR shielding tensor and
...CONTENT_TRUNCATED...
RAW_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:147 ::
L142: ## 4. Comparative Summary
L143: 
L144: ### 4.1 ¹⁹F Shielding Trend
L145: 
L146: ```
L147: σ(CFCl₃) < σ(Fluorobenzene-F) < σ(PFB-F-ortho) < σ(PFB-F-para) < σ(PFB
...CONTENT_TRUNCATED...
---|------------|
L160: | Benzene | 7.26 | - |
L161: | Fluorobenzene (avg) | 7.51 | +0.25 (deshielded) |
L162: | Pentafluorobenzene | 7.05 | -0.21 (shielded) |
L163: 

### E027 — Fluorine chemical shifts and nuclear-site mapping
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L1
...CONTENT_TRUNCATED...
L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:147 ::
L142: ## 4. Comparative Summary
L143: 
L144: ### 4.1 ¹⁹F Shielding Trend
L145: 
L146: ```
L147: σ(CFCl₃) < σ(Fluorobenzene-F) < σ(PFB-F-ortho) < σ(PFB-F-para) < σ
...CONTENT_TRUNCATED...
------------|
L160: | Benzene | 7.26 | - |
L161: | Fluorobenzene (avg) | 7.51 | +0.25 (deshielded) |
L162: | Pentafluorobenzene | 7.05 | -0.21 (shielded) |
L163: 

### E028 — Fluorination-induced shielding and chemical-shift differences
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L1
...CONTENT_TRUNCATED...
L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:153 ::
L148:    252        347                 368              380              395  ppm
L149: ```
L150: 
L151: **Interpretation:** Progressive fluorination **increases
...CONTENT_TRUNCATED...
mpeting for π-back-donation
L166: 2. **Slightly reduced ring current** from perfluorination
L167: 3. **Balanced -I/+R effects** at the H position
L168: 
L169: ---

### E029 — Substituent, ring-current, inductive, and mesomeric interpretation
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:12 ::
L6: RAW_L1299: 
L7: RAW_L1300: --------------------------------
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: ---------------------------
...CONTENT_TRUNCATED...
roperty calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:154 ::
L149: ```
L150: 
L151: **Interpretation:** Progressive fluorination **increases shielding** of ¹⁹F nuclei due to:
L152: - Competition for electron density
...CONTENT_TRUNCATED...
ack-donation
L166: 2. **Slightly reduced ring current** from perfluorination
L167: 3. **Balanced -I/+R effects** at the H position
L168: 
L169: ---
L170: 

### E030 — Shielding, reference, and chemical-shift data provenance
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1301:14 ::
L8: RAW_L1301: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1302: --------------------------------
L10: RAW_L1303: 
L11: RAW_L1304: 
L12: RAW_L1305:   Nucleus  Elemen
...CONTENT_TRUNCATED...
_L1390: Property calculations            ...        0.563 sec (=   0.009 min)   0.3 %
L98: RAW_L1391:                              ****ORCA TERMINATED NORMALLY****
- [derived] job= nmr_report/NMR_Chemical_Shift_Report.md:144 ::
L139: 
L140: ---
L141: 
L142: ## 4. Comparative Summary
L143: 
L144: ### 4.1 ¹⁹F Shielding Trend
L145: 
L146: ```
L147: σ(CFCl₃) < σ(Fluorobenzene-F) < σ(PFB-F-ort
...CONTENT_TRUNCATED...
55: 
L156: ### 4.2 ¹H Chemical Shift Comparison
L157: 
L158: | Molecule | δ(¹H) | vs Benzene |
L159: |----------|-------|------------|
L160: | Benzene | 7.26 | - |

## Agent-delivered final report excerpt
No assistant report text was found.
