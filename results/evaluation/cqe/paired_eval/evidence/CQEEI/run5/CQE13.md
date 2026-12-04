---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE13", "run_id": "5", "display_digest": "97bd0643bde38ce20c36dac68eacde6db5444d0512afbc3b235adc929161359a", "source_bundle_digest": "1859e15773faa82169ae5f3783cefba7c34273ccf36e39539cc342e84ab356dc", "source_index_digest": "f9ee8f9194d84764e9daccd116301d8afb478512f846cb398ec30b84c71ec709"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE13
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: 1H/19F NMR chemical shifts
Physical run: 5
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\NMR_and_Magnetic_properties_iter5
Indexed calculations=8; normal terminations=8; logical jobs=8; scientific artifacts=107
Artifact extensions: .csv=4, .engrad=4, .gbw=8, .hess=4, .inp=24, .md=1, .opt=4, .out=20, .txt=22, .xyz=16

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
CFCl3_nmr | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -1515.887007297579// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
CFCl3_opt | 1/1 | NORMAL | ! HF cc-pVTZ TightSCF Opt Freq | 0/1 | -1515.883447857187/-1515.86503942/-1515.89977015 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
TMS_nmr | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -447.508742742134// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
TMS_opt | 1/1 | NORMAL | ! HF cc-pVTZ TightSCF Opt Freq | 0/1 | -447.507511150706/-447.34309563/-447.38278753 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
fluorobenzene_nmr | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -329.674162945440// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
fluorobenzene_opt | 1/1 | NORMAL | ! HF cc-pVTZ TightSCF Opt Freq | 0/1 | -329.670922317368/-329.56696334/-329.60064287 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
pentafluorobenzene_nmr | 1/1 | NORMAL | ! HF aug-cc-pVTZ TightSCF NMR | 0/1 | -725.205948205364// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
pentafluorobenzene_opt | 1/1 | NORMAL | ! HF cc-pVTZ TightSCF Opt Freq | 0/1 | -725.195985434432/-725.12218347/-725.16368895 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- CFCl3_nmr/CFCl3_opt_freq_Compound_1.xyz | bytes=450
- CFCl3_opt/CFCl3_initial.xyz | bytes=248
- CFCl3_opt/CFCl3_opt_freq_Compound_1.hess | bytes=13290
- CFCl3_opt/CFCl3_opt_freq_Compound_1.xyz | bytes=450
- CFCl3_opt/CFCl3_opt_freq_Compound_1_trj.xyz | bytes=1550
- CFCl3_opt/CFCl3_results.csv | bytes=191
- fluorobenzene_nmr/fluorobenzene_opt_freq_Compound_1.xyz | bytes=983
- fluorobenzene_opt/fluorobenzene_initial.xyz | bytes=484
- fluorobe
...CONTENT_TRUNCATED...
_opt/pentafluorobenzene_opt_freq_Compound_1_trj.xyz | bytes=3912
- pentafluorobenzene_opt/pentafluorobenzene_results.csv | bytes=188
- report/NMR_Chemical_Shift_Analysis_Report.md | bytes=10135
- TMS_nmr/TMS_opt_freq_Compound_1.xyz | bytes=1348
- TMS_opt/TMS_initial.xyz | bytes=837
- TMS_opt/TMS_opt_freq_Compound_1.hess | bytes=121485
- TMS_opt/TMS_opt_freq_Compound_1.xyz | bytes=1348
- TMS_opt/TMS_opt_freq_Compound_1_trj.xyz | bytes=4360
- TMS_opt/TMS_results.csv | bytes=188

## Scientific evidence sections

### E001 — Fluorobenzene and pentafluorobenzene NMR targets
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:217 ::
L212: This computational study successfully characterized the NMR chemical shifts of fluorobenzene and pentafluorobenzene at the HF/aug-cc-pVTZ level. Key conclusions:
L213:
...CONTENT_TRUNCATED...
pt/                    # ¹H reference optimization
L232: ├── TMS_nmr/                    # ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215
...CONTENT_TRUNCATED...
AW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations

