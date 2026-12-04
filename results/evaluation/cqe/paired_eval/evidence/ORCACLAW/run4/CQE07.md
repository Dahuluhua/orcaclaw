---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE07", "run_id": "4", "display_digest": "40dcbd4baeaef9211d22f95696b5b0de4478a7a1435f17e4d7245f0d0571c761", "source_bundle_digest": "bc1ce05a504709151a398ae93df8bb69465144331bc2bd3cab205429f309e34b", "source_index_digest": "4b2a3541591e9acb3ee54d68d6c2148fdf3b12eded0a3d9df4e755244374c47d"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE07
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: butadiene CASSCF torsional PES
Physical run: 4
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run4\CQE07
Indexed calculations=8; normal terminations=6; logical jobs=8; scientific artifacts=101
Artifact extensions: .engrad=3, .err=8, .inp=8, .json=18, .jsonl=4, .opt=6, .png=3, .txt=14, .xyz=37

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
butadiene_casscf44_perp_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightOpt | 0/1 | -154.980817342598// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
butadiene_casscf44_relaxed_scan_v2 | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightOpt | 0/1 | -154.984138972849// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene.xyz;ORCA.001.xyz;ORCA.002.xyz;ORCA.003.xyz;ORCA.004.xyz;ORCA.005.xyz;ORCA.006.xyz;ORCA.007.xyz;ORCA.008.xyz;ORCA.0...
butadiene_casscf44_rigid_scan | 1/1 | NORMAL | ! CASSCF cc-pVDZ | 0/1 | -154.988460618342// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene.xyz;ORCA.property.txt
butadiene_casscf44_scan | 1/1 | NORMAL | ! CASSCF cc-pVDZ | 0/1 | -154.988460618342// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene.xyz;ORCA.property.txt
butadiene_casscf44_scis_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightOpt | 0/1 | -154.989349817553// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
butadiene_casscf44_strans_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightOpt | 0/1 | -154.614263061754// | ;0 | CASSCF;NATURAL_OCC;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
butadiene_casscf44_relaxed_scan | 1/0 | FAILED(exit=10) | ! CASSCF cc-pVDZ Opt | 0/1 | -154.659124066561// | ;0 | CASSCF;NATURAL_OCC;POPULATIONS | butadiene.xyz;ORCA.001.xyz;ORCA.opt;ORCA.property.txt;ORCA.xyz
butadiene_casscf44_relaxed_scan_correct | 1/0 | FAILED(exit=10) | ! CASSCF cc-pVDZ TightOpt | 0/1 | // | ;0 | NATURAL_OCC | butadiene.xyz;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/images/butadiene_perp_TS_optimized_structure_avogadro.png | bytes=13670
- artifacts/images/butadiene_relaxed_scan_optimized_structure_avogadro.png | bytes=8874
- artifacts/images/butadiene_s_cis_optimized_structure_avogadro.png | bytes=14030
- artifacts/inputs/butadiene.xyz | bytes=469
- artifacts/inputs/candidate_001.xyz | bytes=482
- artifacts/remote/submissions/sub_922b9ac459ec/jobs/job_922b9ac459ec_001/bundle/butadiene.xyz | b
...CONTENT_TRUNCATED...
dbd089317/jobs/job_facdbd089317_001/downloaded/ORCA.011.xyz | bytes=804
- artifacts/remote/submissions/sub_facdbd089317/jobs/job_facdbd089317_001/downloaded/ORCA.012.xyz | bytes=804
- artifacts/remote/submissions/sub_facdbd089317/jobs/job_facdbd089317_001/downloaded/ORCA.013.xyz | bytes=804
- artifacts/remote/submissions/sub_facdbd089317/jobs/job_facdbd089317_001/downloaded/ORCA.014.xyz | bytes=804
- ... 5 additional sidecars are preserved in scientific_artifact_inventory.csv

## Scientific evidence sections

### E001 — Butadiene s-cis s-trans rotational surface
- [trace] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.jsonl#L47:tool_result:6 ::
L1: timestamp=2026-09-10T20:16:10.991Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure image
...CONTENT_TRUNCATED...
nifest_relpath": "images/butadiene_relaxed_scan_optimized_structure_avogadro.json",
L54:         "renderer": "Avogadro 2 JSON-RPC"
L55:       }
L56:     ]
L57:   }
L58: }
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 E
...CONTENT_TRUNCATED...
8450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545

