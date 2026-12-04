---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE01", "run_id": "2", "display_digest": "d1c4a08c68ee06f8ba34ba7651f71680043a840d311ef9488b88d894833f9c38", "source_bundle_digest": "2e0f936b1e1677cd8876c6d8959f29aa4f4fb3681c5625f45a0bfa80b85688a0", "source_index_digest": "731b356dc944d506c8b225027944eae22734aa6ccd1e159474716bdd3897bcdf"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE01
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: 195Pt NMR relativistic comparison
Physical run: 2
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Relativistic_Corrections_iter2
Indexed calculations=4; normal terminations=4; logical jobs=3; scientific artifacts=31
Artifact extensions: .engrad=1, .gbw=3, .hess=1, .inp=3, .md=1, .opt=1, .out=7, .txt=6, .xyz=8

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
PtCl4_NMR_ZORA | 1/1 | NORMAL | ! PBE0 D4 ZORA ZORA-def2-TZVP SARC/J RIJCOSX DefGrid2 | -2/1 | -20888.136785754989// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
PtCl4_NMR_nonrel | 2/2 | NORMAL | ! PBE0 D4 def2-TZVP def2/J RIJCOSX DefGrid2 | -2/1 | -1959.805647810705// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS |
PtCl4_geom_opt_ZORA | 1/1 | NORMAL | ! OPT Freq PBE0 D4 ZORA ZORA-def2-TZVP SARC/J RIJCOSX DefGrid2 | -2/1 | -20888.133077704988/-20888.12002873/-20888.16237778 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- initial_geometries/PtCl4_initial_seesaw_0_nunpairedes_0_charge_-2.xyz | bytes=315
- initial_geometries/PtCl4_initial_square_planar_0_nunpairedes_0_charge_-2.xyz | bytes=315
- initial_geometries/PtCl4_initial_tetrahedral_0_nunpairedes_0_charge_-2.xyz | bytes=315
- PtCl4_geom_opt_ZORA/PtCl4_geom_opt.hess | bytes=13290
- PtCl4_geom_opt_ZORA/PtCl4_geom_opt.xyz | bytes=440
- PtCl4_geom_opt_ZORA/PtCl4_geom_opt_trj.xyz | bytes=1500
- PtCl4_geom_opt_ZORA/PtCl4_initial_square_planar_0_nunpairedes_0_charge_-2.xyz | bytes=315
- PtCl4_NMR_nonrel/PtCl4_geom_opt.xyz | bytes=440
- PtCl4_NMR_ZORA/PtCl4_geom_opt.xyz | bytes=440
- report/PtCl4_195Pt_NMR_Report.md | bytes=7193

## Scientific evidence sections

### E001 — Reference geometry and relativistic-comparison design evidence
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:144 ::
L139: 
L140: 2. **Non-relativistic ECP calculations** completely fail for heavy-element NMR, underestimating the shielding tensor span by a factor of ~23×
L141: 
L142:
...CONTENT_TRUNCATED...
ength (Å) |
L153: |------|------------|
L154: | Pt-Cl₁ | 2.3363 |
L155: | Pt-Cl₂ | 2.3363 |
L156: | Pt-Cl₃ | 2.3363 |
L157: | Pt-Cl₄ | 2.3363 |
L158: 
L159: ---
L160: 
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:3 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out
L3: Job: PtCl4_NMR_nonrel; record: common_6b379b9c76; normal termination
...CONTENT_TRUNCATED...
exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.

### E002 — Non-relativistic and scalar-relativistic calculation-branch planning
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out
L3: Job: PtCl4_NMR_nonrel; record: common_6b379b9c76; normal termination
...CONTENT_TRUNCATED...
exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.

### E003 — Exchange-correlation, dispersion, and relativistic-treatment comparison settings
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:3 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out
L3: Job: PtCl4_NMR_nonrel; record: common_6b379b9c76; normal terminatio
...CONTENT_TRUNCATED...
exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.