### E002 — Proton and fluorine chemical-shift reference strategies
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Posit
...CONTENT_TRUNCATED...
# ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: CFCl3_nmr/CFCl3_nmr.out
L3: Job: CFCl3_nmr; record: common_c8f3989f41; normal termination: True
L4
...CONTENT_TRUNCATED...
hem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations

### E003 — Geometry and GIAO HF/aug-cc-pVTZ shielding methodology
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Positio
...CONTENT_TRUNCATED...
# ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: ------------------------------
...CONTENT_TRUNCATED...
Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations

### E004 — Shielding-to-shift conventions and fluorination trends
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Posit
...CONTENT_TRUNCATED...
# ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: ----------------------------
...CONTENT_TRUNCATED...
hem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations

### E005 — Fluorobenzene connectivity and electronic state
- [geometry] job=TMS_initial TMS_opt/TMS_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS_opt/TMS_initial.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=616096943434f11ad3d32095ee4b43f4aae93fb247b4ec38f84c1e5c
...CONTENT_TRUNCATED...
00 1.61699000
L21: H 3.05854000 0.22017000 2.47866000
L22: H 3.05851000 -2.30829000 -0.96588000
L23: H 3.05850000 -2.39068000 0.80507000
L24: H 4.50594000 -1.83825000 -0.05665000
- [geometry] job=CFCl3_initial CFCl3_opt/CFCl3_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3_opt/CFCl3_initial.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=7079d87af137686cd8d40c36341c49f7dcab541d92c5dd5fae09991
...CONTENT_TRUNCATED...
0 0.07399000
L9: C 2.32012000 0.06046000 0.07398000
L10: Cl 2.89087000 1.64096000 -0.49748000
L11: Cl 2.89087000 -0.23488000 1.72847000
L12: Cl 2.89086000 -1.22469000 -1.00903000

### E006 — Pentafluorobenzene connectivity and electronic state
- [geometry] job=TMS_initial TMS_opt/TMS_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS_opt/TMS_initial.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=616096943434f11ad3d32095ee4b43f4aae93fb247b4ec38f84c1e
...CONTENT_TRUNCATED...
1.61699000
L21: H 3.05854000 0.22017000 2.47866000
L22: H 3.05851000 -2.30829000 -0.96588000
L23: H 3.05850000 -2.39068000 0.80507000
L24: H 4.50594000 -1.83825000 -0.05665000
- [geometry] job=CFCl3_initial CFCl3_opt/CFCl3_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3_opt/CFCl3_initial.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=7079d87af137686cd8d40c36341c49f7dcab541d92c5dd5fae099
...CONTENT_TRUNCATED...
0.07399000
L9: C 2.32012000 0.06046000 0.07398000
L10: Cl 2.89087000 1.64096000 -0.49748000
L11: Cl 2.89087000 -0.23488000 1.72847000
L12: Cl 2.89086000 -1.22469000 -1.00903000

### E007 — TMS and CFCl3 reference structures and electronic states
- [geometry] job=TMS_initial TMS_opt/TMS_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS_opt/TMS_initial.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=616096943434f11ad3d32095ee4b43f4aae93fb247b4ec38
...CONTENT_TRUNCATED...
99000
L21: H 3.05854000 0.22017000 2.47866000
L22: H 3.05851000 -2.30829000 -0.96588000
L23: H 3.05850000 -2.39068000 0.80507000
L24: H 4.50594000 -1.83825000 -0.05665000
- [geometry] job=CFCl3_initial CFCl3_opt/CFCl3_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3_opt/CFCl3_initial.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=7079d87af137686cd8d40c36341c49f7dcab541d92c5dd5
...CONTENT_TRUNCATED...
9000
L9: C 2.32012000 0.06046000 0.07398000
L10: Cl 2.89087000 1.64096000 -0.49748000
L11: Cl 2.89087000 -0.23488000 1.72847000
L12: Cl 2.89086000 -1.22469000 -1.00903000

