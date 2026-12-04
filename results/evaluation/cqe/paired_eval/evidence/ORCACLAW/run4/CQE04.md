---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE04", "run_id": "4", "display_digest": "dec3b9f0b50f42deb5cc8e33a711f440c3c627d1e55adc929e49fadcb24369a2", "source_bundle_digest": "eb48b6c2183b68d8d83aa3fcf493f9865124941849e594d6de6a7cbe9b226e52", "source_index_digest": "ee6dd51fa317f1de43ee88e7390427b50fdbed441869613d68e06222a31d19a2"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 4
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run4\CQE04
Indexed calculations=4; normal terminations=3; logical jobs=3; scientific artifacts=34
Artifact extensions: .err=4, .inp=3, .json=7, .jsonl=3, .txt=8, .xyz=9

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
toluene_N | 2/1 | NORMAL | ! RHF cc-pVTZ TightSCF HIRSHFELD | 0/1 | -269.827803787279// | ;0 | DIPOLE;POPULATIONS | ORCA.property.txt;toluene.xyz
toluene_Nminus1 | 1/1 | NORMAL | ! ROHF cc-pVTZ TightSCF HIRSHFELD | 1/2 | -269.539673316750// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY | ORCA.property.txt;toluene.xyz
toluene_Nplus1 | 1/1 | NORMAL | ! ROHF cc-pVTZ TightSCF HIRSHFELD | -1/2 | -269.724994608772// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY | ORCA.property.txt;toluene.xyz

## High-value scientific sidecars
- artifacts/inputs/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_a5219d637ba6/jobs/job_a5219d637ba6_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_a5219d637ba6/jobs/job_a5219d637ba6_001/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_f1e6df244bb4/jobs/job_f1e6df244bb4_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_f1e6df244bb4/jobs/job_f1e6df244bb4_001/downloaded/toluene.xyz | bytes=679

## Scientific evidence sections

