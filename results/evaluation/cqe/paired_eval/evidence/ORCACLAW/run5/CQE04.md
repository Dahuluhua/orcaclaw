---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE04", "run_id": "5", "display_digest": "dfd7ce5d4171e243aa89b52b99bd03aa52f483e5cde1b54af754ea4275ad5958", "source_bundle_digest": "a0eb829af8f5b92ad3fc157c5aff0c2a38f01658761e37146f8286125d69d74e", "source_index_digest": "4b96c0eaedb823c221d685ed4740085eb3953044d0ad38548624f7c1a9b73d4b"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 5
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run5\CQE04
Indexed calculations=4; normal terminations=3; logical jobs=3; scientific artifacts=34
Artifact extensions: .err=4, .inp=3, .json=7, .jsonl=3, .txt=8, .xyz=9

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
toluene_anion | 1/1 | NORMAL | ! ROHF cc-pVTZ ; ! PrintBasis | -1/2 | -269.724994496448// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY | ORCA.property.txt;toluene.xyz
toluene_cation | 1/1 | NORMAL | ! ROHF cc-pVTZ ; ! PrintBasis | 1/2 | -269.539673221777// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY | ORCA.property.txt;toluene.xyz
toluene_neutral | 2/1 | NORMAL | ! RHF cc-pVTZ ; ! PrintBasis | 0/1 | -269.827803741107// | ;0 | DIPOLE;POPULATIONS | ORCA.property.txt;toluene.xyz

## High-value scientific sidecars
- artifacts/inputs/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_cdc05c7ae0f9/jobs/job_cdc05c7ae0f9_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_cdc05c7ae0f9/jobs/job_cdc05c7ae0f9_001/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_de17d4056b32/jobs/job_de17d4056b32_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_de17d4056b32/jobs/job_de17d4056b32_001/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_ecb6e28de506/jobs/job_ecb6e28de506_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_ecb6e28de506/jobs/job_ecb6e28de506_001/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6baf6686639_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6baf6686639_001/downloaded/toluene.xyz | bytes=679

## Scientific evidence sections