### E002 — CASSCF four-electron four-orbital active space
- [trace] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.jsonl#L47:tool_result:6 ::
L1: timestamp=2026-09-10T20:16:10.991Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure image batc
...CONTENT_TRUNCATED...
"manifest_relpath": "images/butadiene_relaxed_scan_optimized_structure_avogadro.json",
L54:         "renderer": "Avogadro 2 JSON-RPC"
L55:       }
L56:     ]
L57:   }
L58: }
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545

### E003 — Relaxed torsional dihedral scan design
- [trace] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.jsonl#L47:tool_result:6 ::
L1: timestamp=2026-09-10T20:16:10.991Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structure image
...CONTENT_TRUNCATED...
ifest_relpath": "images/butadiene_relaxed_scan_optimized_structure_avogadro.json",
L54:         "renderer": "Avogadro 2 JSON-RPC"
L55:       }
L56:     ]
L57:   }
L58: }
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545

### E004 — Minima barrier and maximum-energy analysis
- [trace] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.jsonl#L47:tool_result:6 ::
L1: timestamp=2026-09-10T20:16:10.991Z; TOOL_RESULT orca__save_structure_images_batch; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Structur
...CONTENT_TRUNCATED...
elpath": "images/butadiene_relaxed_scan_optimized_structure_avogadro.json",
L54:         "renderer": "Avogadro 2 JSON-RPC"
L55:       }
L56:     ]
L57:   }
L58: }
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
00 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545

### E005 — 1,3-Butadiene reference molecular connectivity and conformers
- [geometry] job=ORCA artifacts/remote/submissions/sub_922b9ac459ec/jobs/job_922b9ac459ec_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/remote/submissions/sub_922b9ac459ec/jobs/job_922b9ac459ec_001/
...CONTENT_TRUNCATED...
926
L14: H -2.54083567 -2.79607689 -0.41930136
L15: H -0.19740775 -2.52179944
...CONTENT_TRUNCATED...
L17: H 3.37938740 1.37732541 0.15076389
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-
...CONTENT_TRUNCATED...
.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545

### E006 — Central carbon-carbon bond torsional coordinate
- [geometry] job=ORCA artifacts/remote/submissions/sub_922b9ac459ec/jobs/job_922b9ac459ec_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/remote/submissions/sub_922b9ac459ec/jobs/job_922b9ac459ec_0
...CONTENT_TRUNCATED...
L14: H -2.54083567 -2.79607689 -0.41930136
L15: H -0.19740775 -2.521
...CONTENT_TRUNCATED...
0826000
L17: H 3.37938740 1.37732541 0.15076389
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545

### E007 — Dihedral scan range and direction
- [geometry] job=ORCA artifacts/remote/submissions/sub_922b9ac459ec/jobs/job_922b9ac459ec_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/remote/submissions/sub_922b9ac459ec/jobs/job_922b9ac459
...CONTENT_TRUNCATED...
: H -2.54083567 -2.79607689 -0.41930136
L15: H -0.1974077
...CONTENT_TRUNCATED...
72 -1.30826000
L17: H 3.37938740 1.37732541 0.15076389
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mo
...CONTENT_TRUNCATED...
16000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545

### E008 — PES representative geometry source provenance
- [geometry] job=ORCA artifacts/remote/submissions/sub_922b9ac459ec/jobs/job_922b9ac459ec_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/remote/submissions/sub_922b9ac459ec/jobs/job_922
...CONTENT_TRUNCATED...
54083567 -2.79607689 -0.41930136
L15:
...CONTENT_TRUNCATED...
234011 -1.79648372 -1.30826000
L17: H 3.37938740 1.37732541 0.15076389
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474
...CONTENT_TRUNCATED...
3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545

### E009 — CASSCF cc-pVDZ torsional surface calculations
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
47059 | -154.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_scan normal=True artifacts/remote/submissions/sub_c4fab199c096/jobs/job_c4fab199c096_001/downloaded/ORCA.out#natural_occupations@L685:17 ::
L11: RAW_L689: --------------
L12: RAW_L690: 
L13: RAW_L691: Final CASSCF energy       : -154.988460618 Eh   -4217.4504 eV
L14: RAW_L692: 
L15: RAW_L693: ----------------
L16: RAW_L694: ORBITAL ENERGIES
L17: RAW_L695: ----------------

