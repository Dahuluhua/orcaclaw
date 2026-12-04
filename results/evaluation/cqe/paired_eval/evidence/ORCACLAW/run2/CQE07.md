---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE07", "run_id": "2", "display_digest": "470f8f621406e2ea7fe3f3548c00e6600f5c98495141399be5fe68f2b39ffac0", "source_bundle_digest": "3b3463985d2a949e64c6973f07ebe8a70e192a364c9ba69a095412afce2e99a6", "source_index_digest": "5332a91bbacbb534fc9d89742ac7330e6a9bbd2b0f1155e4efcd4b8b7a2de19d"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE07
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: butadiene CASSCF torsional PES
Physical run: 2
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run2\CQE07
Indexed calculations=6; normal terminations=6; logical jobs=6; scientific artifacts=89
Artifact extensions: .engrad=5, .err=6, .inp=6, .json=9, .jsonl=3, .opt=6, .png=2, .txt=9, .xyz=43

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
butadiene_casscf44_scan_relaxed | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt | 0/1 | -154.984138917288// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene.xyz;ORCA.001.xyz;ORCA.002.xyz;ORCA.003.xyz;ORCA.004.xyz;ORCA.005.xyz;ORCA.006.xyz;ORCA.007.xyz;ORCA.008.xyz;ORCA.009.xyz;O...
butadiene_scis_clean_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightOpt | 0/1 | -154.989349817543// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
butadiene_scis_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightOpt | 0/1 | -154.965407038266// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene_scis.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
butadiene_strans_clean_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightOpt | 0/1 | -154.984138963240// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene_strans_clean.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
butadiene_strans_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightOpt | 0/1 | -154.952708864773// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene_strans.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
butadiene_twisted_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightOpt | 0/1 | -154.966920849588// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene_twisted.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/images/butadiene_scis_minimum_optimized_structure_avogadro.png | bytes=14026
- artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png | bytes=9309
- artifacts/inputs/butadiene.xyz | bytes=469
- artifacts/inputs/butadiene_scis.xyz | bytes=482
- artifacts/inputs/butadiene_strans.xyz | bytes=484
- artifacts/inputs/butadiene_strans_clean.xyz | bytes=534
- artifacts/inputs/butadiene_twisted.xyz | bytes=487
- artifac
...CONTENT_TRUNCATED...
7f11c7d1/jobs/job_dc177f11c7d1_001/downloaded/ORCA.007.xyz | bytes=804
- artifacts/remote/submissions/sub_dc177f11c7d1/jobs/job_dc177f11c7d1_001/downloaded/ORCA.008.xyz | bytes=804
- artifacts/remote/submissions/sub_dc177f11c7d1/jobs/job_dc177f11c7d1_001/downloaded/ORCA.009.xyz | bytes=804
- artifacts/remote/submissions/sub_dc177f11c7d1/jobs/job_dc177f11c7d1_001/downloaded/ORCA.010.xyz | bytes=804
- ... 10 additional sidecars are preserved in scientific_artifact_inventory.csv

## Scientific evidence sections

### E001 — Butadiene s-cis s-trans rotational surface
- [trace] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.jsonl#L101:tool_result:6 ::
L1: timestamp=2026-09-10T14:27:43.538Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure image
...CONTENT_TRUNCATED...
fest_relpath": "images/butadiene_strans_minimum_optimized_structure_avogadro.json",
L40:         "renderer": "Avogadro 2 JSON-RPC"
L41:       }
L42:     ]
L43:   }
L44: }
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 E
...CONTENT_TRUNCATED...
7880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546

### E002 — CASSCF four-electron four-orbital active space
- [trace] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.jsonl#L101:tool_result:6 ::
L1: timestamp=2026-09-10T14:27:43.538Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure image batc
...CONTENT_TRUNCATED...
manifest_relpath": "images/butadiene_strans_minimum_optimized_structure_avogadro.json",
L40:         "renderer": "Avogadro 2 JSON-RPC"
L41:       }
L42:     ]
L43:   }
L44: }
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546

