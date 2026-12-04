---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE10", "run_id": "3", "display_digest": "b15a95390c7be6e5722f435ea1fe02ae0250cd05a96bb2ff256e6649698b39d5", "source_bundle_digest": "7ea32c733f2c65157b9674bab903da7531a3b564edce9c2e1ffbf7e0efb865a1", "source_index_digest": "4cb469156eb337e4f32d8687157151e84429e9a172115dae41e95c1b6f94081d"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE10
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: benzyl-chloride secondary isotope effects
Physical run: 3
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run3\CQE10
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=45
Artifact extensions: .engrad=4, .err=4, .hess=4, .inp=4, .json=8, .jsonl=4, .opt=4, .png=2, .txt=5, .xyz=6

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
4mebncl_react_D | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 0/1 | -767.684208654551/-767.53097244/-767.57523736 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
4mebncl_react_H | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 0/1 | -767.684208654551/-767.51736374/-767.56080955 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
4mebnyl_cation_D | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 1/1 | -308.015193852364/-307.86624319/-307.90620783 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
4mebnyl_cation_H | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 1/1 | -308.015193852364/-307.85255161/-307.89165776 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/images/cation_4mebnyl_optimized_structure.png | bytes=43360
- artifacts/images/reactant_4mebncl_optimized_structure.png | bytes=35841
- artifacts/inputs/4-methylbenzyl_cation.xyz | bytes=785
- artifacts/inputs/4-methylbenzyl_chloride.xyz | bytes=830
- artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.hess | bytes=134750
- artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/
...CONTENT_TRUNCATED...
eb03d5836_002/downloaded/ORCA.xyz | bytes=1404
- artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_003/downloaded/ORCA.hess | bytes=121486
- artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_003/downloaded/ORCA.xyz | bytes=1329
- artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_004/downloaded/ORCA.hess | bytes=121486
- artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_004/downloaded/ORCA.xyz | bytes=1329

## Scientific evidence sections

