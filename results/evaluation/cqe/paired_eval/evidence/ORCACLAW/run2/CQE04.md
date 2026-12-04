---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE04", "run_id": "2", "display_digest": "1e12d8d831692166e9cbaa89080a0a8e61f5af62aa2e9216c1aa36965f1f65bd", "source_bundle_digest": "1e42e94a03274368aca24b93b71e5289557ed90bb950ba58179a81b337ad3984", "source_index_digest": "de028be004d55bdad361e6a0e05757ae913d54af9360fc89c8720576e381a76a"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 2
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run2\CQE04
Indexed calculations=4; normal terminations=3; logical jobs=3; scientific artifacts=35
Artifact extensions: .err=4, .inp=3, .json=9, .jsonl=3, .png=1, .txt=6, .xyz=9

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
toluene_N | 2/1 | NORMAL | ! RHF cc-pVTZ ; ! NoFrozenCore | 0/1 | -269.827803741107// | ;0 | DIPOLE;POPULATIONS | ORCA.property.txt;toluene.xyz
toluene_Nminus | 1/1 | NORMAL | ! ROHF cc-pVTZ ; ! NoFrozenCore | 1/2 | -269.539673221777// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY | ORCA.property.txt;toluene.xyz
toluene_Nplus | 1/1 | NORMAL | ! ROHF cc-pVTZ ; ! NoFrozenCore | -1/2 | -269.724994496448// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY | ORCA.property.txt;toluene.xyz

## High-value scientific sidecars
- artifacts/images/toluene_structure.png | bytes=29619
- artifacts/inputs/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_001/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/downloaded/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_cf7d366f4404/jobs/job_cf7d366f4404_001/bundle/toluene.xyz | bytes=679
- artifacts/remote/submissions/sub_cf7d366f4404/jobs/job_cf7d366f4404_001/downloaded/toluene.xyz | bytes=679

## Scientific evidence sections

### E001 — Neutral-toluene reference optimization plan for finite-difference calculations
- [trace] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.jsonl#L10:tool_result:6 ::
L1: timestamp=2026-09-10T12:28:22.018Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual KG query comple
...CONTENT_TRUNCATED...
ncation value describes an algorithmic setting; it does not identify active-orbital count or physical composition unless the cited manual explicitly says so."
L48:   }
L49: }
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_o
...CONTENT_TRUNCATED...
56 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E002 — Common neutral-geometry planning for N, N+1, and N−1 single-point calculations
- [trace] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.jsonl#L10:tool_result:6 ::
L1: timestamp=2026-09-10T12:28:22.018Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual KG query compl
...CONTENT_TRUNCATED...
cation value describes an algorithmic setting; it does not identify active-orbital count or physical composition unless the cited manual explicitly says so."
L48:   }
L49: }
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404/j
...CONTENT_TRUNCATED...
6 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E003 — Mulliken, Hirshfeld, and Löwdin population-analysis coverage across electron-count states
- [trace] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.jsonl#L14:tool_result:7 ::
L1: timestamp=2026-09-10T12:29:08.166Z; TOOL_RESULT orca__probe_remote_orca_resources; isError=False
L2: {
L3:   "status": "observed",
L4:   "summary": "Remote resource pro
...CONTENT_TRUNCATED...
"type": "RuntimeError",
L16:         "message": "SSH connection failed after 5 attempts: Error reading SSH protocol banner"
L17:       }
L18:     }
L19:   }
L20: }
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404/
...CONTENT_TRUNCATED...
| +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E004 — Carbon-atom f+ and f− analysis plan, sign conventions, and three-scheme comparison
- [trace] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.jsonl#L10:tool_result:6 ::
L1: timestamp=2026-09-10T12:28:22.018Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual
...CONTENT_TRUNCATED...
scribes an algorithmic setting; it does not identify active-orbital count or physical composition unless the cited manual explicitly says so."
L48:   }
L49: }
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
L2: Source: output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/inputs/toluene.xyz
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
L2: Source: output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/inputs/toluene.xyz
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
L2: Source: output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinat
...CONTENT_TRUNCATED...
0
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f44
...CONTENT_TRUNCATED...
+0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466

### E008 — Cartesian-coordinate comparison across N, N+1, and N−1 single-point jobs
- [geometry] job=toluene artifacts/inputs/toluene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/inputs/toluene.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256
...CONTENT_TRUNCATED...
.51750000
L19: H -2.84950000 -0.00040000 -1.02830000
L20: H 1.65310000 2.14840000 -0.00070000
L21: H 1.65290000 -2.14850000 -0.00050000
L22: H 2.89330000 -0.00010000 -0.00040000
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404/jobs/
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
+0.178466
- [structured] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/downloaded/ORCA.out#atomic_populations@L1591:55 ::
L49: RAW_L1633: Orbital Transformation      ....       0.208 sec  (  0.1%)
L50: RAW_L1634: Orbital Orthonormalization  ....       0.000 sec  (  0.0%)
L51: RAW_L1635: DIIS
...CONTENT_TRUNCATED...
ax core memory                         ...   3000 MB
L80: RAW_L1664: 
L81: RAW_L1665: Electric properties:
L82: RAW_L1666: Dipole moment                           ... YES

