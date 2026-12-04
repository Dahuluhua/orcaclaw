---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE07", "run_id": "1", "display_digest": "0db425e31890980fac649c50551c0836e063ede2551d17e538a1ad4f85899f74", "source_bundle_digest": "b2737d818b9bd35f9f64cfcceae3c588566e4f8d38b3e0639dd536ced1f247fd", "source_index_digest": "9cad1c646f7e8e2aae27b3d894545ddf421c7cdd7c22499f1fc16b2101ff7c72"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE07
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: butadiene CASSCF torsional PES
Physical run: 1
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run1\CQE07
Indexed calculations=6; normal terminations=4; logical jobs=3; scientific artifacts=93
Artifact extensions: .err=6, .inp=3, .json=5, .jsonl=4, .opt=4, .png=1, .txt=11, .xyz=59

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
casscf44_fine_cis | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt TightSCF | 0/1 | -154.984138898363// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene.xyz;ORCA.001.xyz;ORCA.002.xyz;ORCA.003.xyz;ORCA.004.xyz;ORCA.005.xyz;ORCA.006.xyz;ORCA.007.xyz;ORCA.008.xyz;ORCA.009.xyz;ORCA.0...
casscf44_fine_ts | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt TightSCF | 0/1 | -154.982708193913// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene.xyz;ORCA.001.xyz;ORCA.002.xyz;ORCA.003.xyz;ORCA.004.xyz;ORCA.005.xyz;ORCA.006.xyz;ORCA.007.xyz;ORCA.008.xyz;ORCA.009.xyz;ORCA.01...
casscf44_relaxed_scan | 4/2 | NORMAL | ! CASSCF cc-pVDZ Opt TightSCF | 0/1 | -154.984138959297// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS | butadiene.xyz;ORCA.001.xyz;ORCA.002.xyz;ORCA.003.xyz;ORCA.004.xyz;ORCA.005.xyz;ORCA.006.xyz;ORCA.007.xyz;ORCA.008.xyz;ORCA.009.xyz;OR...

## High-value scientific sidecars
- artifacts/images/butadiene_s_trans_start_structure.png | bytes=22612
- artifacts/inputs/butadiene.xyz | bytes=469
- artifacts/inputs/butadiene_trans.xyz | bytes=484
- artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/bundle/butadiene.xyz | bytes=469
- artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/butadiene.xyz | bytes=469
- artifacts/remote/submissions/sub_3e68a3e45dc8/jobs/job_3e68
...CONTENT_TRUNCATED...
e003814/jobs/job_b8f7de003814_001/downloaded/butadiene.xyz | bytes=469
- artifacts/remote/submissions/sub_b8f7de003814/jobs/job_b8f7de003814_001/downloaded/ORCA.001.xyz | bytes=804
- artifacts/remote/submissions/sub_b8f7de003814/jobs/job_b8f7de003814_001/downloaded/ORCA.002.xyz | bytes=804
- artifacts/remote/submissions/sub_b8f7de003814/jobs/job_b8f7de003814_001/downloaded/ORCA.003.xyz | bytes=804
- ... 25 additional sidecars are preserved in scientific_artifact_inventory.csv

## Scientific evidence sections

### E001 — Butadiene s-cis s-trans rotational surface
- [trace] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.jsonl#L114:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:54:44.353Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remo
...CONTENT_TRUNCATED...
elpaths": ["inputs/casscf44_fine_cis.inp"], "resources": {"maxcore_mb": 1800, "mem_mb": 10000, "nprocs": 4}, "run_id": "candidate_run_butadiene_20260910_184410_13367baf"}
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:48 ::
L42: 10.00000000 | -154.98424485000 | 0.2557
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937
...CONTENT_TRUNCATED...
182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871

### E002 — CASSCF four-electron four-orbital active space
- [trace] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.jsonl#L114:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:54:44.353Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_j
...CONTENT_TRUNCATED...
ut_relpaths": ["inputs/casscf44_fine_cis.inp"], "resources": {"maxcore_mb": 1800, "mem_mb": 10000, "nprocs": 4}, "run_id": "candidate_run_butadiene_20260910_184410_13367baf"}
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=cass
...CONTENT_TRUNCATED...
4.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871