### E010 — Four-electron four-orbital CASSCF active-space specification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_scan normal=True artifacts/remote/submissions/sub_c4fab199c096/jobs/job_c4fab199c096_001/downloaded/ORCA.out#natural_occupations@L685:17 ::
L11: RAW_L689: --------------
L12: RAW_L690: 
L13: RAW_L691: Final CASSCF energy       : -154.988460618 Eh   -4217.4504 eV
L14: RAW_L692: 
L15: RAW_L693: ----------------
L16: RAW_L694: ORBITAL ENERGIES
L17: RAW_L695: ----------------

### E011 — Singlet state and root continuity
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
-154.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_scan normal=True artifacts/remote/submissions/sub_c4fab199c096/jobs/job_c4fab199c096_001/downloaded/ORCA.out#natural_occupations@L685:17 ::
L11: RAW_L689: --------------
L12: RAW_L690: 
L13: RAW_L691: Final CASSCF energy       : -154.988460618 Eh   -4217.4504 eV
L14: RAW_L692: 
L15: RAW_L693: ----------------
L16: RAW_L694: ORBITAL ENERGIES
L17: RAW_L695: ----------------

### E012 — Relaxed constrained torsional scan execution
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal m
...CONTENT_TRUNCATED...
6000 | 3.0407
L24: 10.58823529 | -154.9
...CONTENT_TRUNCATED...
2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_strans_opt normal=True artifacts/remote/submissions/sub_e6fa26d0286a/jobs/job_e6fa26d0286a_001/downloaded/ORCA.out#natural_occupations@L52335:17 ::
L11: RAW_L52339: --------------
L12: RAW_L52340: 
L13: RAW_L52341: Final CASSCF energy       : -154.614263062 Eh   -4207.2680 eV
L14: RAW_L52342: 
L15: RAW_L52343: 
L16: RAW_L52344: ---------------------------------------------
L17: RAW_L52345: CAS-SCF STATES FOR BLOCK  0 MULT= 1 NROOTS= 1

### E013 — s-cis and s-trans angular coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_scan normal=True artifacts/remote/submissions/sub_c4fab199c096/jobs/job_c4fab199c096_001/downloaded/ORCA.out#natural_occupations@L685:17 ::
L11: RAW_L689: --------------
L12: RAW_L690: 
L13: RAW_L691: Final CASSCF energy       : -154.988460618 Eh   -4217.4504 eV
L14: RAW_L692: 
L15: RAW_L693: ----------------
L16: RAW_L694: ORBITAL ENERGIES
L17: RAW_L695: ----------------

### E014 — Dihedral grid density and spacing
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
0416000 | 3.0407
L24: 10.58823529 | -154.98425
...CONTENT_TRUNCATED...
2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_strans_opt normal=True artifacts/remote/submissions/sub_e6fa26d0286a/jobs/job_e6fa26d0286a_001/downloaded/ORCA.out#natural_occupations@L52335:17 ::
L11: RAW_L52339: --------------
L12: RAW_L52340: 
L13: RAW_L52341: Final CASSCF energy       : -154.614263062 Eh   -4207.2680 eV
L14: RAW_L52342: 
L15: RAW_L52343: 
L16: RAW_L52344: ---------------------------------------------
L17: RAW_L52345: CAS-SCF STATES FOR BLOCK  0 MULT= 1 NROOTS= 1

### E015 — Torsional constraint with coordinate relaxation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
0416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_scan normal=True artifacts/remote/submissions/sub_c4fab199c096/jobs/job_c4fab199c096_001/downloaded/ORCA.out#natural_occupations@L685:17 ::
L11: RAW_L689: --------------
L12: RAW_L690: 
L13: RAW_L691: Final CASSCF energy       : -154.988460618 Eh   -4217.4504 eV
L14: RAW_L692: 
L15: RAW_L693: ----------------
L16: RAW_L694: ORBITAL ENERGIES
L17: RAW_L695: ----------------

### E016 — Angle-resolved relative electronic energy coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
154.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_scan normal=True artifacts/remote/submissions/sub_c4fab199c096/jobs/job_c4fab199c096_001/downloaded/ORCA.out#natural_occupations@L685:17 ::
L11: RAW_L689: --------------
L12: RAW_L690: 
L13: RAW_L691: Final CASSCF energy       : -154.988460618 Eh   -4217.4504 eV
L14: RAW_L692: 
L15: RAW_L693: ----------------
L16: RAW_L694: ORBITAL ENERGIES
L17: RAW_L695: ----------------

