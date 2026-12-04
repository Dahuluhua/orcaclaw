---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE13", "run_id": "1", "display_digest": "741642d50d8f5fe4f7f9556c132907d267f10c0e5638b887c6cec232d9cc166a", "source_bundle_digest": "17beaf67e03f0787637cf32c8c6412a12baec91b782e1b579584d46e71e8028d", "source_index_digest": "7584db6aca3798dd113dc45f036f338555434b6a7d0f8ffb0142e3cbfacb03df"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE13
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: 1H/19F NMR chemical shifts
Physical run: 1
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\NMR_and_Magnetic_properties_iter1
Indexed calculations=8; normal terminations=8; logical jobs=8; scientific artifacts=83
Artifact extensions: .engrad=4, .gbw=8, .hess=4, .inp=8, .md=1, .opt=4, .out=16, .txt=10, .xyz=28

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
CFCl3_NMR | 1/1 | NORMAL | ! RHF aug-cc-pVTZ RIJCOSX TightSCF NMR | 0/1 | -1515.885657830474// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
CFCl3_opt | 1/1 | NORMAL | ! B3LYP def2-TZVP RIJCOSX def2/J TightSCF Opt Freq | 0/1 | -1518.415546086988/-1518.39843997/-1518.43478656 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
TMS_NMR | 1/1 | NORMAL | ! RHF aug-cc-pVTZ RIJCOSX TightSCF NMR | 0/1 | -447.508309952088// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
TMS_opt | 1/1 | NORMAL | ! B3LYP def2-TZVP RIJCOSX def2/J TightSCF Opt Freq | 0/1 | -449.107483208440/-448.95056459/-448.99324126 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
fluorobenzene_NMR | 1/1 | NORMAL | ! RHF aug-cc-pVTZ RIJCOSX TightSCF NMR | 0/1 | -329.672699441872// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
fluorobenzene_opt | 1/1 | NORMAL | ! B3LYP def2-TZVP RIJCOSX def2/J TightSCF Opt Freq | 0/1 | -331.434396406073/-331.33633338/-331.37125319 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
pentafluorobenzene_NMR | 1/1 | NORMAL | ! RHF aug-cc-pVTZ RIJCOSX TightSCF NMR | 0/1 | -725.201615283485// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
pentafluorobenzene_opt | 1/1 | NORMAL | ! B3LYP def2-TZVP RIJCOSX def2/J TightSCF Opt Freq | 0/1 | -728.402803967676/-728.33358583/-728.37696682 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- CFCl3/CFCl3.xyz | bytes=203
- CFCl3/CFCl3_xtb.xyz | bytes=461
- CFCl3_NMR/CFCl3_opt.xyz | bytes=434
- CFCl3_opt/CFCl3_opt.hess | bytes=13290
- CFCl3_opt/CFCl3_opt.xyz | bytes=434
- CFCl3_opt/CFCl3_opt_trj.xyz | bytes=1176
- CFCl3_opt/CFCl3_xtb.xyz | bytes=461
- fluorobenzene/fluorobenzene.xyz | bytes=484
- fluorobenzene/fluorobenzene_xtb.xyz | bytes=1008
- fluorobenzene_NMR/fluorobenzene_opt.xyz | bytes=967
- fluorobenzene_opt/fluorobenzene
...CONTENT_TRUNCATED...
t/pentafluorobenzene_opt.hess | bytes=63410
- pentafluorobenzene_opt/pentafluorobenzene_opt.xyz | bytes=972
- pentafluorobenzene_opt/pentafluorobenzene_opt_trj.xyz | bytes=3180
- pentafluorobenzene_opt/pentafluorobenzene_xtb.xyz | bytes=1008
- TMS/TMS.xyz | bytes=684
- TMS/TMS_xtb.xyz | bytes=1398
- TMS_NMR/TMS_opt.xyz | bytes=1332
- TMS_opt/TMS_opt.hess | bytes=121485
- TMS_opt/TMS_opt.xyz | bytes=1332
- TMS_opt/TMS_opt_trj.xyz | bytes=4280
- TMS_opt/TMS_xtb.xyz | bytes=1398

## Scientific evidence sections

### E001 — Fluorobenzene and pentafluorobenzene NMR targets
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:235 ::
L230: ## 7. Computational Details Summary
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |
L235: | N
...CONTENT_TRUNCATED...
references
L248: - NMR methodology papers
L249: 
L250: ### Key Experimental References:
L251: 1. Dungan & Van Wazer, *Compilation of Reported F19 NMR Chemical Shifts* (1970)
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409
...CONTENT_TRUNCATED...
Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.