### E003 — Relaxed torsional dihedral scan design
- [trace] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.jsonl#L114:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:54:44.353Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_rem
...CONTENT_TRUNCATED...
lpaths": ["inputs/casscf44_fine_cis.inp"], "resources": {"maxcore_mb": 1800, "mem_mb": 10000, "nprocs": 4}, "run_id": "candidate_run_butadiene_20260910_184410_13367baf"}
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job
...CONTENT_TRUNCATED...
82636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871

### E004 — Minima barrier and maximum-energy analysis
- [trace] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.jsonl#L114:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:54:44.353Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_o
...CONTENT_TRUNCATED...
: ["inputs/casscf44_fine_cis.inp"], "resources": {"maxcore_mb": 1800, "mem_mb": 10000, "nprocs": 4}, "run_id": "candidate_run_butadiene_20260910_184410_13367baf"}
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: S
...CONTENT_TRUNCATED...
0 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871

### E005 — 1,3-Butadiene reference molecular connectivity and conformers
- [geometry] job=ORCA artifacts/remote/submissions/sub_3e68a3e45dc8/jobs/job_3e68a3e45dc8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/remote/submissions/sub_3e68a3e45dc8/jobs/job_3e68a3e45dc8_001/
...CONTENT_TRUNCATED...
412
L14: H -1.63976756 -1.51060589 -1.10643768
L15: H 1.05109336 -1.73327986 -
...CONTENT_TRUNCATED...
7: H 2.84512624 -0.25298094 -1.29014680
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:50 ::
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf44_fine_ts; q/m=0/1; normal=True
L48: in
...CONTENT_TRUNCATED...
98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871

### E006 — Central carbon-carbon bond torsional coordinate
- [geometry] job=ORCA artifacts/remote/submissions/sub_3e68a3e45dc8/jobs/job_3e68a3e45dc8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/remote/submissions/sub_3e68a3e45dc8/jobs/job_3e68a3e45dc8_0
...CONTENT_TRUNCATED...
L14: H -1.63976756 -1.51060589 -1.10643768
L15: H 1.05109336 -1.7332
...CONTENT_TRUNCATED...
462
L17: H 2.84512624 -0.25298094 -1.29014680
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:48 ::
L42: 10.00000000 | -154.98424485000 | 0.2557
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.9293
...CONTENT_TRUNCATED...
82636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871

### E007 — Dihedral scan range and direction
- [geometry] job=ORCA artifacts/remote/submissions/sub_3e68a3e45dc8/jobs/job_3e68a3e45dc8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/remote/submissions/sub_3e68a3e45dc8/jobs/job_3e68a3e45d
...CONTENT_TRUNCATED...
: H -1.63976756 -1.51060589 -1.10643768
L15: H 1.05109336
...CONTENT_TRUNCATED...
-0.53769462
L17: H 2.84512624 -0.25298094 -1.29014680
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan
...CONTENT_TRUNCATED...
6000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871

### E008 — PES representative geometry source provenance
- [geometry] job=ORCA artifacts/remote/submissions/sub_3e68a3e45dc8/jobs/job_3e68a3e45dc8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/remote/submissions/sub_3e68a3e45dc8/jobs/job_3e6
...CONTENT_TRUNCATED...
63976756 -1.51060589 -1.10643768
L15:
...CONTENT_TRUNCATED...
6 -1.93453724 -0.53769462
L17: H 2.84512624 -0.25298094 -1.29014680
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L4
...CONTENT_TRUNCATED...
0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871