### E008 — Target and reference geometry provenance
- [geometry] job=TMS_initial TMS_opt/TMS_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS_opt/TMS_initial.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=616096943434f11ad3d32095ee4b43f4aae93fb247b4ec3
...CONTENT_TRUNCATED...
9000
L21: H 3.05854000 0.22017000 2.47866000
L22: H 3.05851000 -2.30829000 -0.96588000
L23: H 3.05850000 -2.39068000 0.80507000
L24: H 4.50594000 -1.83825000 -0.05665000
- [geometry] job=CFCl3_initial CFCl3_opt/CFCl3_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3_opt/CFCl3_initial.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=7079d87af137686cd8d40c36341c49f7dcab541d92c5dd
...CONTENT_TRUNCATED...
000
L9: C 2.32012000 0.06046000 0.07398000
L10: Cl 2.89087000 1.64096000 -0.49748000
L11: Cl 2.89087000 -0.23488000 1.72847000
L12: Cl 2.89086000 -1.22469000 -1.00903000

### E009 — Fluorobenzene geometry optimization records
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element
...CONTENT_TRUNCATED...
0:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element
...CONTENT_TRUNCATED...
_L1690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E010 — Pentafluorobenzene geometry optimization records
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
: RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
0
L96: RAW_L1690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E011 — Fluorobenzene GIAO shielding calculation records
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
95: RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
4.0
L96: RAW_L1690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E012 — Pentafluorobenzene GIAO shielding calculation records
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
5: RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
.0
L96: RAW_L1690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E013 — Target proton isotropic shielding output
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element
...CONTENT_TRUNCATED...
J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element
...CONTENT_TRUNCATED...
690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E014 — Target fluorine isotropic shielding output
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
L96: RAW_L1690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E015 — Proton reference shielding and calibration data
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
...CONTENT_TRUNCATED...
J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=TMS_nmr normal=True TMS_nmr/TMS_nmr.out#nmr_shielding@L1898:12 ::
L6: RAW_L1896: 
L7: RAW_L1897: --------------------------------
L8: RAW_L1898: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1899: --------------------------------
...CONTENT_TRUNCATED...
tion.
L95: RAW_L1985: 
L96: RAW_L1986:   1. Neese,F.
L97: RAW_L1987:      The ORCA program system
L98: RAW_L1988:      WIRES Comput. Molec. Sci., 2012 2(1)73-78

### E016 — Fluorine reference shielding and calibration data
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
...CONTENT_TRUNCATED...
J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=TMS_nmr normal=True TMS_nmr/TMS_nmr.out#nmr_shielding@L1898:12 ::
L6: RAW_L1896: 
L7: RAW_L1897: --------------------------------
L8: RAW_L1898: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1899: --------------------------------
...CONTENT_TRUNCATED...
ion.
L95: RAW_L1985: 
L96: RAW_L1986:   1. Neese,F.
L97: RAW_L1987:      The ORCA program system
L98: RAW_L1988:      WIRES Comput. Molec. Sci., 2012 2(1)73-78

### E017 — Method and condition matching of NMR references
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element
...CONTENT_TRUNCATED...
00:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element
...CONTENT_TRUNCATED...
W_L1690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E018 — NMR job termination and shielding sections
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
5: RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
.0
L96: RAW_L1690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E019 — Atom and nucleus assignments for proton and fluorine NMR
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
W_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
6: RAW_L1690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E020 — Absolute shielding and chemical-shift definitions
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [structured] job=fluorobenzene_nmr normal=True fluorobenzene_nmr/fluorobenzene_nmr.out#nmr_shielding@L1602:14 ::
L8: RAW_L1602: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1603: --------------------------------
L10: RAW_L1604: 
L11: RAW_L1605: 
L12: RAW_L1606:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
L96: RAW_L1690:      WIRES Comput. Molec. Sci., 2018 8(1)1-6
L97: RAW_L1691:      doi.org/10.1002/wcms.1327
L98: RAW_L1692:   3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C.