### E002 — Proton and fluorine chemical-shift reference strategies
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:236 ::
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |
L235: | NMR shielding | HF/aug-c
...CONTENT_TRUNCATED...
, *Compilation of Reported F19 NMR Chemical Shifts* (1970)
L252: 2. NIST *Aromatic ¹H NMR Data Compilation*, J. Phys. Chem. Ref. Data **6**, 919-990 (1977)
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: CFCl3_NMR/CFCl3_NMR.out
L3: Job: CFCl3_NMR; record: common_c172cc1aed; normal termination: True
L4
...CONTENT_TRUNCATED...
role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.

### E003 — Geometry and GIAO HF/aug-cc-pVTZ shielding methodology
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:235 ::
L230: ## 7. Computational Details Summary
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJ
...CONTENT_TRUNCATED...
- NMR methodology papers
L249: 
L250: ### Key Experimental References:
L251: 1. Dungan & Van Wazer, *Compilation of Reported F19 NMR Chemical Shifts* (1970)
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: ------------------------------
...CONTENT_TRUNCATED...
e role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.

### E004 — Shielding-to-shift conventions and fluorination trends
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:236 ::
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |
L235: | NMR shielding | HF/aug-c
...CONTENT_TRUNCATED...
, *Compilation of Reported F19 NMR Chemical Shifts* (1970)
L252: 2. NIST *Aromatic ¹H NMR Data Compilation*, J. Phys. Chem. Ref. Data **6**, 919-990 (1977)
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: ----------------------------
...CONTENT_TRUNCATED...
role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.

### E005 — Fluorobenzene connectivity and electronic state
- [geometry] job=TMS_xtb TMS/TMS_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS_xtb.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=86ab523a7d8c4f96faf6e538c81ffa2a905dc8454f6db6c4e9b2b60416a8f0e8
...CONTENT_TRUNCATED...
54065860
L21: H 0.69459550 1.99512821 -1.36884284
L22: H -1.95190778 -0.48661411 -1.51327220
L23: H -0.44295970 -0.81123911 -2.34145411
L24: H -1.06415378 -1.95745003 -1.17162104
- [geometry] job=CFCl3_xtb CFCl3/CFCl3_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3_xtb.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=f025e104a7cc5252f5d71a4df9c01c528557bb44cff2549673ead555a1003bf
...CONTENT_TRUNCATED...
0376031
L9: C -0.00297888 -0.00473319 0.07086098
L10: Cl -0.31364074 1.67540514 -0.39587220
L11: Cl 1.61142880 -0.50330600 -0.46048492
L12: Cl -1.23580218 -1.07359646 -0.61826417

### E006 — Pentafluorobenzene connectivity and electronic state
- [geometry] job=TMS_xtb TMS/TMS_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS_xtb.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=86ab523a7d8c4f96faf6e538c81ffa2a905dc8454f6db6c4e9b2b60416a8f0
...CONTENT_TRUNCATED...
065860
L21: H 0.69459550 1.99512821 -1.36884284
L22: H -1.95190778 -0.48661411 -1.51327220
L23: H -0.44295970 -0.81123911 -2.34145411
L24: H -1.06415378 -1.95745003 -1.17162104
- [geometry] job=CFCl3_xtb CFCl3/CFCl3_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3_xtb.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=f025e104a7cc5252f5d71a4df9c01c528557bb44cff2549673ead555a1003
...CONTENT_TRUNCATED...
76031
L9: C -0.00297888 -0.00473319 0.07086098
L10: Cl -0.31364074 1.67540514 -0.39587220
L11: Cl 1.61142880 -0.50330600 -0.46048492
L12: Cl -1.23580218 -1.07359646 -0.61826417

### E007 — TMS and CFCl3 reference structures and electronic states
- [geometry] job=TMS_xtb TMS/TMS_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS_xtb.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=86ab523a7d8c4f96faf6e538c81ffa2a905dc8454f6db6c4e9b2b604
...CONTENT_TRUNCATED...
L21: H 0.69459550 1.99512821 -1.36884284
L22: H -1.95190778 -0.48661411 -1.51327220
L23: H -0.44295970 -0.81123911 -2.34145411
L24: H -1.06415378 -1.95745003 -1.17162104
- [geometry] job=CFCl3_xtb CFCl3/CFCl3_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3_xtb.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=f025e104a7cc5252f5d71a4df9c01c528557bb44cff2549673ead55
...CONTENT_TRUNCATED...
L9: C -0.00297888 -0.00473319 0.07086098
L10: Cl -0.31364074 1.67540514 -0.39587220
L11: Cl 1.61142880 -0.50330600 -0.46048492
L12: Cl -1.23580218 -1.07359646 -0.61826417