### E009 — CASSCF cc-pVDZ torsional surface calculations
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf44_fine_
...CONTENT_TRUNCATED...
0000 | -154.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:17 ::
L11: RAW_L703: --------------
L12: RAW_L704: 
L13: RAW_L705: Final CASSCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E010 — Four-electron four-orbital CASSCF active-space specification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=cass
...CONTENT_TRUNCATED...
4.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:17 ::
L11: RAW_L703: --------------
L12: RAW_L704: 
L13: RAW_L705: Final CASSCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E011 — Singlet state and root continuity
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf
...CONTENT_TRUNCATED...
154.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:17 ::
L11: RAW_L703: --------------
L12: RAW_L704: 
L13: RAW_L705: Final CASSCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E012 — Relaxed constrained torsional scan execution
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Sca
...CONTENT_TRUNCATED...
000 | 0.5534
L61: 75.00000000 | -154.9
...CONTENT_TRUNCATED...
09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:13 ::
L7: RAW_L699:    N(occ)=  1.93597 1.88602 0.11841 0.05960
L8: RAW_L700:    ||g|| =     9.938163e-05 Max(G)=   -2.918129e-05 Rot=32,14
L9: RAW_L701: --------------
L
...CONTENT_TRUNCATED...
SCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E013 — s-cis and s-trans angular coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=cass
...CONTENT_TRUNCATED...
4.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:17 ::
L11: RAW_L703: --------------
L12: RAW_L704: 
L13: RAW_L705: Final CASSCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E014 — Dihedral grid density and spacing
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan j
...CONTENT_TRUNCATED...
636000 | 0.5534
L61: 75.00000000 | -154.98226
...CONTENT_TRUNCATED...
0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:13 ::
L7: RAW_L699:    N(occ)=  1.93597 1.88602 0.11841 0.05960
L8: RAW_L700:    ||g|| =     9.938163e-05 Max(G)=   -2.918129e-05 Rot=32,14
L9: RAW_L701: --------------
L10:
...CONTENT_TRUNCATED...
CASSCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E015 — Torsional constraint with coordinate relaxation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan j
...CONTENT_TRUNCATED...
636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:17 ::
L11: RAW_L703: --------------
L12: RAW_L704: 
L13: RAW_L705: Final CASSCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E016 — Angle-resolved relative electronic energy coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=cassc
...CONTENT_TRUNCATED...
54.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:17 ::
L11: RAW_L703: --------------
L12: RAW_L704: 
L13: RAW_L705: Final CASSCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E017 — Torsional scan-direction correction record provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=cas
...CONTENT_TRUNCATED...
.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 | -154.98270819000 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:17 ::
L11: RAW_L703: --------------
L12: RAW_L704: 
L13: RAW_L705: Final CASSCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E018 — Stationary-point optimization and geometry labels
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:48 ::
L42: 10.00000000 | -154.98424485000 | 0.2557
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupation
...CONTENT_TRUNCATED...
| 0.5534
L61: 75.00000000 | -
...CONTENT_TRUNCATED...
90765 0.09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:3 ::
L1: Exact ORCA result section: natural_occupations
L2: Source: output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/remote/submissions/sub_2a0e03314
...CONTENT_TRUNCATED...
energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E019 — Active-space and electronic-state consistency along torsion
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan j
...CONTENT_TRUNCATED...
636000 | 0.5534
L61: 75.00000000 | -154.9822626
...CONTENT_TRUNCATED...
0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:13 ::
L7: RAW_L699:    N(occ)=  1.93597 1.88602 0.11841 0.05960
L8: RAW_L700:    ||g|| =     9.938163e-05 Max(G)=   -2.918129e-05 Rot=32,14
L9: RAW_L701: --------------
L10:
...CONTENT_TRUNCATED...
CASSCF energy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E020 — Rigid-scan fallback method status classification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47
...CONTENT_TRUNCATED...
0.5534
L61: 75.00000000
...CONTENT_TRUNCATED...
1.90765 0.09503 0.07871
- [structured] job=casscf44_relaxed_scan normal=True artifacts/remote/submissions/sub_2a0e03314407/jobs/job_2a0e03314407_001/downloaded/ORCA.out#natural_occupations@L699:13 ::
L7: RAW_L699:    N(occ)=  1.93597 1.88602 0.11841 0.05960
L8: RAW_L700:    ||g|| =     9.938163e-05 Max(G)=   -2.918129e-05 Rot=32,14
L9: RAW_L701: -----------
...CONTENT_TRUNCATED...
nergy       : -154.988460644 Eh   -4217.4504 eV
L14: RAW_L706: 
L15: RAW_L707: ----------------
L16: RAW_L708: ORBITAL ENERGIES
L17: RAW_L709: ----------------