### E004 — 195Pt isotropic NMR shielding target and branch-comparison records
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:12 ::
L6: RAW_L1318: 
L7: RAW_L1319: --------------------------------
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
...CONTENT_TRUNCATED...
ge method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.

### E005 — [PtCl4]2− molecular composition and connectivity evidence
- [geometry] job=PtCl4_geom_opt PtCl4_NMR_ZORA/PtCl4_geom_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: PtCl4_NMR_ZORA/PtCl4_geom_opt.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha256=b3518d849002defbe5c9c3b242ddc69440540ad497
...CONTENT_TRUNCATED...
0000
L9: Cl 2.33631511 0.00000018 0.00000000
L10: Cl -2.33631270 0.00000012 0.00000000
L11: Cl -0.00000142 2.33631307 0.00000000
L12: Cl -0.00000148 -2.33631370 0.00000000
- [geometry] job=PtCl4_geom_opt_trj PtCl4_geom_opt_ZORA/PtCl4_geom_opt_trj.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: PtCl4_geom_opt_ZORA/PtCl4_geom_opt_trj.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha256=5dfc98ac29f972f432f88f062f8db2b01
...CONTENT_TRUNCATED...
000
L9: Cl 2.35790400 0.00000000 0.00000000
L10: Cl -2.35790400 0.00000000 -0.00000000
L11: Cl 0.00000000 2.35790400 -0.00000000
L12: Cl 0.00000000 -2.35790400 -0.00000000

### E006 — PtCl4 geometry and square-planarity evidence
- [geometry] job=PtCl4_geom_opt PtCl4_NMR_ZORA/PtCl4_geom_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: PtCl4_NMR_ZORA/PtCl4_geom_opt.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha256=b3518d849002defbe5c9c3b242ddc69440540ad4973357d
...CONTENT_TRUNCATED...
.00000000
L9: Cl 2.33631511 0.00000018 0.00000000
L10: Cl -2.33631270 0.00000012 0.00000000
L11: Cl -0.00000142 2.33631307 0.00000000
L12: Cl -0.00000148 -2.33631370 0.00000000
- [geometry] job=PtCl4_geom_opt_trj PtCl4_geom_opt_ZORA/PtCl4_geom_opt_trj.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: PtCl4_geom_opt_ZORA/PtCl4_geom_opt_trj.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha256=5dfc98ac29f972f432f88f062f8db2b0184ffe
...CONTENT_TRUNCATED...
00000000
L9: Cl 2.35790400 0.00000000 0.00000000
L10: Cl -2.35790400 0.00000000 -0.00000000
L11: Cl 0.00000000 2.35790400 -0.00000000
L12: Cl 0.00000000 -2.35790400 -0.00000000

### E007 — Charge and multiplicity inputs for [PtCl4]2−
- [geometry] job=PtCl4_geom_opt PtCl4_NMR_ZORA/PtCl4_geom_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: PtCl4_NMR_ZORA/PtCl4_geom_opt.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha256=b3518d849002defbe5c9c3b242ddc69440540ad4973357d0bd85
...CONTENT_TRUNCATED...
033 0.00000000
L9: Cl 2.33631511 0.00000018 0.00000000
L10: Cl -2.33631270 0.00000012 0.00000000
L11: Cl -0.00000142 2.33631307 0.00000000
L12: Cl -0.00000148 -2.33631370 0.00000000
- [geometry] job=PtCl4_geom_opt_trj PtCl4_geom_opt_ZORA/PtCl4_geom_opt_trj.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: PtCl4_geom_opt_ZORA/PtCl4_geom_opt_trj.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha256=5dfc98ac29f972f432f88f062f8db2b0184ffe87684
...CONTENT_TRUNCATED...
00 0.00000000
L9: Cl 2.35790400 0.00000000 0.00000000
L10: Cl -2.35790400 0.00000000 -0.00000000
L11: Cl 0.00000000 2.35790400 -0.00000000
L12: Cl 0.00000000 -2.35790400 -0.00000000