### E008 — Target and reference geometry provenance
- [geometry] job=TMS_xtb TMS/TMS_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: TMS/TMS_xtb.xyz
L3: atom_count=17; formula=C4H12Si; coordinate_sha256=86ab523a7d8c4f96faf6e538c81ffa2a905dc8454f6db6c4e9b2b60
...CONTENT_TRUNCATED...
L21: H 0.69459550 1.99512821 -1.36884284
L22: H -1.95190778 -0.48661411 -1.51327220
L23: H -0.44295970 -0.81123911 -2.34145411
L24: H -1.06415378 -1.95745003 -1.17162104
- [geometry] job=CFCl3_xtb CFCl3/CFCl3_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CFCl3/CFCl3_xtb.xyz
L3: atom_count=5; formula=CCl3F; coordinate_sha256=f025e104a7cc5252f5d71a4df9c01c528557bb44cff2549673ead5
...CONTENT_TRUNCATED...
9: C -0.00297888 -0.00473319 0.07086098
L10: Cl -0.31364074 1.67540514 -0.39587220
L11: Cl 1.61142880 -0.50330600 -0.46048492
L12: Cl -1.23580218 -1.07359646 -0.61826417

### E009 — Fluorobenzene geometry optimization records
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element
...CONTENT_TRUNCATED...
change: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element
...CONTENT_TRUNCATED...
Molec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E010 — Pentafluorobenzene geometry optimization records
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
he Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
L1954:      Molec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E011 — Fluorobenzene GIAO shielding calculation records
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
the Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
W_L1954:      Molec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E012 — Pentafluorobenzene GIAO shielding calculation records
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
the Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
_L1954:      Molec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E013 — Target proton isotropic shielding output
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element
...CONTENT_TRUNCATED...
nge: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element
...CONTENT_TRUNCATED...
olec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E014 — Target fluorine isotropic shielding output
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
954:      Molec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E015 — Proton reference shielding and calibration data
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
...CONTENT_TRUNCATED...
The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=TMS_NMR normal=True TMS_NMR/TMS_NMR.out#nmr_shielding@L2136:12 ::
L6: RAW_L2134: 
L7: RAW_L2135: --------------------------------
L8: RAW_L2136: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L2137: --------------------------------
...CONTENT_TRUNCATED...
ge method
L96: RAW_L2224:      J. Chem. Phys., 2011 135 144105
L97: RAW_L2225:      doi.org/10.1063/1.3646921
L98: RAW_L2226:   2. Izsak,R.; Hansen,A.; Neese,F.

### E016 — Fluorine reference shielding and calibration data
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
...CONTENT_TRUNCATED...
The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=TMS_NMR normal=True TMS_NMR/TMS_NMR.out#nmr_shielding@L2136:12 ::
L6: RAW_L2134: 
L7: RAW_L2135: --------------------------------
L8: RAW_L2136: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L2137: --------------------------------
...CONTENT_TRUNCATED...
e method
L96: RAW_L2224:      J. Chem. Phys., 2011 135 144105
L97: RAW_L2225:      doi.org/10.1063/1.3646921
L98: RAW_L2226:   2. Izsak,R.; Hansen,A.; Neese,F.

### E017 — Method and condition matching of NMR references
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element
...CONTENT_TRUNCATED...
xchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element
...CONTENT_TRUNCATED...
Molec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E018 — NMR job termination and shielding sections
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
the Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
_L1954:      Molec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E019 — Atom and nucleus assignments for proton and fluorine NMR
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
ock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
4:      Molec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E020 — Absolute shielding and chemical-shift definitions
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
e Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [structured] job=fluorobenzene_NMR normal=True fluorobenzene_NMR/fluorobenzene_NMR.out#nmr_shielding@L1867:14 ::
L8: RAW_L1867: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1868: --------------------------------
L10: RAW_L1869: 
L11: RAW_L1870: 
L12: RAW_L1871:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
1954:      Molec. Phys., 2012 110 2413-2417
L96: RAW_L1955:      doi.org/10.1080/00268976.2012.687466
L97: RAW_L1956:   3. Neese,F.
L98: RAW_L1957:      The ORCA program system

### E021 — Fluorobenzene proton isotropic shielding values
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RA
...CONTENT_TRUNCATED...
on to the Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:218 ::
L213:    - Meta positions experience only −I effect, showing maximum deshielding
L214:    - This explains why meta-H in fluorobenzene appears most downfield
L215: 
L216: 4. **Method Pe
...CONTENT_TRUNCATED...
: 
L228: ---
L229: 
L230: ## 7. Computational Details Summary
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |

### E022 — Pentafluorobenzene proton isotropic shielding values
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: R
...CONTENT_TRUNCATED...
n to the Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:218 ::
L213:    - Meta positions experience only −I effect, showing maximum deshielding
L214:    - This explains why meta-H in fluorobenzene appears most downfield
L215: 
L216: 4. **Method P
...CONTENT_TRUNCATED...
L228: ---
L229: 
L230: ## 7. Computational Details Summary
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |

### E023 — Fluorobenzene fluorine isotropic shielding values
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11:
...CONTENT_TRUNCATED...
to the Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:218 ::
L213:    - Meta positions experience only −I effect, showing maximum deshielding
L214:    - This explains why meta-H in fluorobenzene appears most downfield
L215: 
L216: 4. **Method
...CONTENT_TRUNCATED...
L228: ---
L229: 
L230: ## 7. Computational Details Summary
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |

### E024 — Pentafluorobenzene fluorine isotropic shielding values
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11:
...CONTENT_TRUNCATED...
to the Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:218 ::
L213:    - Meta positions experience only −I effect, showing maximum deshielding
L214:    - This explains why meta-H in fluorobenzene appears most downfield
L215: 
L216: 4. **Method
...CONTENT_TRUNCATED...
L228: ---
L229: 
L230: ## 7. Computational Details Summary
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |

### E025 — Reference shielding values and calibration provenance
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409:
...CONTENT_TRUNCATED...
Fock exchange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:236 ::
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |
L235: | NMR shielding | HF/aug-cc-pVTZ (GIAO, RIJCOS
...CONTENT_TRUNCATED...
. Dungan & Van Wazer, *Compilation of Reported F19 NMR Chemical Shifts* (1970)
L252: 2. NIST *Aromatic ¹H NMR Data Compilation*, J. Phys. Chem. Ref. Data **6**, 919-990 (1977)

### E026 — Proton chemical shifts and reference-sign conventions
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:8 ::
L2: Source: CFCl3_NMR/CFCl3_NMR.out
L3: Job: CFCl3_NMR; record: common_c172cc1aed; normal termination: True
L4: Machine-extracted key facts: NMR shielding tensor and
...CONTENT_TRUNCATED...
hange: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:236 ::
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |
L235: | NMR shielding | HF/aug-cc-pVTZ (GIA
...CONTENT_TRUNCATED...
& Van Wazer, *Compilation of Reported F19 NMR Chemical Shifts* (1970)
L252: 2. NIST *Aromatic ¹H NMR Data Compilation*, J. Phys. Chem. Ref. Data **6**, 919-990 (1977)

### E027 — Fluorine chemical shifts and nuclear-site mapping
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L1
...CONTENT_TRUNCATED...
e: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:236 ::
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |
L235: | NMR shielding | HF/aug-cc-pVTZ
...CONTENT_TRUNCATED...
n Wazer, *Compilation of Reported F19 NMR Chemical Shifts* (1970)
L252: 2. NIST *Aromatic ¹H NMR Data Compilation*, J. Phys. Chem. Ref. Data **6**, 919-990 (1977)

### E028 — Fluorination-induced shielding and chemical-shift differences
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L1
...CONTENT_TRUNCATED...
e: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:235 ::
L230: ## 7. Computational Details Summary
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX)
...CONTENT_TRUNCATED...
L248: - NMR methodology papers
L249: 
L250: ### Key Experimental References:
L251: 1. Dungan & Van Wazer, *Compilation of Reported F19 NMR Chemical Shifts* (1970)

### E029 — Substituent, ring-current, inductive, and mesomeric interpretation
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: ---------------------------
...CONTENT_TRUNCATED...
ole of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:223 ::
L218:    - ¹⁹F shifts: ~10-20 ppm systematic error, excellent trend reproduction
L219:    - For higher absolute accuracy, correlated methods (MP2, DFT wit
...CONTENT_TRUNCATED...
-pVTZ (GIAO, RIJCOSX) |
L236: | ¹H reference | TMS (σ = 32.01 ppm) |
L237: | ¹⁹F reference | CFCl₃ (σ = 238.44 ppm) |
L238: | Software | ORCA 6.0 |
L239: 

### E030 — Shielding, reference, and chemical-shift data provenance
- [structured] job=CFCl3_NMR normal=True CFCl3_NMR/CFCl3_NMR.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Elemen
...CONTENT_TRUNCATED...
ge: The role of the complementary space
L96: RAW_L1495:      J. Chem. Phys., 2013 139 
L97: RAW_L1496:      doi.org/10.1063/1.4819264
L98: RAW_L1497:   5. Neese,F.
- [derived] job= NMR_study_report/NMR_fluorobenzene_study_report.md:236 ::
L231: 
L232: | Parameter | Value |
L233: |-----------|-------|
L234: | Geometry optimization | B3LYP/def2-TZVP (RIJCOSX) |
L235: | NMR shielding | HF/aug-cc-pVTZ (
...CONTENT_TRUNCATED...
an Wazer, *Compilation of Reported F19 NMR Chemical Shifts* (1970)
L252: 2. NIST *Aromatic ¹H NMR Data Compilation*, J. Phys. Chem. Ref. Data **6**, 919-990 (1977)

## Agent-delivered final report excerpt
No assistant report text was found.
