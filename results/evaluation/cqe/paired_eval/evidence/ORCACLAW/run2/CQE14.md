---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE14", "run_id": "2", "display_digest": "dca85ba27554e19ff5d74464b9d5f49dc7458b7bf5d97dc7347a5f2764c74837", "source_bundle_digest": "36dbe8a4df9b555ad37af0066b21960fcadb520db75ac8287dd70e84de367fcd", "source_index_digest": "aec623a379bf7e76b80423f1fc7432846afe2072dbd8c219eb14ce1fed1e1ce7"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 2
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run2\CQE14
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=32
Artifact extensions: .engrad=3, .err=3, .hess=2, .inp=3, .json=8, .jsonl=4, .opt=1, .txt=6, .xyz=2

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
d2o_ccsd_freq | 1/1 | NORMAL | ! CCSD cc-pVDZ NumFreq | 0/1 | -76.238206127986/-76.21867784/-76.24119482 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
h2o_ccsd_freq | 1/1 | NORMAL | ! CCSD cc-pVDZ NumFreq | 0/1 | -76.238206127986/-76.21279988/-76.23424001 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
h2o_ccsd_opt | 1/1 | NORMAL | ! CCSD cc-pVDZ Opt | 0/1 | -76.238206125826// | ;0 | DIPOLE;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/inputs/h2o.xyz | bytes=172
- artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.hess | bytes=5932
- artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.hess | bytes=5932
- artifacts/remote/submissions/sub_d4e8ab64efd1/jobs/job_d4e8ab64efd1_001/downloaded/ORCA.xyz | bytes=277

## Scientific evidence sections