### E010 — Neutral single-point geometry provenance, charge 0, and singlet multiplicity settings
- [orca_input] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_Nminus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E011 — Neutral-toluene Mulliken populations and charges
- [orca_input] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_Nminus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E012 — Neutral-toluene Löwdin populations and charges
- [orca_input] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_Nminus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E013 — Neutral-toluene Hirshfeld populations and charges
- [orca_input] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_Nminus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E014 — N+1 anion single-point geometry provenance, charge −1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_Nminus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E015 — Anion Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_Nminus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E016 — N−1 cation single-point geometry provenance, charge +1, doublet multiplicity, and open-shell HF/ROHF treatment
- [orca_input] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_Nminus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E017 — Cation Mulliken, Hirshfeld, and Löwdin population and charge output
- [orca_input] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile -1 2 toluene.xyz
- [orca_input] job=toluene_Nminus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_003/bundle/ORCA.inp:12 ::
L10: end
L11: 
L12: * xyzfile 1 2 toluene.xyz

### E018 — SCF convergence evidence across all three electron-count single points
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_tol
...CONTENT_TRUNCATED...
+0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067
...CONTENT_TRUNCATED...
d] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/downloaded/ORCA.out#atomic_populations@L1591:64 ::
L58: RAW_L1642: FINAL SINGLE POINT ENERGY      -269.724994496448
L59: RAW_L1643: -------------------------   --------------------
L60: RAW_L1644: 
L61: RAW_L1645: [1789043638.787778
...CONTENT_TRUNCATED...
AW_L1663: Max core memory                         ...   3000 MB
L80: RAW_L1664: 
L81: RAW_L1665: Electric properties:
L82: RAW_L1666: Dipole moment                           ... YES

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
- [structured] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/downloaded/ORCA.out#atomic_populations@L1591:64 ::
L58: RAW_L1642: FINAL SINGLE POINT ENERGY      -269.724994496448
L59: RAW_L1643: -------------------------   --------------------
L60: RAW_L1644: 
L61: RAW_L1645: [178904363
...CONTENT_TRUNCATED...
: Max core memory                         ...   3000 MB
L80: RAW_L1664: 
L81: RAW_L1665: Electric properties:
L82: RAW_L1666: Dipole moment                           ... YES

### E020 — Atom-index mapping and atom-list completeness across the three outputs
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404
...CONTENT_TRUNCATED...
| +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976
...CONTENT_TRUNCATED...
.178466
- [structured] job=toluene_Nplus normal=True artifacts/remote/submissions/sub_2df96803849e/jobs/job_2df96803849e_002/downloaded/ORCA.out#atomic_populations@L1591:64 ::
L58: RAW_L1642: FINAL SINGLE POINT ENERGY      -269.724994496448
L59: RAW_L1643: -------------------------   --------------------
L60: RAW_L1644: 
L61: RAW_L1645: [1789043
...CONTENT_TRUNCATED...
Max core memory                         ...   3000 MB
L80: RAW_L1664: 
L81: RAW_L1665: Electric properties:
L82: RAW_L1666: Dipole moment                           ... YES

### E021 — Carbon population and charge extraction and alignment across N, N+1, N−1 and the three population schemes
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366
...CONTENT_TRUNCATED...
067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +
...CONTENT_TRUNCATED...
-0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and pr
...CONTENT_TRUNCATED...
0: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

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
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and
...CONTENT_TRUNCATED...
MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

### E023 — Carbon-by-carbon Mulliken f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404/jobs/job_cf
...CONTENT_TRUNCATED...
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
...CONTENT_TRUNCATED...
| +0.042889 | +0.178466
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and produces spurious n
...CONTENT_TRUNCATED...
ensity.
L99: 
L100: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

### E024 — Carbon-by-carbon Mulliken f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404/jobs/job_cf
...CONTENT_TRUNCATED...
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
...CONTENT_TRUNCATED...
| +0.042889 | +0.178466
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and produces spurious n
...CONTENT_TRUNCATED...
ensity.
L99: 
L100: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

### E025 — Carbon-by-carbon Hirshfeld f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404/jobs/job_c
...CONTENT_TRUNCATED...
+0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L
...CONTENT_TRUNCATED...
284 | +0.042889 | +0.178466
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and produces spurious
...CONTENT_TRUNCATED...
nsity.
L99: 
L100: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

### E026 — Carbon-by-carbon Hirshfeld f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404/jobs/job_c
...CONTENT_TRUNCATED...
+0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L
...CONTENT_TRUNCATED...
284 | +0.042889 | +0.178466
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and produces spurious
...CONTENT_TRUNCATED...
nsity.
L99: 
L100: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

### E027 — Carbon-by-carbon Löwdin f+ derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404/jobs/job_cf
...CONTENT_TRUNCATED...
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L
...CONTENT_TRUNCATED...
| +0.042889 | +0.178466
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and produces spurious n
...CONTENT_TRUNCATED...
ensity.
L99: 
L100: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

### E028 — Carbon-by-carbon Löwdin f− derivation
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d366f4404/jobs/job_cf
...CONTENT_TRUNCATED...
| +0.132556 | +0.067534
L28: Hirshfeld | C5 | -0.029836 | -0.162593 | +0.037976 | +0.132757 | +0.067812
L
...CONTENT_TRUNCATED...
| +0.042889 | +0.178466
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and produces spurious n
...CONTENT_TRUNCATED...
ensity.
L99: 
L100: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

### E029 — Reactive-site rankings and cross-scheme comparison of Mulliken, Hirshfeld, and Löwdin indices
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions/sub_cf7d
...CONTENT_TRUNCATED...
534
L28: Hirshfeld | C5 | -0.029836 | -0.16
...CONTENT_TRUNCATED...
| C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and
...CONTENT_TRUNCATED...
MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

### E030 — Fukui-index provenance, sign handling, atom mapping, and source-quantity identification
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/remote/submissions
...CONTENT_TRUNCATED...
Hirshfeld | C5 | -
...CONTENT_TRUNCATED...
12
L29: Hirshfeld | C6 | -0.042182 | -0.085071 | +0.136284 | +0.042889 | +0.178466
- [final_report] job= session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11:100 ::
L94: - **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magni
...CONTENT_TRUNCATED...
t/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/bd95c12c-3f43-45de-8b23-f32a7b08909e.trajectory.jsonl#model.completed.3.assistantTexts.11
Now I'll deliver the final report. The structure image is saved at `images/toluene_structure.png`.

---

# Condensed Fukui Functions of Toluene — ROHF/cc-pVTZ (Finite-Difference)

**Run ID:** `candidate_run_toluene_20260910_202810_6beabe8b`
**Method:** ROHF/cc-pVTZ (core correlated, `NoFrozenCore`), single-point at the shared PubChem geometry (C₇H₈, 15 atoms)
**Approach:** Finite-difference in electron number *N* at a common geometry:

| State | Charge | Mult | Electrons | Job | Result |
|---|---|---|---|---|---|
| N | 0 | 1 | 50 | `toluene_N.inp` | RHF ✅ |
| N+1 (anion) | −1 | 2 | 51 | `toluene_Nplus.inp` | ROHF ✅ |
| N−1 (cation) | +1 | 2 | 49 | `toluene_Nminus.inp` | ROHF ✅ |

**Condensed Fukui functions (Yang–Parr convention, from ORCA atomic charges):**
- **f⁺(k) = q(N) − q(N+1)** — nucleophilic attack (density gained on adding e⁻)
- **f⁻(k) = q(N−1) − q(N)** — electrophilic attack (density lost on removing e⁻)

Carbon numbering (0-based): **0** = ipso, **1,2** = ortho, **3** = methyl, **4,5** = meta, **6** = para.

---

## 1. Atomic charges (q, in units of e)

| Pos. | Atom | Mulliken | Loewdin | Hirshfeld | | Mulliken (N+1) | Loewdin (N+1) | Hirshfeld (N+1) | | Mulliken (N−1) | Loewdin (N−1) | Hirshfeld (N−1) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | ipso | +0.109 | −0.054 | +0.013 | | +0.181 | −0.095 | −0.023 | | +0.203 | +0.094 | +0.159 |
| 1 | ortho | −0.203 | +0.028 | −0.041 | | −0.346 | −0.115 | −0.165 | | −0.128 | +0.116 | +0.0
...CONTENT_TRUNCATED...
- Condensed Fukui functions computed by finite-difference of *N* at a fixed geometry with ROHF/cc-pVTZ (RHF for the closed-shell neutral) reproduce toluene's **ortho/para-directing** electrophilic reactivity across **Mulliken, Loewdin, and Hirshfeld** population schemes.
- **f⁻(para) is the maximum** in all schemes, confirming the para position as the preferred electrophilic (SEAr) site; **ortho** is the secondary site.
- For **nucleophilic** attack (f⁺), **ortho/meta** carbons are activated; the nodal **ipso and para** positions show weak or (in Mulliken) negative f⁺.
- **Hirshfeld** partitioning is recommended for quantitative Fukui analysis (physically sound, no negative artifacts); **Mulliken** exaggerates magnitudes and produces spurious negative values on nodal carbons.

---

**Methodological note (RHF vs. ROHF):** the original `ROHF` request for the closed-shell neutral singlet (0 unpaired electrons) triggered an ORCA 6.0 internal error in the SCF guess (`TMatrix::CopyBlock` invalid subblock on the empty open-shell operator). The neutral reference was correctly computed with **RHF** (≡ ROHF for a 0-open-shell singlet); the open-shell cation/anion used ROHF as requested. This does not affect the finite-difference Fukui result, which requires only a consistent N-electron reference density.

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/images/toluene_structure.png