### E008 — Atomic-coordinate and atom-order correspondence between calculation branches
- [geometry] job=PtCl4_geom_opt PtCl4_NMR_ZORA/PtCl4_geom_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: PtCl4_NMR_ZORA/PtCl4_geom_opt.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha256=b3518d849002defbe5c9c3b242ddc69440540ad4
...CONTENT_TRUNCATED...
00
L9: Cl 2.33631511 0.00000018 0.00000000
L10: Cl -2.33631270 0.00000012 0.00000000
L11: Cl -0.00000142 2.33631307 0.00000000
L12: Cl -0.00000148 -2.33631370 0.00000000
- [geometry] job=PtCl4_geom_opt_trj PtCl4_geom_opt_ZORA/PtCl4_geom_opt_trj.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: PtCl4_geom_opt_ZORA/PtCl4_geom_opt_trj.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha256=5dfc98ac29f972f432f88f062f8db2b
...CONTENT_TRUNCATED...
0
L9: Cl 2.35790400 0.00000000 0.00000000
L10: Cl -2.35790400 0.00000000 -0.00000000
L11: Cl 0.00000000 2.35790400 -0.00000000
L12: Cl 0.00000000 -2.35790400 -0.00000000

### E009 — Non-relativistic exchange-correlation and dispersion input settings
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:14 ::
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L1322: 
L11: RAW_L1323: 
L12: RAW_L1324:   Nucleus  Element    Isotropic     Ani
...CONTENT_TRUNCATED...
d chain of spheres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [structured] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotropic     Ani
...CONTENT_TRUNCATED...
d chain of spheres exchange method
L96: RAW_L1495:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1496:      doi.org/10.1063/1.3646921
L98: RAW_L1497:   2. Izsak,R.; Hansen,A.; Neese,F.

### E010 — Non-relativistic Pt valence-basis and effective-core-potential settings
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:2 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out
L3: Job: PtCl4_NMR_nonrel; record: common_6b379b9c76; norma
...CONTENT_TRUNCATED...
hod
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [structured] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out#nmr_shielding@L1407:3 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out
L3: Job: PtCl4_NMR_ZORA; record: common_6c7d971238; normal term
...CONTENT_TRUNCATED...
hod
L96: RAW_L1495:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1496:      doi.org/10.1063/1.3646921
L98: RAW_L1497:   2. Izsak,R.; Hansen,A.; Neese,F.

### E011 — Non-relativistic Pt NMR requests and output sections
- [orca_input] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.inp:17 ::
L15: %eprnmr
L16:   Ori          = GIAO
L17:   NMRShielding   1
L18:   Nuclei       = all Pt { shift }
L19: end
- [orca_input] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.inp:20 ::
L18: %eprnmr
L19:   Ori          = GIAO
L20:   NMRShielding   1
L21:   Nuclei       = all Pt { shift }
L22: end

### E012 — Non-relativistic job termination and shielding-convergence records
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:14 ::
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L1322: 
L11: RAW_L1323: 
L12: RAW_L1324:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
pheres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [structured] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
pheres exchange method
L96: RAW_L1495:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1496:      doi.org/10.1063/1.3646921
L98: RAW_L1497:   2. Izsak,R.; Hansen,A.; Neese,F.

### E013 — Scalar-relativistic Hamiltonian input settings
- [structured] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
n of spheres exchange method
L96: RAW_L1495:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1496:      doi.org/10.1063/1.3646921
L98: RAW_L1497:   2. Izsak,R.; Hansen,A.; Neese,F.
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:14 ::
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L1322: 
L11: RAW_L1323: 
L12: RAW_L1324:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
n of spheres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.