### E001 — H2O CCSD/cc-pVDZ geometry and numerical-frequency workflow
- [trace] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.jsonl#L62:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T13:59:25.760Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_j
...CONTENT_TRUNCATED...
={"input_relpaths": ["inputs/d2o_ccsd_freq.inp"], "resources": {"maxcore_mb": 2000, "mem_mb": 10000, "nprocs
...CONTENT_TRUNCATED...
[structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out
L3: Job: h2o_ccs
...CONTENT_TRUNCATED...
L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E002 — D2O isotope-aware Hessian and vibrational methodology
- [trace] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.jsonl#L62:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T13:59:25.760Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_
...CONTENT_TRUNCATED...
aths": ["inputs/d2o_ccsd_freq.inp"], "resources": {"maxcore_mb": 20
...CONTENT_TRUNCATED...
_d2o_20260910_214809_8edf867b"}
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out
L3:
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E003 — H2O–D2O vibrational-mode correspondence and isotope analysis
- [trace] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.jsonl#L62:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T13:59:25.760Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_jobs
...CONTENT_TRUNCATED...
nts={"input_relpaths": ["inputs/d2o_ccsd_freq.inp"], "resources": {"maxcore_mb": 2000, "mem_mb": 10000, "nprocs":
...CONTENT_TRUNCATED...
tured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out
L3: Job: d2o_ccsd_f
...CONTENT_TRUNCATED...
AW_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E004 — Reduced-mass scaling as a comparison model
- [trace] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.jsonl#L62:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T13:59:25.760Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orc
...CONTENT_TRUNCATED...
elpaths": ["inputs/d2o_ccsd_freq.inp"], "resources": {"maxcore_mb": 2000,
...CONTENT_TRUNCATED...
_20260910_214809_8edf867b"}
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E005 — Water connectivity, charge, and multiplicity
- [geometry] job=ORCA artifacts/remote/submissions/sub_d4e8ab64efd1/jobs/job_d4e8ab64efd1_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_d4e8ab64efd1/jobs/job_d4e8ab64efd1_001/downloaded/
...CONTENT_TRUNCATED...
vigation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=4b4f48ae4
...CONTENT_TRUNCATED...
navigation only): 1O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000

### E006 — Water bond lengths and bond angle
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=4b
...CONTENT_TRUNCATED...
ion only): 1O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000
- [geometry] job=ORCA artifacts/remote/submissions/sub_d4e8ab64efd1/jobs/job_d4e8ab64efd1_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_d4e8ab64efd1/jobs/job_d4e8ab64efd1_001/down
...CONTENT_TRUNCATED...
n only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908

### E007 — Molecular framework in H2O–D2O isotope substitution
- [geometry] job=ORCA artifacts/remote/submissions/sub_d4e8ab64efd1/jobs/job_d4e8ab64efd1_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_d4e8ab64efd1/jobs/job_d4e8ab64e
...CONTENT_TRUNCATED...
2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordina
...CONTENT_TRUNCATED...
O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000

### E008 — Deuterium mass assignments on both water hydrogen sites
- [geometry] job=ORCA artifacts/remote/submissions/sub_d4e8ab64efd1/jobs/job_d4e8ab64efd1_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_d4e8ab64efd1/jobs/job_d4e8ab64efd1_001/download
...CONTENT_TRUNCATED...
ation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=4b4f48
...CONTENT_TRUNCATED...
igation only): 1O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000

### E009 — CCSD/cc-pVDZ vibrational electronic-structure settings
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
1893:               = E(k
...CONTENT_TRUNCATED...
[structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E010 — H2O geometry optimization records
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L1893:               = E(kin-el) + E(nuc-el) + E(el-el
...CONTENT_TRUNCATED...
req normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E011 — Numerical gradients in the CCSD vibrational workflow
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:
...CONTENT_TRUNCATED...
tion
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E012 — H2O numerical-frequency output and Hessian artifacts
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
893:               = E(k
...CONTENT_TRUNCATED...
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E013 — H2O termination, optimized geometry, and vibrational output
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-e
...CONTENT_TRUNCATED...
ructured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E014 — H2O Hessian provenance for isotope calculations
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:
...CONTENT_TRUNCATED...
tion
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E015 — Mass-aware D2O frequency calculation records
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED..
...CONTENT_TRUNCATED...
om the frequency calculation
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E016 — Atomic masses in isotope-reweighted and D2O inputs
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L1893:               = E(kin-el)
...CONTENT_TRUNCATED...
ctured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E017 — Electronic-structure settings in separate D2O frequency calculations
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
=
...CONTENT_TRUNCATED...
the frequency calculation
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E018 — Calculated D2O frequencies and mass-scaling predictions
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-el
...CONTENT_TRUNCATED...
ructured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E019 — Physical vibrations, zero modes, and numerical artifacts
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:
...CONTENT_TRUNCATED...
lation
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E020 — D2O vibrational-mode coverage
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-e
...CONTENT_TRUNCATED...
he frequency calculation
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E021 — Three physical H2O vibrational frequencies
- [structured] job=h2o_ccsd_freq normal=True artifacts/remote/submissions/sub_b6692e2f0933/jobs/job_b6692e2f0933_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L1893:               = E(kin-el) +
...CONTENT_TRUNCATED...
l energy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:29 ::
L26: H     0.606356   -0.227221   -0.710039
L27: ```
L28: 
L29: ## Computed vibrational frequencies (cm⁻¹)
L30: 
L31: | Mode | H₂O | D₂O | Assignment |
L32: |------|------|----
...CONTENT_TRUNCATED...
he largest ratio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.

### E022 — Three physical D2O vibrational frequencies
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
...CONTENT_TRUNCATED...
93:               =
...CONTENT_TRUNCATED...
vibrational energy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:29 ::
L26: H     0.606356   -0.227221   -0.710039
L27: ```
L28: 
L29: ## Computed vibrational frequencies (cm⁻¹)
L30: 
L31: | Mode | H₂O | D₂O | Assignment |
L32: |------|------
...CONTENT_TRUNCATED...
rgest ratio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.

### E023 — Mode-character assignments across water isotopologues
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out
L3: Job
...CONTENT_TRUNCATED...
= E(
...CONTENT_TRUNCATED...
temperature vibrational energy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:29 ::
L26: H     0.606356   -0.227221   -0.710039
L27: ```
L28: 
L29: ## Computed vibrational frequencies (cm⁻¹)
L30: 
L31: | Mode | H₂O | D₂O | Assignment |
L32: |------|
...CONTENT_TRUNCATED...
ratio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.

### E024 — Mode-resolved H2O-to-D2O frequency shifts
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out
L3: Job: d2o_ccsd_fre
...CONTENT_TRUNCATED...
RAW_L1893:               = E(kin-el) + E(nuc-e
...CONTENT_TRUNCATED...
gy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:29 ::
L26: H     0.606356   -0.227221   -0.710039
L27: ```
L28: 
L29: ## Computed vibrational frequencies (cm⁻¹)
L30: 
L31: | Mode | H₂O | D₂O | Assignment |
L32: |------|------|------|
...CONTENT_TRUNCATED...
s the largest ratio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.

### E025 — Isotopologue frequency ratios and ratio conventions
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out
L3: Job: d2o_ccsd_f
...CONTENT_TRUNCATED...
AW_L1893:               = E(kin-el) + E(
...CONTENT_TRUNCATED...
energy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:29 ::
L26: H     0.606356   -0.227221   -0.710039
L27: ```
L28: 
L29: ## Computed vibrational frequencies (cm⁻¹)
L30: 
L31: | Mode | H₂O | D₂O | Assignment |
L32: |------|------|-----
...CONTENT_TRUNCATED...
the largest ratio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.

### E026 — Reduced-mass conventions and scaling factors
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
1893:               = E(kin
...CONTENT_TRUNCATED...
ational energy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:29 ::
L26: H     0.606356   -0.227221   -0.710039
L27: ```
L28: 
L29: ## Computed vibrational frequencies (cm⁻¹)
L30: 
L31: | Mode | H₂O | D₂O | Assignment |
L32: |------|------|-
...CONTENT_TRUNCATED...
largest ratio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.

### E027 — Stretching-mode ratios and reduced-mass predictions
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L1893:               = E(kin-
...CONTENT_TRUNCATED...
ional energy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:19 ::
L13: | Method | CCSD (RHF reference) |
L14: | Basis | cc-pVDZ |
L15: | Frequencies | Numerical (`NumFreq`), computed at the CCSD/cc-pVDZ optimized equilibrium geometry |
L16:
...CONTENT_TRUNCATED...
ch) | 3846.55 | 2775.39 | symmetric O–H stretch (ν₁) |
L35: | 8 (asym. stretch) | 3950.49 | 2891.92 | antisymmetric O–H stretch (ν₃) |
L36: 
L37: ## Isotopic shift comparison

### E028 — Bending-mode isotope shifts and scaling comparisons
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUE
...CONTENT_TRUNCATED...
= E
...CONTENT_TRUNCATED...
emperature vibrational energy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:29 ::
L26: H     0.606356   -0.227221   -0.710039
L27: ```
L28: 
L29: ## Computed vibrational frequencies (cm⁻¹)
L30: 
L31: | Mode | H₂O | D₂O | Assignment |
L32: |------|-
...CONTENT_TRUNCATED...
ratio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.

### E029 — Isotope red-shifts and departures from simple mass scaling
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
o temperature vibrational energy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:29 ::
L26: H     0.606356   -0.227221   -0.710039
L27: ```
L28: 
L29: ## Computed vibrational frequencies (cm⁻¹)
L30: 
L31: | Mode | H₂O | D₂O | Assignment |
L32: |------
...CONTENT_TRUNCATED...
atio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.

### E030 — Isotope-aware frequency and shift provenance
- [structured] job=d2o_ccsd_freq normal=True artifacts/remote/submissions/sub_8deccdf37454/jobs/job_8deccdf37454_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FRE
...CONTENT_TRUNCATE
...CONTENT_TRUNCATED...
ero temperature vibrational energy from the frequency calculation
- [final_report] job= session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11:29 ::
L26: H     0.606356   -0.227221   -0.710039
L27: ```
L28: 
L29: ## Computed vibrational frequencies (cm⁻¹)
L30: 
L31: | Mode | H₂O | D₂O | Assignment |
L32: |-----
...CONTENT_TRUNCATED...
tio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/164c8523-c27c-4a54-bf12-72779d8b2d78.trajectory.jsonl#model.completed.4.assistantTexts.11
I have all the evidence. Let me write the final report file to the workspace using the `read` tool I don't have write access directly — but I can present the report in my response. Actually, the task asks to "generate a final markdown report" — I'll present it directly as my answer.

All calculations are complete and verified. Here is the final report.

---

# Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ: Isotopic Shift vs. √(μ_D/μ_H) Scaling

## Methods

| Item | Value |
|------|-------|
| Method | CCSD (RHF reference) |
| Basis | cc-pVDZ |
| Frequencies | Numerical (`NumFreq`), computed at the CCSD/cc-pVDZ optimized equilibrium geometry |
| ORCA | 6.0.0 (remote Slurm) |
| Geometry | Shared Born–Oppenheimer equilibrium (isotopic masses do not shift the BO surface) |

**Workflow.** The H₂O geometry was optimized at CCSD/cc-pVDZ (converged in 4 cycles; final E(TOT) = −76.238206 Eh, T₁ diagnostic = 0.0060, confirming single-reference validity). The two isotopologues were then treated with the *same* optimized geometry but with different nuclear masses: natural masses for H₂O, and `M = 2.014102` on both hydrogen atoms for D₂O. This isolates the pure mass effect, which is exactly what the √(μ_D/μ_H) harmonic scaling prediction describes.

## Optimized geometry (Å)

```
O    -0.004577   -0.003388    0.002394
H     0.282421    0.885209    0.245145
H     0.606356   -0.227221   -0.710039
```

## Computed vibrational frequencies (cm⁻¹)

| Mode | H₂O | D₂O | A
...CONTENT_TRUNCATED...
e-by-mode:
  - The **symmetric stretch** (ν₁) shows the largest ratio (1.386), closest to (even slightly above) the O–H reduced-mass value, because its collective motion most resembles a pure O–H oscillator with minimal O recoil.
  - The **bend** (ν₂, 1.367) and **antisymmetric stretch** (ν₃, 1.366) show slightly smaller ratios, reflecting the heavier effective participation of oxygen in those displacements.

## Notes and limitations

- Frequencies are **harmonic** (single-point normal-mode analysis at the equilibrium geometry). Real gas-phase *fundamental* frequencies of H₂O (ν₁ 3657, ν₂ 1595, ν₃ 3756 cm⁻¹) differ from the harmonic values here chiefly owing to anharmonicity, which is neglected. The **isotopic ratios**, however, are dominated by the mass effect and are well captured at the harmonic level.
- The exact √(μ_D/μ_H) "scaling prediction" depends on the chosen reduced-mass definition. Using the physically appropriate O–H reduced mass (rather than the bare H atomic mass) brings theory into close quantitative agreement with the computed shift — the central conclusion of this exercise.

## Evidence trace

- Run: `candidate_run_h2o_d2o_20260910_214809_8edf867b`
- Optimization: `h2o_ccsd_opt.inp` (CCSD/cc-pVDZ Opt, 4 cycles, E = −76.238206 Eh)
- Frequencies: `h2o_ccsd_freq.inp` and `d2o_ccsd_freq.inp` (CCSD/cc-pVDZ NumFreq)
- All jobs terminated normally (exit 0); frequency values read from the "VIBRATIONAL FREQUENCIES" section of both parsed outputs.