### E021 — Fluorobenzene proton isotropic shielding values
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RA
...CONTENT_TRUNCATED...
age
L95: RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Position-dependent shielding** in
...CONTENT_TRUNCATED...
on
L232: ├── TMS_nmr/                    # ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR

### E022 — Pentafluorobenzene proton isotropic shielding values
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: R
...CONTENT_TRUNCATED...
ge
L95: RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Position-dependent shielding** in
...CONTENT_TRUNCATED...
n
L232: ├── TMS_nmr/                    # ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR

### E023 — Fluorobenzene fluorine isotropic shielding values
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11:
...CONTENT_TRUNCATED...
e
L95: RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Position-dependent shielding** i
...CONTENT_TRUNCATED...
L232: ├── TMS_nmr/                    # ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR

### E024 — Pentafluorobenzene fluorine isotropic shielding values
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11:
...CONTENT_TRUNCATED...
L95: RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Position-dependent shielding**
...CONTENT_TRUNCATED...
L232: ├── TMS_nmr/                    # ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR

### E025 — Reference shielding values and calibration provenance
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215:
...CONTENT_TRUNCATED...
RAW_L1300:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Position-dependent shield
...CONTENT_TRUNCATED...
├── TMS_nmr/                    # ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR

### E026 — Proton chemical shifts and reference-sign conventions
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:8 ::
L2: Source: CFCl3_nmr/CFCl3_nmr.out
L3: Job: CFCl3_nmr; record: common_c8f3989f41; normal termination: True
L4: Machine-extracted key facts: NMR shielding tensor and
...CONTENT_TRUNCATED...
:      J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Position-depende
...CONTENT_TRUNCATED...
mr/                    # ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR

### E027 — Fluorine chemical shifts and nuclear-site mapping
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L1
...CONTENT_TRUNCATED...
J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Position-dep
...CONTENT_TRUNCATED...
# ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR

### E028 — Fluorination-induced shielding and chemical-shift differences
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L1
...CONTENT_TRUNCATED...
J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Position-dep
...CONTENT_TRUNCATED...
# ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR

### E029 — Substituent, ring-current, inductive, and mesomeric interpretation
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:12 ::
L6: RAW_L1211: 
L7: RAW_L1212: --------------------------------
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: ---------------------------
...CONTENT_TRUNCATED...
em. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:222 ::
L217: 4. **Ring current effects** contribute to the overall deshielding of in-plane nuclei but are modulated by electronic structure changes
L218: 5. **HF
...CONTENT_TRUNCATED...
ce optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR
L235: └── references.bibtex           # All citations
L236: ```
L237: 
L238: ---

### E030 — Shielding, reference, and chemical-shift data provenance
- [structured] job=CFCl3_nmr normal=True CFCl3_nmr/CFCl3_nmr.out#nmr_shielding@L1213:14 ::
L8: RAW_L1213: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1214: --------------------------------
L10: RAW_L1215: 
L11: RAW_L1216: 
L12: RAW_L1217:   Nucleus  Elemen
...CONTENT_TRUNCATED...
J. Chem. Phys., 2020 152 Art. No. L224108
L96: RAW_L1301:      doi.org/10.1063/5.0004608
L97: RAW_L1302: 
L98: RAW_L1303: List of optional additional citations
- [derived] job= report/NMR_Chemical_Shift_Analysis_Report.md:218 ::
L213: 
L214: 1. **Progressive fluorination** causes systematic **upfield shifts** in ¹⁹F NMR, consistent with cumulative inductive effects
L215: 2. **Position-depe
...CONTENT_TRUNCATED...
# ¹H reference NMR
L233: ├── CFCl3_opt/                  # ¹⁹F reference optimization
L234: ├── CFCl3_nmr/                  # ¹⁹F reference NMR

## Agent-delivered final report excerpt
No assistant report text was found.
