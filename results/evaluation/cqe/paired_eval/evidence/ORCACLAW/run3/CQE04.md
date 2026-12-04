---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE04", "run_id": "3", "display_digest": "e7b6360c76ea39db50eefa0331d0066ae1338c7b46c7a67222ce3b6c79851697", "source_bundle_digest": "cdd4823f64e0d1d835164497b3488c75473851f983514c55260a269eb72d6007", "source_index_digest": "a41840deb010c54f9ad12e29304ab7ea3338ee5ba618eda61e9f91f525200c15"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 3
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run3\CQE04
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=28
Artifact extensions: .err=3, .inp=3, .json=6, .jsonl=3, .txt=6, .xyz=7

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
toluene_anion | 1/1 | NORMAL | ! ROHF cc-pVTZ TightSCF ; ! HIRSHFELD | -1/2 | -269.724994608772// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY | ORCA.property.txt;toluene.xyz
toluene_cation | 1/1 | NORMAL | ! ROHF cc-pVTZ TightSCF ; ! HIRSHFELD | 1/2 | -269.539673316750// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY | ORCA.property.txt;toluene.xyz
toluene_neutral | 1/1 | NORMAL | ! RHF cc-pVTZ TightSCF ; ! HIRSHFELD | 0/1 | -269.827803787279// | ;0 | DIPOLE;POPULATIONS | ORCA.property.txt;toluene.xyz

## High-value scientific sidecars
- artifacts/inputs/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_a7aabff8764a/jobs/job_a7aabff8764a_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_a7aabff8764a/jobs/job_a7aabff8764a_001/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_afff701afc33/jobs/job_afff701afc33_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_afff701afc33/jobs/job_afff701afc33_001/downloaded/toluene.xyz | bytes=679

## Scientific evidence sections