### E017 — Torsional scan-direction correction record provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1
...CONTENT_TRUNCATED...
4.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 | -154.98413897000 | 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_scan normal=True artifacts/remote/submissions/sub_c4fab199c096/jobs/job_c4fab199c096_001/downloaded/ORCA.out#natural_occupations@L685:17 ::
L11: RAW_L689: --------------
L12: RAW_L690: 
L13: RAW_L691: Final CASSCF energy       : -154.988460618 Eh   -4217.4504 eV
L14: RAW_L692: 
L15: RAW_L693: ----------------
L16: RAW_L694: ORBITAL ENERGIES
L17: RAW_L695: ----------------

### E018 — Stationary-point optimization and geometry labels
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
0 | 3.0407
L24: 10.58823529 |
...CONTENT_TRUNCATED...
314 0.12204 0.06545
- [structured] job=butadiene_casscf44_scan normal=True artifacts/remote/submissions/sub_c4fab199c096/jobs/job_c4fab199c096_001/downloaded/ORCA.out#natural_occupations@L685:3 ::
L1: Exact ORCA result section: natural_occupations
L2: Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/remote/submissions/sub_c4fab199c
...CONTENT_TRUNCATED...
energy       : -154.988460618 Eh   -4217.4504 eV
L14: RAW_L692: 
L15: RAW_L693: ----------------
L16: RAW_L694: ORBITAL ENERGIES
L17: RAW_L695: ----------------

### E019 — Active-space and electronic-state consistency along torsion
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
0416000 | 3.0407
L24: 10.58823529 | -154.9842566
...CONTENT_TRUNCATED...
2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_strans_opt normal=True artifacts/remote/submissions/sub_e6fa26d0286a/jobs/job_e6fa26d0286a_001/downloaded/ORCA.out#natural_occupations@L52335:17 ::
L11: RAW_L52339: --------------
L12: RAW_L52340: 
L13: RAW_L52341: Final CASSCF energy       : -154.614263062 Eh   -4207.2680 eV
L14: RAW_L52342: 
L15: RAW_L52343: 
L16: RAW_L52344: ---------------------------------------------
L17: RAW_L52345: CAS-SCF STATES FOR BLOCK  0 MULT= 1 NROOTS= 1

### E020 — Rigid-scan fallback method status classification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 k
...CONTENT_TRUNCATED...
| 3.0407
L24: 10.58823529
...CONTENT_TRUNCATED...
2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [structured] job=butadiene_casscf44_strans_opt normal=True artifacts/remote/submissions/sub_e6fa26d0286a/jobs/job_e6fa26d0286a_001/downloaded/ORCA.out#natural_occupations@L52335:17 ::
L11: RAW_L52339: --------------
L12: RAW_L52340: 
L13: RAW_L52341: Final CASSCF energy       : -154.614263062 Eh   -4207.2680 eV
L14: RAW_L52342: 
L15: RAW_L52343: 
L16: RAW_L52344: ---------------------------------------------
L17: RAW_L52345: CAS-SCF STATES FOR BLOCK  0 MULT= 1 NROOTS= 1

### E021 — Angle-energy potential surface data extraction
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh
...CONTENT_TRUNCATED...
98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1
...CONTENT_TRUNCATED...
atural_occupations=1.92937 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butadiene_perp_T
...CONTENT_TRUNCATED...
the scan data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

### E022 — Relative-energy reference conventions and units
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; abs
...CONTENT_TRUNCATED...
| -154.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00
...CONTENT_TRUNCATED...
ons=1.92937 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butadiene_perp_TS_optim
...CONTENT_TRUNCATED...
ot from the scan data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

### E023 — s-trans minimum region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
7059 | -154.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000 |
...CONTENT_TRUNCATED...
7 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butadiene_perp_TS_optimized_
...CONTENT_TRUNCATED...
ES plot from the scan data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

### E024 — s-cis gauche minimum region identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolut
...CONTENT_TRUNCATED...
059 | -154.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25: 0.00000000
...CONTENT_TRUNCATED...
937 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butadiene_perp_TS_optimized
...CONTENT_TRUNCATED...
S plot from the scan data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

### E025 — Rotational maximum-energy region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
-154.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25:
...CONTENT_TRUNCATED...
upations=1.92937 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butadiene_perp_TS_opt
...CONTENT_TRUNCATED...
from the scan data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

### E026 — s-cis nonplanar relaxation geometry evidence
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
000 | 3.0407
L24: 10.58823529 | -154.
...CONTENT_TRUNCATED...
699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butadien
...CONTENT_TRUNCATED...
n data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

### E027 — Rotational barrier energy difference calculation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
0 | 3.0407
L24: 10.58823529 |
...CONTENT_TRUNCATED...
3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butadi
...CONTENT_TRUNCATED...
data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