### E003 — Relaxed torsional dihedral scan design
- [trace] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.jsonl#L101:tool_result:6 ::
L1: timestamp=2026-09-10T14:27:43.538Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure image
...CONTENT_TRUNCATED...
est_relpath": "images/butadiene_strans_minimum_optimized_structure_avogadro.json",
L40:         "renderer": "Avogadro 2 JSON-RPC"
L41:       }
L42:     ]
L43:   }
L44: }
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546

### E004 — Minima barrier and maximum-energy analysis
- [trace] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.jsonl#L101:tool_result:6 ::
L1: timestamp=2026-09-10T14:27:43.538Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structur
...CONTENT_TRUNCATED...
path": "images/butadiene_strans_minimum_optimized_structure_avogadro.json",
L40:         "renderer": "Avogadro 2 JSON-RPC"
L41:       }
L42:     ]
L43:   }
L44: }
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
| 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546

### E005 — 1,3-Butadiene reference molecular connectivity and conformers
- [geometry] job=ORCA artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/
...CONTENT_TRUNCATED...
63242309
L14: H -2.57904848 0.44606908 0.38035537
L15: H -1.13478124 0.1419607
...CONTENT_TRUNCATED...
L17: H 1.17058036 -0.26917863 1.43802948
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-
...CONTENT_TRUNCATED...
457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546

### E006 — Central carbon-carbon bond torsional coordinate
- [geometry] job=ORCA artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_0
...CONTENT_TRUNCATED...
42309
L14: H -2.57904848 0.44606908 0.38035537
L15: H -1.13478124 0.
...CONTENT_TRUNCATED...
715846
L17: H 1.17058036 -0.26917863 1.43802948
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546

### E007 — Dihedral scan range and direction
- [geometry] job=ORCA artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1
...CONTENT_TRUNCATED...
9
L14: H -2.57904848 0.44606908 0.38035537
L15: H -1.1347
...CONTENT_TRUNCATED...
50 0.27715846
L17: H 1.17058036 -0.26917863 1.43802948
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mo
...CONTENT_TRUNCATED...
00 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546

### E008 — PES representative geometry source provenance
- [geometry] job=ORCA artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234
...CONTENT_TRUNCATED...
H -2.57904848 0.44606908 0.38035537
L
...CONTENT_TRUNCATED...
92760 -0.47444650 0.27715846
L17: H 1.17058036 -0.26917863 1.43802948
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474
...CONTENT_TRUNCATED...
9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546