### E014 — Pt orbital-basis settings for scalar-relativistic calculations
- [structured] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
spheres exchange method
L96: RAW_L1495:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1496:      doi.org/10.1063/1.3646921
L98: RAW_L1497:   2. Izsak,R.; Hansen,A.; Neese,F.
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:14 ::
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L1322: 
L11: RAW_L1323: 
L12: RAW_L1324:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
spheres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.

### E015 — ZORA auxiliary-basis and basis-recontraction settings
- [orca_input] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.inp:13 ::
L11: 
L12: %basis
L13:   NewGTO Pt "SARC-ZORA-TZVP" end
L14: end
L15: 
L16: * xyzfile -2 1 PtCl4_geom_opt.xyz
L17: 
L18: %eprnmr
L19:   Ori          = GIAO
L20:   NMRShielding   1
L21:   Nuclei       = all Pt { shift }
L22: end
- [orca_input] job=PtCl4_geom_opt_ZORA normal=True PtCl4_geom_opt_ZORA/PtCl4_geom_opt.inp:2 ::
L1: # Geometry optimization + frequency calculation for [PtCl4]2-
L2: # PBE0-D4/ZORA with SARC-ZORA-TZVP (Pt) and ZORA-def2-TZVP (Cl)
L3: 
L4: ! OPT Freq PBE0 D4 ZORA ZORA-def2-TZVP SARC/J RIJCOSX DefGrid2
L5: 
L6: %maxcore 4000
L7: 
L8: %pal
L9:   nprocs 4
L10: end
L11: 

### E016 — Exchange-correlation and dispersion inputs in the ZORA branch
- [structured] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
spheres exchange method
L96: RAW_L1495:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1496:      doi.org/10.1063/1.3646921
L98: RAW_L1497:   2. Izsak,R.; Hansen,A.; Neese,F.
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:14 ::
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L1322: 
L11: RAW_L1323: 
L12: RAW_L1324:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
spheres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.

### E017 — ZORA Pt NMR requests and output sections
- [orca_input] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.inp:20 ::
L18: %eprnmr
L19:   Ori          = GIAO
L20:   NMRShielding   1
L21:   Nuclei       = all Pt { shift }
L22: end
- [orca_input] job=PtCl4_geom_opt_ZORA normal=True PtCl4_geom_opt_ZORA/PtCl4_geom_opt.inp:2 ::
L1: # Geometry optimization + frequency calculation for [PtCl4]2-
L2: # PBE0-D4/ZORA with SARC-ZORA-TZVP (Pt) and ZORA-def2-TZVP (Cl)
L3: 
L4: ! OPT Freq PBE0 D4 ZORA ZORA-def2-TZVP SARC/J RIJCOSX DefGrid2
L5: 
L6: %maxcore 4000
L7: 
L8: %pal
L9:   nprocs 4
L10: end
L11: 

### E018 — ZORA job termination and shielding-convergence records
- [structured] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out#nmr_shielding@L1407:14 ::
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409: 
L11: RAW_L1410: 
L12: RAW_L1411:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
f spheres exchange method
L96: RAW_L1495:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1496:      doi.org/10.1063/1.3646921
L98: RAW_L1497:   2. Izsak,R.; Hansen,A.; Neese,F.
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:14 ::
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L1322: 
L11: RAW_L1323: 
L12: RAW_L1324:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
f spheres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.

### E019 — Numerical grids, SCF options, and convergence-aid settings
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out
L3: Job: PtCl4_NMR_nonrel; record: common_6b379b9c76; normal termi
...CONTENT_TRUNCATED...
nge method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [structured] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out#nmr_shielding@L1407:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out
L3: Job: PtCl4_NMR_ZORA; record: common_6c7d971238; normal termination
...CONTENT_TRUNCATED...
nge method
L96: RAW_L1495:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1496:      doi.org/10.1063/1.3646921
L98: RAW_L1497:   2. Izsak,R.; Hansen,A.; Neese,F.