### E001 — Neutral-toluene reference optimization plan for finite-difference calculations
- [trace] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.jsonl#L27:assistant_tool_batch:6 ::
L1: timestamp=2026-09-11T11:58:06.276Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_j
...CONTENT_TRUNCATED...
s={"input_relpaths": ["inputs/toluene_anion.inp"], "resources": {"maxcore_mb": 1500, "mem_mb": 8000, "nprocs": 4}, "run_id": "candidate_run_toluene_20260911_195612_be09b0dd"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_o
...CONTENT_TRUNCATED...
56 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E002 — Common neutral-geometry planning for N, N+1, and N−1 single-point calculations
- [trace] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.jsonl#L27:assistant_tool_batch:5 ::
L1: timestamp=2026-09-11T11:58:06.276Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_
...CONTENT_TRUNCATED...
={"input_relpaths": ["inputs/toluene_anion.inp"], "resources": {"maxcore_mb": 1500, "mem_mb": 8000, "nprocs": 4}, "run_id": "candidate_run_toluene_20260911_195612_be09b0dd"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/j
...CONTENT_TRUNCATED...
6 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E003 — Mulliken, Hirshfeld, and Löwdin population-analysis coverage across electron-count states
- [trace] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.jsonl#L27:assistant_tool_batch:5 ::
L1: timestamp=2026-09-11T11:58:06.276Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote
...CONTENT_TRUNCATED...
{"input_relpaths": ["inputs/toluene_anion.inp"], "resources": {"maxcore_mb": 1500, "mem_mb": 8000, "nprocs": 4}, "run_id": "candidate_run_toluene_20260911_195612_be09b0dd"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/
...CONTENT_TRUNCATED...
| +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E004 — Carbon-atom f+ and f− analysis plan, sign conventions, and three-scheme comparison
- [trace] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.jsonl#L27:assistant_tool_batch:5 ::
L1: timestamp=2026-09-11T11:58:06.276Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__subm
...CONTENT_TRUNCATED...
hs": ["inputs/toluene_anion.inp"], "resources": {"maxcore_mb": 1500, "mem_mb": 8000, "nprocs": 4}, "run_id": "candidate_run_toluene_20260911_195612_be09b0dd"}
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=o
...CONTENT_TRUNCATED...
28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E005 — Neutral toluene connectivity and reference-molecule identity
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/inputs/toluene.xyz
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
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E006 — Charge 0 and singlet multiplicity specifications for the neutral toluene reference
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/inputs/toluene.xyz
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
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E007 — Atom-order correspondence and seven-carbon indexing across neutral, anion, and cation single points
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinat
...CONTENT_TRUNCATED...
0
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf66866
...CONTENT_TRUNCATED...
+0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E008 — Cartesian-coordinate comparison across N, N+1, and N−1 single-point jobs
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256
...CONTENT_TRUNCATED...
.51750000
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/
...CONTENT_TRUNCATED...
32556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E009 — Neutral-toluene geometry-optimization evidence and HF/ROHF cc-pVTZ settings
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/opencl
...CONTENT_TRUNCATED...
+0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976
...CONTENT_TRUNCATED...
.178466
- [structured] job=toluene_neutral normal=True artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6baf6686639_001/downloaded/ORCA.out#atomic_populations@L1239:55 ::
L49: RAW_L1281: Orbital Transformation      ....       0.086 sec  (  0.1%)
L50: RAW_L1282: Orbital Orthonormalization  ....       0.000 sec  (  0.0%)
L51: RAW_L1283: DIIS
...CONTENT_TRUNCATED...
ax core memory                         ...   1500 MB
L80: RAW_L1312: 
L81: RAW_L1313: Electric properties:
L82: RAW_L1314: Dipole moment                           ... YES

### E010 — Neutral single-point geometry provenance, charge 0, and singlet multiplicity settings
- [orca_input] job=toluene_neutral normal=True artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6baf6686639_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 0 1 toluene.xyz
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_o
...CONTENT_TRUNCATED...
56 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E011 — Neutral-toluene Mulliken populations and charges
- [orca_input] job=toluene_neutral normal=True artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6baf6686639_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 0 1 toluene.xyz
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/job
...CONTENT_TRUNCATED...
0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E012 — Neutral-toluene Löwdin populations and charges
- [orca_input] job=toluene_neutral normal=True artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6baf6686639_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 0 1 toluene.xyz
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/job_
...CONTENT_TRUNCATED...
+0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E013 — Neutral-toluene Hirshfeld populations and charges
- [orca_input] job=toluene_neutral normal=True artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6baf6686639_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 0 1 toluene.xyz
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/job
...CONTENT_TRUNCATED...
0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E014 — N+1 anion single-point geometry provenance, charge −1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_cdc05c7ae0f9/jobs/job_cdc05c7ae0f9_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_cation normal=True artifacts/remote/submissions/sub_ecb6e28de506/jobs/job_ecb6e28de506_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E015 — Anion Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_cdc05c7ae0f9/jobs/job_cdc05c7ae0f9_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_cation normal=True artifacts/remote/submissions/sub_ecb6e28de506/jobs/job_ecb6e28de506_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E016 — N−1 cation single-point geometry provenance, charge +1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_cation normal=True artifacts/remote/submissions/sub_ecb6e28de506/jobs/job_ecb6e28de506_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_cdc05c7ae0f9/jobs/job_cdc05c7ae0f9_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz

### E017 — Cation Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_cation normal=True artifacts/remote/submissions/sub_ecb6e28de506/jobs/job_ecb6e28de506_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz
- [orca_input] job=toluene_anion normal=True artifacts/remote/submissions/sub_cdc05c7ae0f9/jobs/job_cdc05c7ae0f9_001/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz

### E018 — SCF convergence evidence across all three electron-count single points
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_tol
...CONTENT_TRUNCATED...
+0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067
...CONTENT_TRUNCATED...
d] job=toluene_anion normal=True artifacts/remote/submissions/sub_cdc05c7ae0f9/jobs/job_cdc05c7ae0f9_001/downloaded/ORCA.out#atomic_populations@L1654:64 ::
L58: RAW_L1705: FINAL SINGLE POINT ENERGY      -269.724994496448
L59: RAW_L1706: -------------------------   --------------------
L60: RAW_L1707: 
L61: RAW_L1708: [1789128382.544093
...CONTENT_TRUNCATED...
AW_L1726: Max core memory                         ...   1500 MB
L80: RAW_L1727: 
L81: RAW_L1728: Electric properties:
L82: RAW_L1729: Dipole moment                           ... YES

### E019 — Ionic-geometry treatment and optimization history before finite-difference population analysis
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_
...CONTENT_TRUNCATED...
6 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.1
...CONTENT_TRUNCATED...
466
- [structured] job=toluene_anion normal=True artifacts/remote/submissions/sub_cdc05c7ae0f9/jobs/job_cdc05c7ae0f9_001/downloaded/ORCA.out#atomic_populations@L1654:64 ::
L58: RAW_L1705: FINAL SINGLE POINT ENERGY      -269.724994496448
L59: RAW_L1706: -------------------------   --------------------
L60: RAW_L1707: 
L61: RAW_L1708: [178912838
...CONTENT_TRUNCATED...
: Max core memory                         ...   1500 MB
L80: RAW_L1727: 
L81: RAW_L1728: Electric properties:
L82: RAW_L1729: Dipole moment                           ... YES

### E020 — Atom-index mapping and atom-list completeness across the three outputs
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639
...CONTENT_TRUNCATED...
| +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976
...CONTENT_TRUNCATED...
.178466
- [structured] job=toluene_anion normal=True artifacts/remote/submissions/sub_cdc05c7ae0f9/jobs/job_cdc05c7ae0f9_001/downloaded/ORCA.out#atomic_populations@L1654:64 ::
L58: RAW_L1705: FINAL SINGLE POINT ENERGY      -269.724994496448
L59: RAW_L1706: -------------------------   --------------------
L60: RAW_L1707: 
L61: RAW_L1708: [1789128
...CONTENT_TRUNCATED...
Max core memory                         ...   1500 MB
L80: RAW_L1727: 
L81: RAW_L1728: Electric properties:
L82: RAW_L1729: Dipole moment                           ... YES

### E021 — Carbon population and charge extraction and alignment across N, N+1, N−1 and the three population schemes
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf66
...CONTENT_TRUNCATED...
067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +
...CONTENT_TRUNCATED...
| -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larger
...CONTENT_TRUNCATED...
idate_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

### E022 — Charge and electron-population sign conventions in f+ and f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output
...CONTENT_TRUNCATED...
534
L28: Hirshfeld | C5 | -0.029836 | -0.16
...CONTENT_TRUNCATED...
| C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larg
...CONTENT_TRUNCATED...
te_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

### E023 — Carbon-by-carbon Mulliken f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6
...CONTENT_TRUNCATED...
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
...CONTENT_TRUNCATED...
284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larger spread and a few
...CONTENT_TRUNCATED...
workspace (`candidate_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

### E024 — Carbon-by-carbon Mulliken f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6
...CONTENT_TRUNCATED...
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
...CONTENT_TRUNCATED...
284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larger spread and a few
...CONTENT_TRUNCATED...
workspace (`candidate_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

### E025 — Carbon-by-carbon Hirshfeld f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f
...CONTENT_TRUNCATED...
+0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L
...CONTENT_TRUNCATED...
284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larger spread and a few
...CONTENT_TRUNCATED...
workspace (`candidate_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

### E026 — Carbon-by-carbon Hirshfeld f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f
...CONTENT_TRUNCATED...
+0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L
...CONTENT_TRUNCATED...
284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larger spread and a few
...CONTENT_TRUNCATED...
workspace (`candidate_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

### E027 — Carbon-by-carbon Löwdin f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6
...CONTENT_TRUNCATED...
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L
...CONTENT_TRUNCATED...
284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larger spread and a few
...CONTENT_TRUNCATED...
workspace (`candidate_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

### E028 — Carbon-by-carbon Löwdin f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6baf6686639/jobs/job_f6
...CONTENT_TRUNCATED...
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L
...CONTENT_TRUNCATED...
284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larger spread and a few
...CONTENT_TRUNCATED...
workspace (`candidate_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

### E029 — Reactive-site rankings and cross-scheme comparison of Mulliken, Hirshfeld, and Löwdin indices
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions/sub_f6ba
...CONTENT_TRUNCATED...
534
L28: Hirshfeld | C5 | -0.029836 | -0.16
...CONTENT_TRUNCATED...
| C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larg
...CONTENT_TRUNCATED...
te_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

### E030 — Fukui-index provenance, sign handling, atom mapping, and source-quantity identification
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260911_195612_be09b0dd/artifacts/remote/submissions
...CONTENT_TRUNCATED...
Hirshfeld | C5 | -
...CONTENT_TRUNCATED...
812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466
- [final_report] job= session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6:123 ::
L119: 3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but wi
...CONTENT_TRUNCATED...
luene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/e1c234a9-5e89-49f5-ba8d-e8df4d05fbdf.trajectory.jsonl#model.completed.5.assistantTexts.6
I have all data. Let me write the report directly to the workspace using the `read` tool is not appropriate — I'll write the file via a direct approach. Actually, I don't have a generic write tool. Let me generate the report content as my final message, which is what the user asked for ("Generate a final markdown report").

I've completed all calculations and collected all population data. Here is the final report:

---

# Condensed Fukui Functions of Toluene

**Method:** ROHF/cc-pVTZ (restricted open-shell Hartree–Fock), single-point at the fixed neutral geometry.
**Reactivity indicators via finite-difference of electron number** (N, N+1, N−1):

- **f⁻** (electrophilic attack / electron-donating sites) = q(N−1) − q(N)
- **f⁺** (nucleophilic attack / electron-accepting sites) = q(N) − q(N+1)

where q is the atomic **charge** (ORCA convention), so charge differences translate directly into electron population changes.

## Carbon-atom labeling

| Index | Position | Role |
|---|---|---|
| C0 | ipso | ring carbon bearing CH₃ |
| C1, C2 | ortho | adjacent to CH₃ |
| C3 | methyl | CH₃ carbon |
| C4, C5 | meta | |
| C6 | para | opposite CH₃ |

## Input charge states (fixed neutral geometry)

| State | Charge | Mult. | N(e⁻) | Method | Job |
|---|---|---|---|---|---|
| Cation | +1 | 2 (doublet) | 49 | ROHF | ✅ done |
| Neutral | 0 | 1 (singlet) | 50 | RHF | ✅ done |
| Anion | −1 | 2 (doublet) | 51 | ROHF | ✅ done |

> **Note on method consistency:** the neutral si
...CONTENT_TRUNCATED...
s-set dependence (the diffuse cc-pVTZ basis concentrates population changes in ways Mulliken over-attributes to certain centers).
- **Löwdin** (orthogonalized) and **Hirshfeld** (stockholder/pro-molecular partitioning) give qualitatively *very similar* rankings and physical, all-positive f⁺ values. Hirshfeld and Löwdin are generally considered more robust than Mulliken for condensed reactivity indices.
- **Hirshfeld** yields the most uniformly compact and chemically intuitive values, and is widely recommended for condensed Fukui analysis because it is less basis-set sensitive and guarantees non-negative populations.

**Ordering by chemical robustness:** Hirshfeld ≈ Löwdin > Mulliken.

## Key findings

1. **f⁻ (electrophilic attack):** para ≫ ipso > ortho > meta ≈ CH₃, confirming toluene's ortho/para-activation with para most reactive in the condensed approximation.
2. **f⁺ (nucleophilic attack):** small; ortho ≈ meta lead, ipso and para are minor/negative (Mulliken) — consistent with a hydrocarbon's weak electrophilic character.
3. **Scheme agreement:** Hirshfeld and Löwdin agree closely and give physical (positive) indices; Mulliken shows the same qualitative ranking but with a larger spread and a few unphysical negative f⁺ values.

---

All results are stored in the ORCA run workspace (`candidate_run_toluene_20260911_195612_be09b0dd`) with three completed single-point outputs and one superseded failed neutral job (ROHF singlet → replaced by RHF singlet).