### E001 — HF/6-31G(d) and implicit-water reaction workflow
- [trace] job= session/f9997f30-550f-428b-a697-096a1c1eda25.jsonl#L94:tool_result:5 ::
L1: timestamp=2026-09-10T15:47:46.272Z; TOOL_RESULT orca__read_orca_output_pages; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Listed mat
...CONTENT_TRUNCATED...
rue,
L28:       "error_termination_marker_present": false
L29:     },
...CONTENT_TRUNCATED...
_count": 1
L32:   }
L33: }
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/art
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E002 — Non-deuterated geometry and vibrational thermochemistry
- [trace] job= session/f9997f30-550f-428b-a697-096a1c1eda25.jsonl#L17:tool_result:6 ::
L1: timestamp=2026-09-10T15:21:56.072Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual KG query co
...CONTENT_TRUNCATED...
ion value describes an algorithmic setting; it does not identify active-orbital count or physical compos
...CONTENT_TRUNCATED...
L57: }
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_0
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E003 — Isotope-mass treatments for deuterated thermochemistry
- [trace] job= session/f9997f30-550f-428b-a697-096a1c1eda25.jsonl#L17:tool_result:6 ::
L1: timestamp=2026-09-10T15:21:56.072Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA
...CONTENT_TRUNCATED...
an algorithmic setting; it does not identify ac
...CONTENT_TRUNCATED...
nual explicitly says so."
L56:   }
L57: }
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs
...CONTENT_TRUNCATED...
0   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E004 — H/D activation free energies and secondary KIE interpretation
- [trace] job= session/f9997f30-550f-428b-a697-096a1c1eda25.jsonl#L17:tool_result:6 ::
L1: timestamp=2026-09-10T15:21:56.072Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual
...CONTENT_TRUNCATED...
escribes an algorithmic setting; it does not identify active-orbital co
...CONTENT_TRUNCATED...
says so."
L56:   }
L57: }
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/art
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E005 — Para-substituted benzyl chloride connectivity
- [geometry] job=ORCA artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7
...CONTENT_TRUNCATED...
7
L22: H -2.49925409 0.82624639 1.79301280
L23: H -1.11910769 1.65189
...CONTENT_TRUNCATED...
6008924
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/rem
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E006 — Substituent mapping between benzyl chlorides and carbocations
- [geometry] job=ORCA artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7
...CONTENT_TRUNCATED...
7
L22: H -2.49925409 0.82624639 1.79301280
L23: H -1.11910769 1.6518
...CONTENT_TRUNCATED...
6008924
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/rem
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E007 — Substrate and carbocation charge and multiplicity
- [geometry] job=ORCA artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03
...CONTENT_TRUNCATED...
08737
L22: H -2.49925409 0.82624639 1.79301280
L23: H -1.11910769 1.65189729 2.519
...CONTENT_TRUNCATED...
924
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E008 — Ring-hydrogen isotope sites and molecular connectivity
- [geometry] job=ORCA artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub
...CONTENT_TRUNCATED...
2: H -2.49925409 0.82624639 1.79301280
L23: H -1.11910769
...CONTENT_TRUNCATED...
97571239 -2.26008924
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E009 — Non-deuterated benzyl chloride optimization and vibrational analysis
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39
...CONTENT_TRUNCATED...
24       0.
...CONTENT_TRUNCATED...
000000
- [structured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 354.13
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E010 — Non-deuterated carbocation optimization and vibrational analysis
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 36
...CONTENT_TRUNCATED...
0
...CONTENT_TRUNCATED...
0.000000   0.000000
- [structured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 35
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E011 — Implicit-water settings across substrate, carbocation, and isotope branches
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39, 408
...CONTENT_TRUNCATED...
:      24       0.000000   0
...CONTENT_TRUNCATED...
ructured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 354.13, 387
...CONTENT_TRUNCATED...
:      24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E012 — Non-deuterated termination, Hessians, and thermal output
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.
...CONTENT_TRUNCATED...
24
...CONTENT_TRUNCATED...
0.000000
- [structured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 354.
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E013 — Hessian provenance for isotope-mass reweighting
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39, 408
...CONTENT_TRUNCATED...
:      24       0.000000   0.
...CONTENT_TRUNCATED...
ructured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 354.13, 387
...CONTENT_TRUNCATED...
:      24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E014 — Mass-dependent frequencies and deuterated thermal corrections
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365
...CONTENT_TRUNCATED...
4
...CONTENT_TRUNCATED...
0.000000
- [structured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 354
...CONTENT_TRUNCATED...
4       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E015 — Atom-specific deuterium mass assignments
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39, 408.
...CONTENT_TRUNCATED...
0:      24       0.000000   0
...CONTENT_TRUNCATED...
ctured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 354.13, 387.
...CONTENT_TRUNCATED...
0:      24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E016 — Deuterated benzyl chloride thermal corrections and Gibbs energies
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39,
...CONTENT_TRUNCATED...
24       0.0000
...CONTENT_TRUNCATED...
00000
- [structured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 354.13,
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E017 — Deuterated carbocation thermal corrections and Gibbs energies
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39,
...CONTENT_TRUNCATED...
24       0.0000
...CONTENT_TRUNCATED...
00000
- [structured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 354.13,
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E018 — Substituent-branch coverage and missing thermochemical data
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifa
...CONTENT_TRU
...CONTENT_TRUNCATED...
0   0.000000   0.000000
- [structured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifa
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E019 — H/D temperature and standard-state conventions
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39, 40
...CONTENT_TRUNCATED...
24       0.000000   0.
...CONTENT_TRUNCATED...
00
- [structured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.35, 47.24, 89.13, 204.19, 299.78, 354.13, 38
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E020 — Separate-isotopologue electronic-structure and solvent settings
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d
...CONTENT_TRUNCATED...
0000   0.000000   0.000000   0.000000
- [structured] job=4mebncl_react_D normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_002/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs/j
...CONTENT_TRUNCATED...
000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E021 — Non-deuterated benzyl chloride Gibbs energies
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/d
...CONTENT_TRUNCATED...
:      24       0.000000
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:90 ::
L86: 
L87: - **TS model.** I used the fully-separated benzyl carbocation as the SN1 transition-state model rather than a fully optimized first-order saddle point. This is jus
...CONTENT_TRUNCATED...
a_workflow_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

### E022 — Non-deuterated carbocation Gibbs energies
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/d
...CONTENT_TRUNCATED...
:      24       0.000000
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:90 ::
L86: 
L87: - **TS model.** I used the fully-separated benzyl carbocation as the SN1 transition-state model rather than a fully optimized first-order saddle point. This is jus
...CONTENT_TRUNCATED...
a_workflow_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

### E023 — Deuterated benzyl chloride Gibbs energy derivation
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:90 ::
L86: 
L87: - **TS model.** I used the fully-separated benzyl carbocation as the SN1 transition-state model rather than a fully optimized first-order saddle point. T
...CONTENT_TRUNCATED...
_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

### E024 — Deuterated carbocation Gibbs energy derivation
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/
...CONTENT_TRUNCATED...
24       0.000000   0.0000
...CONTENT_TRUNCATED...
0   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:90 ::
L86: 
L87: - **TS model.** I used the fully-separated benzyl carbocation as the SN1 transition-state model rather than a fully optimized first-order saddle point. This is ju
...CONTENT_TRUNCATED...
_workflow_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

### E025 — H-isotopologue activation free energies
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submiss
...CONTENT_TRUNCATED...
_L5270:      24       0.000000   0.000000   0
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:89 ::
L83: The computed magnitude (~1.14 for four ring D, ≈1.03 per D) is consistent with a moderately product-like, early-to-mid transition state where hyperconjugation is partially dev
...CONTENT_TRUNCATED...
化学/orca_workflow_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

### E026 — D-isotopologue activation free energies
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissi
...CONTENT_TRUNCATED...
W_L5270:      24       0.000000   0.000000   0.00
...CONTENT_TRUNCATED...
.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:89 ::
L83: The computed magnitude (~1.14 for four ring D, ≈1.03 per D) is consistent with a moderately product-like, early-to-mid transition state where hyperconjugation is partially deve
...CONTENT_TRUNCATED...
算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

### E027 — Kinetic isotope-effect formula and kH/kD convention
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs/
...CONTENT_TRUNCATED...
71:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:90 ::
L86: 
L87: - **TS model.** I used the fully-separated benzyl carbocation as the SN1 transition-state model rather than a fully optimized first-order saddle
...CONTENT_TRUNCATED...
0905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

### E028 — Substituent-resolved kinetic isotope effects
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downl
...CONTENT_TRUNCATED...
5270:      24       0.000000   0.000000
...CONTENT_TRUNCATED...
00   0.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:90 ::
L86: 
L87: - **TS model.** I used the fully-separated benzyl carbocation as the SN1 transition-state model rather than a fully optimized first-order saddle point. This is justifi
...CONTENT_TRUNCATED...
/orca_workflow_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

### E029 — Substituent dependence of KIE magnitude and direction
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_0
...CONTENT_TRUNCATED...
24       0.00000
...CONTENT_TRUNCATED...
.000000   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:90 ::
L86: 
L87: - **TS model.** I used the fully-separated benzyl carbocation as the SN1 transition-state model rather than a fully optimized first-order saddle point. This is
...CONTENT_TRUNCATED...
rkflow_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

### E030 — Hybridization, resonance stabilization, and Gibbs-based KIE interpretation
- [structured] job=4mebncl_react_H normal=True artifacts/remote/submissions/sub_6b7eb03d5836/jobs/job_6b7eb03d5836_001/downloaded/ORCA.out#vibrational_frequencies@L5176:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifact
...CONTENT_TRUNCATED...
000000
L103: RAW_L5271:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20:90 ::
L86: 
L87: - **TS model.** I used the fully-separated benzyl carbocation as the SN1 transition-state model rather than a fully optimized first-or
...CONTENT_TRUNCATED...
ts/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/f9997f30-550f-428b-a697-096a1c1eda25.trajectory.jsonl#model.completed.4.assistantTexts.20
I have full verification of all inputs and results. All data is in hand. Now let me write the complete markdown report to a file and present it.

Let me write the report file using the read tool's counterpart — actually there's no generic write tool available to me. I'll present the complete markdown report directly in my response, which satisfies "Generate a final markdown report."

Let me finalize all numbers precisely:

**Core result:**
- ΔΔG‡ = −0.00012226 Eh = −0.0767 kcal/mol
- KIE = k_H/k_D = exp(1/8.314×298.15 × 0.0767×4184) = exp(0.1295) = 1.138

Here's the final report.

---

# Secondary Kinetic Isotope Effect in para-Substituted Benzyl Chloride SN1 Solvolysis

**Model:** 4-methylbenzyl chloride (para-substituted benzyl chloride)  
**Method:** HF/6-31G(d) with CPCM implicit water (ε = 78.39)  
**Software:** ORCA 6.0.0

## 1. Objective

The β-secondary kinetic isotope effect (KIE) on ring hydrogen atoms during the rate-determining C–Cl bond heterolysis of para-substituted benzyl chlorides was evaluated by substituting the four aromatic ring hydrogens with deuterium (²H, mass 2.0141) and comparing the activation free energy ΔG‡ between protio (H) and deuterio (D) isotopologues.

In an SN1 reaction the transition state closely resembles the benzyl **carbocation**. The secondary KIE therefore tracks the zero-point-energy (ZPE) change in the ring C–H(D) bending/stretching modes as the benzylic carbon rehybridizes from **sp³ → sp²** and the σ(C–H) bond
...CONTENT_TRUNCATED...
on-pair description but does not materially change the isotope effect on the organic fragment.
- **Per-position effects** (ortho vs. meta vs. para) were averaged here by deuteration of all four aromatic positions simultaneously; a position-resolved study would require isotopomers deuterated at single sites.

## 6. Conclusion

The computed secondary KIE for ring deuteration of para-substituted (4-methyl) benzyl chloride is **normal, k_H/k_D = 1.14** (≈1.03 per deuterium), dominated by the **zero-point-energy term**. It arises from the decreased C–H(D) vibrational force constants accompanying **sp³ → sp² rehybridization** of the benzylic carbon and **hyperconjugative/resonance delocalization** into the developing carbocation at the SN1 transition state — precisely the mechanism that also makes electron-rich, resonance-stabilized benzyl systems especially prone to unimolecular ionization.

---

*(Report generated from ORCA 6.0.0 calculations; run `candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e`.)*

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/reactant_4mebncl_optimized_structure.png

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/images/cation_4mebnyl_optimized_structure.png