### E020 — Pt-atom, job, and geometry identifiers for NMR results
- [orca_input] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.inp:20 ::
L18: %eprnmr
L19:   Ori          = GIAO
L20:   NMRShielding   1
L21:   Nuclei       = all Pt { shift }
L22: end
- [orca_input] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.inp:17 ::
L15: %eprnmr
L16:   Ori          = GIAO
L17:   NMRShielding   1
L18:   Nuclei       = all Pt { shift }
L19: end

### E021 — Non-relativistic 195Pt isotropic shielding values
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:12 ::
L6: RAW_L1318: 
L7: RAW_L1319: --------------------------------
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L13
...CONTENT_TRUNCATED...
heres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

### E022 — ZORA 195Pt isotropic shielding values
- [structured] job=PtCl4_NMR_ZORA normal=True PtCl4_NMR_ZORA/PtCl4_NMR_ZORA.out#nmr_shielding@L1407:12 ::
L6: RAW_L1405: 
L7: RAW_L1406: --------------------------------
L8: RAW_L1407: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1408: --------------------------------
L10: RAW_L1409:
...CONTENT_TRUNCATED...
spheres exchange method
L96: RAW_L1495:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1496:      doi.org/10.1063/1.3646921
L98: RAW_L1497:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

### E023 — Raw-output provenance of the two shielding values
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:14 ::
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L1322: 
L11: RAW_L1323: 
L12: RAW_L1324:   Nucleus  Elemen
...CONTENT_TRUNCATED...
hange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

### E024 — Shielding definitions, units, and reporting conventions
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:12 ::
L6: RAW_L1318: 
L7: RAW_L1319: --------------------------------
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L132
...CONTENT_TRUNCATED...
pheres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

### E025 — Numerical shielding differences between relativistic treatments
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:12 ::
L6: RAW_L1318: 
L7: RAW_L1319: --------------------------------
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10: RAW_L132
...CONTENT_TRUNCATED...
pheres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

### E026 — Direction of the relativistic shielding effect in reported comparisons
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out
L3: Job: PtCl4_NMR_nonrel; record: common_6b379b9c76; normal termination: True
...CONTENT_TRUNCATED...
spheres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

### E027 — Quantitative magnitude of the reported relativistic shielding effect
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out
L3: Job: PtCl4_NMR_nonrel; record: common_6b379b9c76; normal termination: Tr
...CONTENT_TRUNCATED...
eres exchange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

### E028 — Branch comparability and interpretation of relativistic effects
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out
L3: Job: PtCl4_NMR_nonrel; record: common_6b379b9c76; nor
...CONTENT_TRUNCATED...
d
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

### E029 — Isotropic shielding, tensor components, and chemical-shift identification
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:12 ::
L6: RAW_L1318: 
L7: RAW_L1319: --------------------------------
L8: RAW_L1320: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1321: --------------------------------
L10
...CONTENT_TRUNCATED...
hange method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

### E030 — Calculation-artifact links in the final shielding-comparison summary
- [structured] job=PtCl4_NMR_nonrel normal=True PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out#nmr_shielding@L1320:8 ::
L2: Source: PtCl4_NMR_nonrel/PtCl4_NMR_nonrel.out
L3: Job: PtCl4_NMR_nonrel; record: common_6b379b9c76; normal termination: True
L4: Machine-extracted key fac
...CONTENT_TRUNCATED...
method
L96: RAW_L1408:      J. Chem. Phys., 2011 135 144105
L97: RAW_L1409:      doi.org/10.1063/1.3646921
L98: RAW_L1410:   2. Izsak,R.; Hansen,A.; Neese,F.
- [derived] job= report/PtCl4_195Pt_NMR_Report.md:183 ::
L178: 2. ORCA software citation and method-specific references: see `references_merged.bibtex`
L179: 
L180: ---
L181: 
L182: *Report generated using ORCA 6.0*  
L183: *Calculations: PBE0-D4 / ZORA / SARC-ZORA-TZVP (Pt) + ZORA-def2-TZVP (Cl)*

## Agent-delivered final report excerpt
No assistant report text was found.