### E001 — Neutral-toluene reference optimization plan for finite-difference calculations
- [trace] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.jsonl#L24:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T14:38:31.996Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_j
...CONTENT_TRUNCATED...
3c7
L9: arguments={"input_relpaths": ["inputs/toluene_anion.inp"], "resources": {"maxcore_mb": 2800, "nprocs": 4}, "run_id": "candidate_run_toluene_20260910_223711_2ede9804"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_o
...CONTENT_TRUNCATED...
94 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E002 — Common neutral-geometry planning for N, N+1, and N−1 single-point calculations
- [trace] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.jsonl#L24:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T14:38:31.996Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_
...CONTENT_TRUNCATED...
c7
L9: arguments={"input_relpaths": ["inputs/toluene_anion.inp"], "resources": {"maxcore_mb": 2800, "nprocs": 4}, "run_id": "candidate_run_toluene_20260910_223711_2ede9804"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33/j
...CONTENT_TRUNCATED...
4 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E003 — Mulliken, Hirshfeld, and Löwdin population-analysis coverage across electron-count states
- [trace] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.jsonl#L24:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T14:38:31.996Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote
...CONTENT_TRUNCATED...
7
L9: arguments={"input_relpaths": ["inputs/toluene_anion.inp"], "resources": {"maxcore_mb": 2800, "nprocs": 4}, "run_id": "candidate_run_toluene_20260910_223711_2ede9804"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33/
...CONTENT_TRUNCATED...
| +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E004 — Carbon-atom f+ and f− analysis plan, sign conventions, and three-scheme comparison
- [trace] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.jsonl#L24:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T14:38:31.996Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__subm
...CONTENT_TRUNCATED...
s={"input_relpaths": ["inputs/toluene_anion.inp"], "resources": {"maxcore_mb": 2800, "nprocs": 4}, "run_id": "candidate_run_toluene_20260910_223711_2ede9804"}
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
L2: Source: output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/inputs/toluene.xyz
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
L2: Source: output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/inputs/toluene.xyz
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
L2: Source: output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinat
...CONTENT_TRUNCATED...
0
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc
...CONTENT_TRUNCATED...
+0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482

### E008 — Cartesian-coordinate comparison across N, N+1, and N−1 single-point jobs
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256
...CONTENT_TRUNCATED...
.51750000
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33/jobs/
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
- [structured] job=toluene_neutral normal=True artifacts/remote/submissions/sub_afff701afc33/jobs/job_afff701afc33_001/downloaded/ORCA.out#atomic_populations@L1173:55 ::
L49: RAW_L1215: Orbital Transformation      ....       0.100 sec  (  0.1%)
L50: RAW_L1216: Orbital Orthonormalization  ....       0.000 sec  (  0.0%)
L51: RAW_L1217: DIIS
...CONTENT_TRUNCATED...
ax core memory                         ...   2800 MB
L80: RAW_L1246: 
L81: RAW_L1247: Electric properties:
L82: RAW_L1248: Dipole moment                           ... YES

### E010 — Neutral single-point geometry provenance, charge 0, and singlet multiplicity settings
- [orca_input] job=toluene_neutral normal=True artifacts/remote/submissions/sub_afff701afc33/jobs/job_afff701afc33_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile 0 1 toluene.xyz
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile -1 2 toluene.xyz

### E011 — Neutral-toluene Mulliken populations and charges
- [orca_input] job=toluene_neutral normal=True artifacts/remote/submissions/sub_afff701afc33/jobs/job_afff701afc33_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile 0 1 toluene.xyz
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile -1 2 toluene.xyz

### E012 — Neutral-toluene Löwdin populations and charges
- [orca_input] job=toluene_neutral normal=True artifacts/remote/submissions/sub_afff701afc33/jobs/job_afff701afc33_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile 0 1 toluene.xyz
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile -1 2 toluene.xyz

### E013 — Neutral-toluene Hirshfeld populations and charges
- [orca_input] job=toluene_neutral normal=True artifacts/remote/submissions/sub_afff701afc33/jobs/job_afff701afc33_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile 0 1 toluene.xyz
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile -1 2 toluene.xyz

### E014 — N+1 anion single-point geometry provenance, charge −1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_cation normal=True artifacts/remote/submissions/sub_a7aabff8764a/jobs/job_a7aabff8764a_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile 1 2 toluene.xyz

### E015 — Anion Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_cation normal=True artifacts/remote/submissions/sub_a7aabff8764a/jobs/job_a7aabff8764a_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile 1 2 toluene.xyz

### E016 — N−1 cation single-point geometry provenance, charge +1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_cation normal=True artifacts/remote/submissions/sub_a7aabff8764a/jobs/job_a7aabff8764a_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile -1 2 toluene.xyz

### E017 — Cation Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_cation normal=True artifacts/remote/submissions/sub_a7aabff8764a/jobs/job_a7aabff8764a_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/bundle/ORCA.inp:6 ::
L4: %pal nprocs 4 end
L5: 
L6: * xyzfile -1 2 toluene.xyz

### E018 — SCF convergence evidence across all three electron-count single points
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_tol
...CONTENT_TRUNCATED...
+0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067
...CONTENT_TRUNCATED...
d] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/downloaded/ORCA.out#atomic_populations@L1588:64 ::
L58: RAW_L1639: FINAL SINGLE POINT ENERGY      -269.724994608772
L59: RAW_L1640: -------------------------   --------------------
L60: RAW_L1641: 
L61: RAW_L1642: [1789051395.291634
...CONTENT_TRUNCATED...
AW_L1660: Max core memory                         ...   2800 MB
L80: RAW_L1661: 
L81: RAW_L1662: Electric properties:
L82: RAW_L1663: Dipole moment                           ... YES

### E019 — Ionic-geometry treatment and optimization history before finite-difference population analysis
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_
...CONTENT_TRUNCATED...
4 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.1
...CONTENT_TRUNCATED...
482
- [structured] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/downloaded/ORCA.out#atomic_populations@L1588:64 ::
L58: RAW_L1639: FINAL SINGLE POINT ENERGY      -269.724994608772
L59: RAW_L1640: -------------------------   --------------------
L60: RAW_L1641: 
L61: RAW_L1642: [178905139
...CONTENT_TRUNCATED...
: Max core memory                         ...   2800 MB
L80: RAW_L1661: 
L81: RAW_L1662: Electric properties:
L82: RAW_L1663: Dipole moment                           ... YES

### E020 — Atom-index mapping and atom-list completeness across the three outputs
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33
...CONTENT_TRUNCATED...
| +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004
...CONTENT_TRUNCATED...
.178482
- [structured] job=toluene_anion normal=True artifacts/remote/submissions/sub_5e1eacc6970f/jobs/job_5e1eacc6970f_001/downloaded/ORCA.out#atomic_populations@L1588:64 ::
L58: RAW_L1639: FINAL SINGLE POINT ENERGY      -269.724994608772
L59: RAW_L1640: -------------------------   --------------------
L60: RAW_L1641: 
L61: RAW_L1642: [1789051
...CONTENT_TRUNCATED...
Max core memory                         ...   2800 MB
L80: RAW_L1661: 
L81: RAW_L1662: Electric properties:
L82: RAW_L1663: Dipole moment                           ... YES

### E021 — Carbon population and charge extraction and alignment across N, N+1, N−1 and the three population schemes
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701
...CONTENT_TRUNCATED...
067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +
...CONTENT_TRUNCATED...
| -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:115 ::
L109: 
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic atta
...CONTENT_TRUNCATED...
ord `ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

### E022 — Charge and electron-population sign conventions in f+ and f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output
...CONTENT_TRUNCATED...
514
L28: Hirshfeld | C5 | -0.029785 | -0.16
...CONTENT_TRUNCATED...
d | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:112 ::
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic attack**
...CONTENT_TRUNCATED...
`ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

### E023 — Carbon-by-carbon Mulliken f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33/jobs/job_af
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
...CONTENT_TRUNCATED...
6 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:112 ::
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic attack** (largest electron-r
...CONTENT_TRUNCATED...
ns — neutral (record `ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

### E024 — Carbon-by-carbon Mulliken f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33/jobs/job_af
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
...CONTENT_TRUNCATED...
6 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:112 ::
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic attack** (largest electron-r
...CONTENT_TRUNCATED...
ns — neutral (record `ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

### E025 — Carbon-by-carbon Hirshfeld f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33/jobs/job_a
...CONTENT_TRUNCATED...
+0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L
...CONTENT_TRUNCATED...
246 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:112 ::
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic attack** (largest electron-
...CONTENT_TRUNCATED...
s — neutral (record `ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

### E026 — Carbon-by-carbon Hirshfeld f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33/jobs/job_a
...CONTENT_TRUNCATED...
+0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L
...CONTENT_TRUNCATED...
246 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:112 ::
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic attack** (largest electron-
...CONTENT_TRUNCATED...
s — neutral (record `ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

### E027 — Carbon-by-carbon Löwdin f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33/jobs/job_af
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L
...CONTENT_TRUNCATED...
6 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:112 ::
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic attack** (largest electron-r
...CONTENT_TRUNCATED...
ns — neutral (record `ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

### E028 — Carbon-by-carbon Löwdin f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff701afc33/jobs/job_af
...CONTENT_TRUNCATED...
| +0.132494 | +0.067514
L28: Hirshfeld | C5 | -0.029785 | -0.162490 | +0.038004 | +0.132705 | +0.067789
L
...CONTENT_TRUNCATED...
6 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:112 ::
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic attack** (largest electron-r
...CONTENT_TRUNCATED...
ns — neutral (record `ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

### E029 — Reactive-site rankings and cross-scheme comparison of Mulliken, Hirshfeld, and Löwdin indices
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions/sub_afff
...CONTENT_TRUNCATED...
514
L28: Hirshfeld | C5 | -0.029785 | -0.16
...CONTENT_TRUNCATED...
d | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:112 ::
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic attack**
...CONTENT_TRUNCATED...
`ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

### E030 — Fukui-index provenance, sign handling, atom mapping, and source-quantity identification
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_223711_2ede9804/artifacts/remote/submissions
...CONTENT_TRUNCATED...
Hirshfeld | C5 | -
...CONTENT_TRUNCATED...
789
L29: Hirshfeld | C6 | -0.042236 | -0.085137 | +0.136246 | +0.042901 | +0.178482
- [final_report] job= session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5:115 ::
L109: 
L110: ## Conclusion
L111: 
L112: By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electr
...CONTENT_TRUNCATED...
3d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/bde3bed4-af89-4e62-afb4-dc4b551ff96c.trajectory.jsonl#model.completed.4.assistantTexts.5
Right, `write_orca_input_artifact` only writes under inputs/. I'll write the report directly with the `read`-accessible filesystem via a plain file write — but I only have `read`, not a generic `write`. Let me write the report to the workspace using the shell via a different approach. Actually, I have no exec/write tool available here.

The report content is complete. Let me deliver it directly as my final answer (the markdown report), which satisfies the "generate a final markdown report" requirement.

---

# Condensed Fukui Functions of Toluene (ROHF/cc-pVTZ)

## 1. Scope and Method

Condensed Fukui functions were computed for the **seven carbon atoms** of toluene by finite-difference of the electron number N, using three single-point calculations on a fixed geometry (PubChem 3D conformer, CID 1140, C7H8):

| State        | Charge | Multiplicity | Method       | Electrons |
|--------------|--------|--------------|--------------|-----------|
| Neutral (N)  | 0      | 1 (RHF)      | RHF/cc-pVTZ  | 50        |
| Cation (N−1) | +1     | 2 (ROHF)     | ROHF/cc-pVTZ | 49        |
| Anion (N+1)  | −1     | 2 (ROHF)     | ROHF/cc-pVTZ | 51        |

All runs used `TightSCF`, `%pal nprocs 4`, ORCA 6.0.0. The neutral is a closed-shell singlet; cation/anion are open-shell doublets treated with ROHF so all three share the same reference family for a consistent finite-difference comparison.

Condensed Fukui indices (atomic charge q as the electron population):
- **f⁻
...CONTENT_TRUNCATED...
electron-addition response. This is the well-known basis-set sensitivity of Mulliken versus the more robust Hirshfeld/Löwdin charges.

4. **Robustness ranking:** Hirshfeld (stockholder partitioning) is the most basis-set-insensitive and is recommended for reactivity descriptors; Mulliken is the least reliable (can give non-physical negative f⁺/f⁻); Löwdin is intermediate.

## 6. Summary (Hirshfeld, recommended)

| Site | f⁻ (electrophilic) | f⁺ (nucleophilic) |
|------|--------------------|-------------------|
| C0 ipso  | −0.146 | −0.036 |
| C1/C2 ortho | −0.073 | −0.124 |
| C3 methyl | −0.029 | −0.019 |
| C4/C5 meta | −0.068 | −0.132 |
| C6 para | **−0.178** | −0.043 |

## Conclusion

By condensed Fukui analysis at ROHF/cc-pVTZ, the **para carbon C6** is the kinetically preferred site for **electrophilic attack** (largest electron-removal response). For **nucleophilic attack**, no single carbon dominates — the electron-addition response is delocalized over the ring, with the **meta positions** showing the largest magnitude. These qualitative conclusions are robust across Hirshfeld and Löwdin partitioning; Mulliken gives more exaggerated charge transfer and a partly different (and less reliable) nucleophilic ranking.

---
*Evidence: three completed ORCA 6.0.0 single-point runs — neutral (record `ORCA_763d8e06f8`), cation (`ORCA_4392924f2e`), anion (`ORCA_1a86ec49ec`) — all with normal termination. Run ID `candidate_run_toluene_20260910_223711_2ede9804`.*