### E009 — CASSCF cc-pVDZ torsional surface calculations
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
00 | -154.98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:17 ::
L11: RAW_L2851: --------------
L12: RAW_L2852: 
L13: RAW_L2853: Final CASSCF energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E010 — Four-electron four-orbital CASSCF active-space specification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:17 ::
L11: RAW_L2851: --------------
L12: RAW_L2852: 
L13: RAW_L2853: Final CASSCF energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E011 — Singlet state and root continuity
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
4.98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:17 ::
L11: RAW_L2851: --------------
L12: RAW_L2852: 
L13: RAW_L2853: Final CASSCF energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E012 — Relaxed constrained torsional scan execution
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal m
...CONTENT_TRUNCATED...
0 | 2.9938
L25: 170.00000000 | -154.984
...CONTENT_TRUNCATED...
0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:13 ::
L7: RAW_L2847:    N(occ)=  1.92937 1.88314 0.12204 0.06545
L8: RAW_L2848:    ||g|| =     2.575934e-05 Max(G)=    5.060474e-06 Rot=33,14
L9: RAW_L2849: -------------
...CONTENT_TRUNCATED...
energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E013 — s-cis and s-trans angular coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:17 ::
L11: RAW_L2851: --------------
L12: RAW_L2852: 
L13: RAW_L2853: Final CASSCF energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E014 — Dihedral grid density and spacing
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
0000 | 2.9938
L25: 170.00000000 | -154.9842957
...CONTENT_TRUNCATED...
6
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:13 ::
L7: RAW_L2847:    N(occ)=  1.92937 1.88314 0.12204 0.06545
L8: RAW_L2848:    ||g|| =     2.575934e-05 Max(G)=    5.060474e-06 Rot=33,14
L9: RAW_L2849: --------------
L
...CONTENT_TRUNCATED...
CF energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E015 — Torsional constraint with coordinate relaxation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
0000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:17 ::
L11: RAW_L2851: --------------
L12: RAW_L2852: 
L13: RAW_L2853: Final CASSCF energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E016 — Angle-resolved relative electronic energy coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
.98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:17 ::
L11: RAW_L2851: --------------
L12: RAW_L2852: 
L13: RAW_L2853: Final CASSCF energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E017 — Torsional scan-direction correction record provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1
...CONTENT_TRUNCATED...
8457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 | -154.98413892000 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:17 ::
L11: RAW_L2851: --------------
L12: RAW_L2852: 
L13: RAW_L2853: Final CASSCF energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E018 — Stationary-point optimization and geometry labels
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
2.9938
L25: 170.00000000 | -15
...CONTENT_TRUNCATED...
.12204 0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:3 ::
L1: Exact ORCA result section: natural_occupations
L2: Source: output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/remote/submissions/sub_234845bdf
...CONTENT_TRUNCATED...
rgy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E019 — Active-space and electronic-state consistency along torsion
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
0000 | 2.9938
L25: 170.00000000 | -154.984295700
...CONTENT_TRUNCATED...
6
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:13 ::
L7: RAW_L2847:    N(occ)=  1.92937 1.88314 0.12204 0.06545
L8: RAW_L2848:    ||g|| =     2.575934e-05 Max(G)=    5.060474e-06 Rot=33,14
L9: RAW_L2849: --------------
L
...CONTENT_TRUNCATED...
CF energy       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E020 — Rigid-scan fallback method status classification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 k
...CONTENT_TRUNCATED...
.9938
L25: 170.00000000 |
...CONTENT_TRUNCATED...
3 0.12204 0.06546
- [structured] job=butadiene_strans_clean_opt normal=True artifacts/remote/submissions/sub_234845bdf1f8/jobs/job_234845bdf1f8_001/downloaded/ORCA.out#natural_occupations@L2847:13 ::
L7: RAW_L2847:    N(occ)=  1.92937 1.88314 0.12204 0.06545
L8: RAW_L2848:    ||g|| =     2.575934e-05 Max(G)=    5.060474e-06 Rot=33,14
L9: RAW_L2849: --------
...CONTENT_TRUNCATED...
y       : -154.984138963 Eh   -4217.3328 eV
L14: RAW_L2854: 
L15: RAW_L2855: ----------------
L16: RAW_L2856: ORBITAL ENERGIES
L17: RAW_L2857: ----------------