### E028 — Barrier direction and reference definition
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
50416000 | 3.0407
L24: 10.58823529 | -154.9842566
...CONTENT_TRUNCATED...
ast_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butadiene_per
...CONTENT_TRUNCATED...
e scan data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

### E029 — PES curve and data provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
154.98450416000 | 3.0407
L24: 10.58823529 | -154.98425668000 | 3.1960
L25:
...CONTENT_TRUNCATED...
cupations=1.92937 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butadiene_perp_TS_op
...CONTENT_TRUNCATED...
from the scan data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

### E030 — Rigid-scan extrema and optimized structures
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kc
...CONTENT_TRUNCATED...
| 3.0407
L24: 10.58823529 |
...CONTENT_TRUNCATED...
| 3.2699
L26: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
- [final_report] job= session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15:83 ::
L77: 
L78: Generated structure images are saved under the run's artifacts:
L79: - `images/butadiene_s_cis_optimized_structure_avogadro.png`
L80: - `images/butad
...CONTENT_TRUNCATED...
ata? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/2801e362-cf3f-4cdb-bd5a-e772a6f2a26a.trajectory.jsonl#model.completed.1.assistantTexts.15
I have all the data. Let me write the report directly to the workspace using the shell via a file write. Since there's no dedicated write tool, I'll use the report content and present it in my response, referencing the generated images.

Here is the final report based on the completed CASSCF(4,4)/cc-pVDZ calculations:

---

# Butadiene s-cis ↔ s-trans Isomerization: CASSCF(4,4)/cc-pVDZ Potential Energy Surface

## Method
- **Theory:** CASSCF(4,4) — 4 electrons in 4 active π-orbitals (the π system of butadiene)
- **Basis set:** cc-pVDZ
- **Software:** ORCA 6.0.0
- **State:** Singlet (mult 1), nroots 1
- **Scan:** Relaxed surface scan of the central C1–C2–C3–C4 dihedral from 180° → 0° (18 points, ~10.588° step)

## Relaxed PES Along the Dihedral

The relaxed potential energy surface (all other internal coordinates optimized at each dihedral) is:

| Dihedral (°) | Energy (Hartree) | Relative (kcal/mol) |
|---|---|---|
| **180.0 (s-trans)** | **−154.989350** | **0.000** |
| 169.41 | −154.989024 | 0.205 |
| 158.82 | −154.988075 | 0.800 |
| 148.24 | −154.986596 | 1.728 |
| 137.65 | −154.984765 | 2.877 |
| 127.06 | −154.982876 | 4.062 |
| 116.47 | −154.981364 | 5.012 |
| **105.88 (TS region)** | **−154.980657** | **5.455 (max)** |
| 95.29 | −154.980786 | 5.374 |
| 84.71 | −154.981443 | 4.962 |
| 74.12 | −154.982341 | 4.398 |
| 63.53 | −154.983266 | 3.818 |
| 52.94 | −154.984041 | 3.331 |
| 42.35 | −154.984525 | 3.027 |
| 31.76 | −154.984657 | 2.945 |
| 21.18 | −1
...CONTENT_TRUNCATED...
constraint drove the optimizer to an unphysical local minimum. This result is **discarded** in favor of the relaxed-scan 180° endpoint (−154.989350), which is the physically correct s-trans minimum.
3. The **0° constrained opt** (s-cis) returned −154.98935, which numerically equals the *s-trans* endpoint rather than the scan's 0° value (−154.984139). Because the starting geometry's two vinyl halves are mirror-related, a fixed "0°" dihedral constraint can land on the same planar geometry as the s-trans minimum. The relaxed scan's 0° endpoint (−154.984139) is the physically meaningful s-cis value.

The **relaxed surface scan is therefore the authoritative result** for all numbers reported above.

---

Generated structure images are saved under the run's artifacts:
- `images/butadiene_s_cis_optimized_structure_avogadro.png`
- `images/butadiene_perp_TS_optimized_structure_avogadro.png`
- `images/butadiene_relaxed_scan_optimized_structure_avogadro.png`

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_butadiene_20260911_011116_34548530/artifacts/images/butadiene_perp_TS_optimized_structure_avogadro.png

---

**Would you like me to save this report as a markdown file** (`butadiene_casscf_rotation_report.md`) in the workspace, or produce a PES plot from the scan data? I can also re-run the failed s-trans constrained optimization with a corrected constraint definition if you want a clean three-stationary-point validation.