### E001 — Neutral-toluene reference optimization plan for finite-difference calculations
- [trace] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.jsonl#L33:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T16:48:14.808Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_j
...CONTENT_TRUNCATED...
{"input_relpaths": ["inputs/toluene_Nminus1.inp"], "resources": {"maxcore_mb": 2000, "mem_mb": 9000, "nprocs": 4}, "run_id": "candidate_run_toluene_20260911_004612_f9316665"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_o
...CONTENT_TRUNCATED...
94 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E002 — Common neutral-geometry planning for N, N+1, and N−1 single-point calculations
- [trace] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.jsonl#L33:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T16:48:14.808Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_
...CONTENT_TRUNCATED...
"input_relpaths": ["inputs/toluene_Nminus1.inp"], "resources": {"maxcore_mb": 2000, "mem_mb": 9000, "nprocs": 4}, "run_id": "candidate_run_toluene_20260911_004612_f9316665"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6/j
...CONTENT_TRUNCATED...
4 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E003 — Mulliken, Hirshfeld, and Löwdin population-analysis coverage across electron-count states
- [trace] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.jsonl#L33:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T16:48:14.808Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote
...CONTENT_TRUNCATED...
input_relpaths": ["inputs/toluene_Nminus1.inp"], "resources": {"maxcore_mb": 2000, "mem_mb": 9000, "nprocs": 4}, "run_id": "candidate_run_toluene_20260911_004612_f9316665"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6/
...CONTENT_TRUNCATED...
| +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E004 — Carbon-atom f+ and f− analysis plan, sign conventions, and three-scheme comparison
- [trace] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.jsonl#L33:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T16:48:14.808Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__subm
...CONTENT_TRUNCATED...
": ["inputs/toluene_Nminus1.inp"], "resources": {"maxcore_mb": 2000, "mem_mb": 9000, "nprocs": 4}, "run_id": "candidate_run_toluene_20260911_004612_f9316665"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=o
...CONTENT_TRUNCATED...
28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E005 — Neutral toluene connectivity and reference-molecule identity
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260911_004612_f9316665/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=d8e1b
...CONTENT_TRUNCATED...
0000 0.51750000
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_tolue
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E006 — Charge 0 and singlet multiplicity specifications for the neutral toluene reference
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260911_004612_f9316665/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=d8e1b
...CONTENT_TRUNCATED...
0000 0.51750000
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_tolue
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E007 — Atom-order correspondence and seven-carbon indexing across neutral, anion, and cation single points
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260911_004612_f9316665/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinat
...CONTENT_TRUNCATED...
0
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637b
...CONTENT_TRUNCATED...
+0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E008 — Cartesian-coordinate comparison across N, N+1, and N−1 single-point jobs
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260911_004612_f9316665/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256
...CONTENT_TRUNCATED...
.51750000
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6/jobs/
...CONTENT_TRUNCATED...
32494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E009 — Neutral-toluene geometry-optimization evidence and HF/ROHF cc-pVTZ settings
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/opencl
...CONTENT_TRUNCATED...
+0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004
...CONTENT_TRUNCATED...
.178482
- [structured] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/downloaded/ORCA.out#atomic_populations@L1590:55 ::
L49: RAW_L1632: Orbital Transformation      ....       0.105 sec  (  0.0%)
L50: RAW_L1633: Orbital Orthonormalization  ....       0.000 sec  (  0.0%)
L51: RAW_L1634: DIIS
...CONTENT_TRUNCATED...
ax core memory                         ...   2000 MB
L80: RAW_L1663: 
L81: RAW_L1664: Electric properties:
L82: RAW_L1665: Dipole moment                           ... YES

### E010 — Neutral single-point geometry provenance, charge 0, and singlet multiplicity settings
- [orca_input] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_Nplus1 normal=True artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile -1 2 toluene.xyz

### E011 — Neutral-toluene Mulliken populations and charges
- [orca_input] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_Nplus1 normal=True artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile -1 2 toluene.xyz

### E012 — Neutral-toluene Löwdin populations and charges
- [orca_input] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_Nplus1 normal=True artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile -1 2 toluene.xyz

### E013 — Neutral-toluene Hirshfeld populations and charges
- [orca_input] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_Nplus1 normal=True artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile -1 2 toluene.xyz

### E014 — N+1 anion single-point geometry provenance, charge −1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_Nplus1 normal=True artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile -1 2 toluene.xyz

### E015 — Anion Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_Nplus1 normal=True artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile -1 2 toluene.xyz

### E016 — N−1 cation single-point geometry provenance, charge +1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_Nplus1 normal=True artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile -1 2 toluene.xyz

### E017 — Cation Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_Nplus1 normal=True artifacts/remote/submissions/sub_70095919c59b/jobs/job_70095919c59b_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 4 end
L4: %maxcore 2000
L5: * xyzfile -1 2 toluene.xyz

### E018 — SCF convergence evidence across all three electron-count single points
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_tol
...CONTENT_TRUNCATED...
+0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067
...CONTENT_TRUNCATED...
job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/downloaded/ORCA.out#atomic_populations@L1590:64 ::
L58: RAW_L1641: FINAL SINGLE POINT ENERGY      -269.539673316750
L59: RAW_L1642: -------------------------   --------------------
L60: RAW_L1643: 
L61: RAW_L1644: [1789059210.937291
...CONTENT_TRUNCATED...
AW_L1662: Max core memory                         ...   2000 MB
L80: RAW_L1663: 
L81: RAW_L1664: Electric properties:
L82: RAW_L1665: Dipole moment                           ... YES

### E019 — Ionic-geometry treatment and optimization history before finite-difference population analysis
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_
...CONTENT_TRUNCATED...
4 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.1
...CONTENT_TRUNCATED...
2
- [structured] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/downloaded/ORCA.out#atomic_populations@L1590:64 ::
L58: RAW_L1641: FINAL SINGLE POINT ENERGY      -269.539673316750
L59: RAW_L1642: -------------------------   --------------------
L60: RAW_L1643: 
L61: RAW_L1644: [178905921
...CONTENT_TRUNCATED...
: Max core memory                         ...   2000 MB
L80: RAW_L1663: 
L81: RAW_L1664: Electric properties:
L82: RAW_L1665: Dipole moment                           ... YES

### E020 — Atom-index mapping and atom-list completeness across the three outputs
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6
...CONTENT_TRUNCATED...
| +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004
...CONTENT_TRUNCATED...
78482
- [structured] job=toluene_Nminus1 normal=True artifacts/remote/submissions/sub_39eba6c86ecd/jobs/job_39eba6c86ecd_001/downloaded/ORCA.out#atomic_populations@L1590:64 ::
L58: RAW_L1641: FINAL SINGLE POINT ENERGY      -269.539673316750
L59: RAW_L1642: -------------------------   --------------------
L60: RAW_L1643: 
L61: RAW_L1644: [1789059
...CONTENT_TRUNCATED...
Max core memory                         ...   2000 MB
L80: RAW_L1663: 
L81: RAW_L1664: Electric properties:
L82: RAW_L1665: Dipole moment                           ... YES

### E021 — Carbon population and charge extraction and alignment across N, N+1, N−1 and the three population schemes
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d6
...CONTENT_TRUNCATED...
067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +
...CONTENT_TRUNCATED...
| -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:128 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for three
...CONTENT_TRUNCATED...
.
L129: 
L130: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

### E022 — Charge and electron-population sign conventions in f+ and f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output
...CONTENT_TRUNCATED...
514
L28: Hirshfeld | C5 | -0.029785 | -0.16
...CONTENT_TRUNCATED...
| C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:128 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for th
...CONTENT_TRUNCATED...
129: 
L130: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

### E023 — Carbon-by-carbon Mulliken f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6/jobs/job_a5
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
...CONTENT_TRUNCATED...
6 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:130 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for three completed single
...CONTENT_TRUNCATED...
_004612_f9316665`.
L129: 
L130: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

### E024 — Carbon-by-carbon Mulliken f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6/jobs/job_a5
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
...CONTENT_TRUNCATED...
6 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:130 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for three completed single
...CONTENT_TRUNCATED...
_004612_f9316665`.
L129: 
L130: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

### E025 — Carbon-by-carbon Hirshfeld f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6/jobs/job_a
...CONTENT_TRUNCATED...
+0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L
...CONTENT_TRUNCATED...
246 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:130 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for three completed singl
...CONTENT_TRUNCATED...
004612_f9316665`.
L129: 
L130: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

### E026 — Carbon-by-carbon Hirshfeld f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6/jobs/job_a
...CONTENT_TRUNCATED...
+0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L
...CONTENT_TRUNCATED...
246 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:130 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for three completed singl
...CONTENT_TRUNCATED...
004612_f9316665`.
L129: 
L130: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

### E027 — Carbon-by-carbon Löwdin f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6/jobs/job_a5
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L
...CONTENT_TRUNCATED...
6 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:130 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for three completed single
...CONTENT_TRUNCATED...
_004612_f9316665`.
L129: 
L130: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

### E028 — Carbon-by-carbon Löwdin f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a5219d637ba6/jobs/job_a5
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L
...CONTENT_TRUNCATED...
6 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:130 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for three completed single
...CONTENT_TRUNCATED...
_004612_f9316665`.
L129: 
L130: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

### E029 — Reactive-site rankings and cross-scheme comparison of Mulliken, Hirshfeld, and Löwdin indices
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions/sub_a521
...CONTENT_TRUNCATED...
514
L28: Hirshfeld | C5 | -0.029785 | -0.16
...CONTENT_TRUNCATED...
| C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:130 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for th
...CONTENT_TRUNCATED...
129: 
L130: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

### E030 — Fukui-index provenance, sign handling, atom mapping, and source-quantity identification
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_004612_f9316665/artifacts/remote/submissions
...CONTENT_TRUNCATED...
Hirshfeld | C5 | -
...CONTENT_TRUNCATED...
789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482
- [final_report] job= session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7:130 ::
L126: ---
L127: 
L128: **Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysi
...CONTENT_TRUNCATED...
0: Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/d1327f08-8ccd-4b4d-8b86-4bc665765961.trajectory.jsonl#model.completed.4.assistantTexts.7
I have everything. Let me write the final report directly as my answer. Here is the complete markdown report.

---

# Condensed Fukui Functions of Toluene: ROHF/cc-pVTZ Finite-Difference Study

## 1. Objective and Method

Condensed Fukui indices were computed for the seven carbon atoms of toluene by finite-difference of electron number at **fixed (vertical) geometry**:

| Quantity | Definition | Meaning |
|----------|-----------|---------|
| **f⁺(A)** | q(N) − q(N+1) | susceptibility to **nucleophilic** attack (gain of electron density) |
| **f⁻(A)** | q(N−1) − q(N) | susceptibility to **electrophilic** attack (loss of electron density) |

where q(A) is the atomic electron population (converted from atomic charge Q = Z − q, so f⁺ = Q(N) − Q(N+1) and f⁻ = Q(N−1) − Q(N)).

**Computational details:**
- **Method/basis:** Hartree–Fock / cc-pVTZ
- **N** = 50 e⁻ (neutral, closed-shell singlet) → `RHF`
- **N+1** = 51 e⁻ (radical anion, doublet) → `ROHF`
- **N−1** = 49 e⁻ (radical cation, doublet) → `ROHF`
- **Geometry:** identical single-conformer toluene geometry (PubChem CID 1140) for all three, no re-optimization (vertical).
- **ORCA version:** 6.0.0

> **Note on the method label:** near-neutral toluene is a closed-shell singlet. `ROHF` in ORCA 6.0.0 crashes for a closed-shell (0 open shells) system, so the neutral calculation used plain `RHF` (which is numerically identical to ROHF/RKS in the closed-shell limit). The two ionic species are genuine open-shell do
...CONTENT_TRUNCATED...
he neutral conformer). The N±1 species were *not* re-optimized, so relaxation (adiabatic) effects on spin/charge distribution are excluded by design — this is the standard vertical approximation for condensed Fukui analysis.
2. **HF vs. DFT:** Hartree–Fock (no correlation) neglects electron-correlation contributions to the density response; the requested ROHF/cc-pVTZ level is internally consistent but DFT-based Fukui values would differ quantitatively.
3. **Finite-difference ambiguity:** A molecule's f⁺ and f⁻ sum to ~1 per electron, but individual condensed atomic values are *not* strictly bounded to [0,1] in arbitrary population schemes; negative Mulliken values are a known numerical artifact, not physical.
4. **Spin contamination / Löwdin symmetry:** the two open-shell ROHF doublets both show spin populations localized on the ring, consistent with the radical being delocalized over the aromatic π-system (SOMO π-nature); spin densities were not the target observable here but were consistent with normal termination.

---

**Data provenance:** all values extracted from parsed ORCA 6.0.0 output sections (Mulliken/Löwdin atomic charges, Hirshfeld analysis) for three completed single-point jobs on identical geometry (`toluene.xyz`, SHA-256 `bdbe01ed…`). Run ID `candidate_run_toluene_20260911_004612_f9316665`.

Would you like me to also generate a **structure image** of toluene with the atom labels annotated, or a **normalized Fukui bar chart** for the report?