### E021 — Angle-energy potential surface data extraction
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh
...CONTENT_TRUNCATED...
57880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.171
...CONTENT_TRUNCATED...
atural_occupations=1.92937 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN RESULTS` (
...CONTENT_TRUNCATED...
进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

### E022 — Relative-energy reference conventions and units
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; abs
...CONTENT_TRUNCATED...
154.98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00
...CONTENT_TRUNCATED...
tions=1.92937 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN RESULTS` (record
...CONTENT_TRUNCATED...
/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

### E023 — s-trans minimum region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
0 | -154.98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000 |
...CONTENT_TRUNCATED...
37 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN RESULTS` (record `ORCA
...CONTENT_TRUNCATED...
WWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

### E024 — s-cis gauche minimum region identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolut
...CONTENT_TRUNCATED...
| -154.98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 180.00000000
...CONTENT_TRUNCATED...
2937 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN RESULTS` (record `ORC
...CONTENT_TRUNCATED...
WLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

### E025 — Rotational maximum-energy region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
4.98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 1
...CONTENT_TRUNCATED...
upations=1.92937 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN RESULTS` (recor
...CONTENT_TRUNCATED...
一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

### E026 — s-cis nonplanar relaxation geometry evidence
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
| 2.9938
L25: 170.00000000 | -154.984
...CONTENT_TRUNCATED...
2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN RE
...CONTENT_TRUNCATED...
orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

### E027 — Rotational barrier energy difference calculation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
2.9938
L25: 170.00000000 | -1
...CONTENT_TRUNCATED...
| 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN
...CONTENT_TRUNCATED...
ca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

### E028 — Barrier direction and reference definition
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
80000 | 2.9938
L25: 170.00000000 | -154.984295700
...CONTENT_TRUNCATED...
last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN RESULTS
...CONTENT_TRUNCATED...
计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

### E029 — PES curve and data provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
.98457880000 | 2.9938
L25: 170.00000000 | -154.98429570000 | 3.1715
L26: 18
...CONTENT_TRUNCATED...
ccupations=1.92937 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN RESULTS` (reco
...CONTENT_TRUNCATED...
上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

### E030 — Rigid-scan extrema and optimized structures
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kc
...CONTENT_TRUNCATED...
2.9938
L25: 170.00000000 |
...CONTENT_TRUNCATED...
0 | 3.2699
L27: last_natural_occupations=1.92937 1.88313 0.12204 0.06546
- [final_report] job= session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7:74 ::
L68: **Deliverables saved** to the run workspace:
L69: - Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
L70: - Raw scan results: `RELAXED SURFACE SCAN
...CONTENT_TRUNCATED...
a_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/1300c6d9-d334-4407-bdb1-ad41326a13b0.trajectory.jsonl#model.completed.4.assistantTexts.7
The images are generated but I can't view them directly. I have all the data I need. Let me present the final report.

---

# CASSCF(4,4)/cc-pVDZ Potential Energy Surface for s-cis ↔ s-trans Butadiene Rotation

**Method:** CASSCF(4,4)/cc-pVDZ — 4 π electrons in 4 π orbitals (π₁, π₂, π₃*, π₄*), singlet, 1 root · **Software:** ORCA 6.0.0 (remote Slurm) · **Coordinate:** relaxed scan over the central C₁–C₂ dihedral (C₃–C₁–C₂–C₄), 0°→180° in 10° steps.

## 1. Method validation

The active space is the four butadiene π orbitals (Loewdin C-p composition 89–96% at all geometries). Natural occupations confirm the expected static correlation:

| Structure | Natural occupations (π₁, π₂, π₃*, π₄*) |
|---|---|
| s-cis (0°) | 1.933, 1.884, 0.120, 0.062 |
| s-trans (180°) | 1.929, 1.883, 0.122, 0.065 |

The two bonding π orbitals at ~1.93/1.88 (not exactly 2.00) plus ~0.12 occupancy of π₃* indicate the modest multireference character expected for a conjugated diene. (An initial hand-built set of geometries produced a σ/d-contaminated active space and was discarded; all reported values use the verified clean π space.)

## 2. Relaxed potential energy surface

| φ (°) | E (Hartree) | ΔE vs s-cis (kcal/mol) |
|---|---|---|
| 0 | −154.989348 | 0.00 |
| 20 | −154.988883 | 0.29 |
| 40 | −154.987412 | 1.21 |
| 60 | −154.984847 | 2.82 |
| 80 | −154.981780 | 4.75 |
| 90 | −154.980812 | 5.36 |
| **100** | **−154.980664** | **5.45** |
| 120 | −154.982279 | 4.44 |
| 140 | −154.98422
...CONTENT_TRUNCATED...
ese are **not quantitatively reliable** because CASSCF omits dynamic correlation, which strongly favors the better-conjugated planar s-trans form. CASPT2/NEVPT2/MRCI treatments recover s-trans as the global minimum and refine the barrier (experimental s-cis→s-trans barrier ≈ 4–7 kcal/mol; the *gauche*-to-trans barrier is the smaller one).

2. **Non-planar s-trans.** The relaxed s-trans structure is very slightly non-planar (a shallow gauche twist), a well-known CASSCF artifact. The planar↔gauche difference is ~0.3 kcal/mol — below the 10° grid resolution and near the optimization tolerance — so 180° is reported here as a flat torsional minimum.

3. **Reported barriers are bare electronic (0 K, no ZPE/thermal corrections).**

---

**Deliverables saved** to the run workspace:
- Scan input: `inputs/butadiene_casscf44_scan_relaxed.inp`
- Raw scan results: `RELAXED SURFACE SCAN RESULTS` (record `ORCA_e828078b3e`)
- Structure images: `images/butadiene_scis_minimum_optimized_structure_avogadro.png` and `images/butadiene_strans_minimum_optimized_structure_avogadro.png`

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_scis_minimum_optimized_structure_avogadro.png
MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/images/butadiene_strans_minimum_optimized_structure_avogadro.png