### E021 — Angle-energy potential surface data extraction
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:51 ::
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf44_fine_ts; q/m=0/1; normal=True
L48: input=output/candidate_run_butadiene_20260910
...CONTENT_TRUNCATED...
8182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2
...CONTENT_TRUNCATED...
natural_occupations=1.91860 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qualitative res
...CONTENT_TRUNCATED...
run a full Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

### E022 — Relative-energy reference conventions and units
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:51 ::
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf44_fine_ts; q/m=0/1; normal=True
L48: input=output/candidate_run_butadiene_20260910_184410
...CONTENT_TRUNCATED...
-154.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00
...CONTENT_TRUNCATED...
tions=1.91860 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qualitative result is
...CONTENT_TRUNCATED...
ce, (b) run a full Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

### E023 — s-trans minimum region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:50 ::
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf44_fine_ts; q/m=0/1; normal=True
L48: input=output/
...CONTENT_TRUNCATED...
000 | -154.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.00000000 |
...CONTENT_TRUNCATED...
60 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qualitative result is inste
...CONTENT_TRUNCATED...
rkspace, (b) run a full Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

### E024 — s-cis gauche minimum region identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:50 ::
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf44_fine_ts; q/m=0/1; normal=True
L48: input=output
...CONTENT_TRUNCATED...
00 | -154.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62: 70.0000000
...CONTENT_TRUNCATED...
1860 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qualitative result is inst
...CONTENT_TRUNCATED...
kspace, (b) run a full Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

### E025 — Rotational maximum-energy region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf
...CONTENT_TRUNCATED...
154.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62:
...CONTENT_TRUNCATED...
upations=1.91860 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qualitative result i
...CONTENT_TRUNCATED...
, (b) run a full Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

### E026 — s-cis nonplanar relaxation geometry evidence
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:50 ::
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf44_fine_ts; q/m=0/1; normal=Tru
...CONTENT_TRUNCATED...
00 | 0.5534
L61: 75.00000000 | -154
...CONTENT_TRUNCATED...
0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qualita
...CONTENT_TRUNCATED...
ull Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

### E027 — Rotational barrier energy difference calculation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:51 ::
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf44_fine_ts; q/m=0/1; normal=True
L48: input=output/candidate_run_butadien
...CONTENT_TRUNCATED...
| 0.5534
L61: 75.00000000 |
...CONTENT_TRUNCATED...
| 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the quali
...CONTENT_TRUNCATED...
l Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

### E028 — Barrier direction and reference definition
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan jo
...CONTENT_TRUNCATED...
2636000 | 0.5534
L61: 75.00000000 | -154.9822626
...CONTENT_TRUNCATED...
last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qualitative
...CONTENT_TRUNCATED...
n a full Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

### E029 — PES curve and data provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:51 ::
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47: Scan job=casscf44_fine_ts; q/m=0/1; normal=True
L48: input=output/candidate_run_butadiene_20260910_184
...CONTENT_TRUNCATED...
54.98182636000 | 0.5534
L61: 75.00000000 | -154.98226265000 | 0.2796
L62:
...CONTENT_TRUNCATED...
_occupations=1.91860 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qualitative result
...CONTENT_TRUNCATED...
(b) run a full Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

### E030 — Rigid-scan extrema and optimized structures
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:49 ::
L43: 5.00000000 | -154.98416691000 | 0.3046
L44: 0.00000000 | -154.98413890000 | 0.3222
L45: last_natural_occupations=1.92937 1.88314 0.12204 0.06545
L46: 
L47:
...CONTENT_TRUNCATED...
| 0.5534
L61: 75.00000000
...CONTENT_TRUNCATED...
00 | 0.0000
L63: last_natural_occupations=1.91860 1.90765 0.09503 0.07871
- [final_report] job= session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6:84 ::
L78: - **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qual
...CONTENT_TRUNCATED...
Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/47bbb54b-47a1-4efe-b8a7-afd9183b284a.trajectory.jsonl#model.completed.8.assistantTexts.6
I have all the results. Let me compose the final report directly in my response, as the data is complete and verified.

---

# CASSCF(4,4)/cc-pVDZ Potential Energy Surface for s-cis ↔ s-trans Butadiene Rotation

## 1. Computational Details

| Setting | Value |
|---|---|
| Program | ORCA 6.0.0 |
| Method | CASSCF |
| Active space | (4,4): 4 electrons in 4 π orbitals (π₁, π₂, π₃*, π₄*) |
| Multiplicity | Singlet (20 CSFs) |
| Basis set | cc-pVDZ |
| Scan | Relaxed surface scan of central C–C dihedral (C2–C0–C1–C3) |
| Constraint | Rigid dihedral; all other 33 coordinates relaxed |

**Constrained coordinate:** the central C–C single bond rotation, dihedral C2=C0–C1=C3 (atoms `2 0 1 3` in the PubChem ordering, where the conjugated chain is `CH₂=C0–C1=CH₂`).

## 2. Potential Energy Surface

The complete relaxed PES (coarse 10° scan + fine 5° refinement in the two curved regions):

| Dihedral (°) | E (Hartree) | ΔE (kcal/mol) |
|---|---|---|
| 180 (s-trans) | −154.989350 | 0.000 |
| 170 | −154.989059 | 0.183 |
| 160 | −154.988209 | 0.716 |
| 150 | −154.986873 | 1.554 |
| 140 | −154.985190 | 2.611 |
| 130 | −154.983384 | 3.744 |
| 120 | −154.981795 | 4.741 |
| 110 | −154.980822 | 5.351 |
| **105 (TS)** | **−154.980639** | **5.466** |
| 100 | −154.980643 | 5.464 |
| 95 | −154.980798 | 5.366 |
| 90 | −154.981068 | 5.197 |
| 80 | −154.981826 | 4.721 |
| 70 | −154.982708 | 4.168 |
| 60 | −154.983549 | 3.640 |
| 50 | −154.984209 | 3.226 |
| 45 | −154.984436 | 3.083 |
...CONTENT_TRUNCATED...
ate. Literature values for the s-trans→TS barrier cluster around 5–6 kcal/mol (with dynamic-correlation methods), consistent with my 5.47 kcal/mol, while the gauche s-cis minimum and ~2.5–3 kcal/mol cis–trans energy difference are also in the expected range.
- **Stationary-point character:** The minima and maximum are identified from the relaxed 1D torsion path (all other coordinates optimized at each dihedral). A full Hessian/frequency confirmation (which would require gradient+Hessian at the TS) was not run, so the "saddle point" and "minimum" character is inferred from the 1D surface curvature, not from explicit imaginary-frequency counts.
- **No literature evidence was available** from the local PaperQA library for direct benchmark comparison (ingest returned 0 downloadable papers); the qualitative result is instead validated against well-known structural and energetic expectations for butadiene torsion.

## 6. Report Artifacts

- Structure image: `butadiene_s_trans_start_structure.png` (starting s-trans geometry)
- Run workspace: `candidate_run_butadiene_20260910_184410_13367baf`
- Accepted calculations: coarse scan `ORCA_c95e894eea`, TS refinement `ORCA_70a6cadc1f`, cis refinement `ORCA_e1a4494939`

---

Would you like me to (a) save this report as a `.md` file in the workspace, (b) run a full Hessian at the TS/±minima to confirm their character with explicit imaginary frequencies, or (c) add dynamic correlation (NEVPT2/CASPT2) to refine the barrier?
