---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE08", "run_id": "1", "display_digest": "96e2dc91667244f5ccad0eaddf30558da69f0915b35f314a0e46ba221554b2e9", "source_bundle_digest": "b8470417f34b4ce06e2a28ffc1ca975aacffb8a8441f10636ccd32160ffeb0eb", "source_index_digest": "9936cccf87b21dd6b7dff89d1dbfe091d24facb473b2a77b9f994bdd6cd86aec"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE08
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formic-acid dimer double proton transfer
Physical run: 1
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run1\CQE08
Indexed calculations=6; normal terminations=5; logical jobs=5; scientific artifacts=78
Artifact extensions: .engrad=4, .err=6, .hess=4, .inp=5, .json=12, .jsonl=3, .opt=3, .png=2, .txt=12, .xyz=27

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
irc | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP RIJCOSX def2/J IRC TightSCF | 0/1 | -379.305844832185/-379.23439789/-379.27037035 | ;0 | DIPOLE;IRC;MECP_CI;MOLECULAR_DYNAMICS;POPULATIONS;THERMOCHEMISTRY | formic_acid_dimer_ts_opt.xyz;ORCA.engrad;ORCA.hess;ORCA.property.txt;ORCA_IRC...
neb_ci | 2/1 | NORMAL | ! PBE0 D3BJ def2-TZVP RIJCOSX def2/J NEB-CI TightSCF | 0/1 | // | ;0 | MOLECULAR_DYNAMICS;NEB | formic_acid_dimer_product_opt.xyz;formic_acid_dimer_reactant_opt.xyz;ORCA.property.txt
product_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP RIJCOSX def2/J Opt TightOpt | 0/1 | -379.313054113776// | ;0 | DIPOLE;POPULATIONS | formic_acid_dimer_product.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
reactant_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP RIJCOSX def2/J Opt Freq TightOpt | 0/1 | -379.313068801213/-379.23492323/-379.27303746 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | formic_acid_dimer_reactant.xyz;ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
ts_optts | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP RIJCOSX def2/J OptTS Freq TightOpt | 0/1 | -379.305844841373/-379.23438383/-379.27002278 | -1090.59;1 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | formic_acid_dimer_ts_guess.xyz;ORCA.001.hess;ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.propert...

## High-value scientific sidecars
- artifacts/images/reactant_minimum_optimized_structure_avogadro.png | bytes=16855
- artifacts/images/transition_state_optimized_structure_avogadro.png | bytes=17036
- artifacts/inputs/formic_acid_dimer_product.xyz | bytes=329
- artifacts/inputs/formic_acid_dimer_product_opt.xyz | bytes=401
- artifacts/inputs/formic_acid_dimer_reactant.xyz | bytes=322
- artifacts/inputs/formic_acid_dimer_reactant_opt.xyz | bytes=402
- artifacts/inputs/formic_
...CONTENT_TRUNCATED...
remote/submissions/sub_ca1d710b92e6/jobs/job_ca1d710b92e6_001/downloaded/formic_acid_dimer_product.xyz | bytes=329
- artifacts/remote/submissions/sub_ca1d710b92e6/jobs/job_ca1d710b92e6_001/downloaded/ORCA.xyz | bytes=804
- artifacts/remote/submissions/sub_d6579fa50ba6/jobs/job_d6579fa50ba6_001/bundle/formic_acid_dimer_reactant_opt.xyz | bytes=402
- artifacts/remote/submissions/sub_d6579fa50ba6/jobs/job_d6579fa50ba6_001/downloaded/formic_acid_dimer_reactant_opt.xyz | bytes=402

## Scientific evidence sections

### E001 — Formic acid dimer transition-state workflow
- [trace] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.jsonl#L46:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T10:52:29.427Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orc
...CONTENT_TRUNCATED...
"maxcore_mb": 3000, "mem_mb": 26000, "nprocs": 8}, "retain_output_files": ["pr
...CONTENT_TRUNCATED...
ic_acid_dimer_20260910_184920_bed36a61"}
- [structured] job=neb_ci normal=True artifacts/remote/submissions/sub_5eb214adca38/jobs/job_5eb214adca38_001/downloaded/ORCA.out#neb_path@L468:8 ::
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5eb214adca38/jobs/job_5eb214adca38_001/downloaded/ORCA.
...CONTENT_TRUNCATED...
933.151390] [node1461:256890:0]          parser.c:1911 UCX  WARN  unused env variable: UCX_DC_MLX5_NUM_DCI (set UCX_WARN_UNUSED_ENV_VARS=n to suppress this warning)

### E002 — Bidirectional IRC pathway connectivity validation
- [trace] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.jsonl#L46:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T10:52:29.427Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_jobs id=c
...CONTENT_TRUNCATED...
"], "resources": {"maxcore_mb": 3000, "mem_mb": 26000, "nprocs": 8}, "retain_output_files": ["product_opt.xyz"], "run_id": "candi
...CONTENT_TRUNCATED...
6a61"}
- [structured] job=irc normal=True artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA.out#irc_path@L1704:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7
...CONTENT_TRUNCATED...
and basis sets usually get cited in chemistry papers
L108: RAW_L1804: Good! But without the algorithms to do something with them, the functionals or basis sets would not do anything.

### E003 — PBE0-D3(BJ) def2-TZVP reaction-path method consistency
- [trace] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.jsonl#L46:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T10:52:29.427Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_jobs
...CONTENT_TRUNCATED...
"resources": {"maxcore_mb": 3000, "mem_mb": 26000, "nprocs": 8}, "retain_output_files": ["product_opt.xyz"], "run_id": "c
...CONTENT_TRUNCATED...
920_bed36a61"}
- [structured] job=irc normal=True artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA.out#irc_path@L1704:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a91
...CONTENT_TRUNCATED...
basis sets usually get cited in chemistry papers
L108: RAW_L1804: Good! But without the algorithms to do something with them, the functionals or basis sets would not do anything.

### E004 — Activation free energy enthalpy entropy framework
- [trace] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.jsonl#L46:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T10:52:29.427Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_rem
...CONTENT_TRUNCATED...
s": {"maxcore_mb": 3000, "mem_mb": 26000, "nprocs": 8}, "retain_output_files": ["product_opt
...CONTENT_TRUNCATED...
0_bed36a61"}
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1
...CONTENT_TRUNCATED...
17       0.000451  -0.004688  -0.166719   0.152112   0.154978   0.000895
L103: RAW_L15288:      18       0.018425   0.000183   0.101367   0.178486  -0.000062  -0.260273

### E005 — Formic-acid dimer reactant configuration for double transfer
- [geometry] job=formic_acid_dimer_ts_opt artifacts/inputs/formic_acid_dimer_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/inputs/formic_acid_dimer_ts_opt.xyz
L3: atom_count=10;
...CONTENT_TRUNCATED...
00360100
L14: O 1.31478600 -0.98915900 0.00625600
L15: O 1.08051300 1.24070200 -0.01058900
L16: H -0.11474200 1.09437500 -0.00701600
L17: H 2.84647300 0.29911600 -0.00622300
- [geometry] job=ORCA artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae
...CONTENT_TRUNCATED...
00360122
L14: O 1.31478610 -0.98915888 0.00625562
L15: O 1.08051318 1.24070180 -0.01058890
L16: H -0.11474238 1.09437506 -0.00701566
L17: H 2.84647328 0.29911585 -0.00622338

### E006 — Fully transferred formic-acid dimer product configuration
- [geometry] job=formic_acid_dimer_ts_opt artifacts/inputs/formic_acid_dimer_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/inputs/formic_acid_dimer_ts_opt.xyz
L3: atom_count=10; for
...CONTENT_TRUNCATED...
-0.00360100
L14: O 1.31478600 -0.98915900 0.00625600
L15: O 1.08051300 1.24070200 -0.01058900
L16: H -0.11474200 1.09437500 -0.00701600
L17: H 2.84647300 0.29911600 -0.00622300
- [geometry] job=ORCA artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_
...CONTENT_TRUNCATED...
-0.00360122
L14: O 1.31478610 -0.98915888 0.00625562
L15: O 1.08051318 1.24070180 -0.01058890
L16: H -0.11474238 1.09437506 -0.00701566
L17: H 2.84647328 0.29911585 -0.00622338

### E007 — Endpoint atom mapping for NEB
- [geometry] job=formic_acid_dimer_ts_opt artifacts/inputs/formic_acid_dimer_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/inputs/formic_acid_dimer_ts_opt.xyz
L3: atom_coun
...CONTENT_TRUNCATED...
00
L14: O 1.31478600 -0.98915900 0.00625600
L15: O 1.08051300 1.24070200 -0.01058900
L16: H -0.11474200 1.09437500 -0.00701600
L17: H 2.84647300 0.29911600 -0.00622300
- [geometry] job=ORCA artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c
...CONTENT_TRUNCATED...
22
L14: O 1.31478610 -0.98915888 0.00625562
L15: O 1.08051318 1.24070180 -0.01058890
L16: H -0.11474238 1.09437506 -0.00701566
L17: H 2.84647328 0.29911585 -0.00622338

### E008 — Endpoint charge spin and geometry
- [geometry] job=formic_acid_dimer_ts_opt artifacts/inputs/formic_acid_dimer_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/inputs/formic_acid_dimer_ts_opt.xyz
L3: atom_count=10;
...CONTENT_TRUNCATED...
0360100
L14: O 1.31478600 -0.98915900 0.00625600
L15: O 1.08051300 1.24070200 -0.01058900
L16: H -0.11474200 1.09437500 -0.00701600
L17: H 2.84647300 0.29911600 -0.00622300
- [geometry] job=ORCA artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741a
...CONTENT_TRUNCATED...
0360122
L14: O 1.31478610 -0.98915888 0.00625562
L15: O 1.08051318 1.24070180 -0.01058890
L16: H -0.11474238 1.09437506 -0.00701566
L17: H 2.84647328 0.29911585 -0.00622338

### E009 — Reactant PBE0-D3(BJ) geometry optimization record
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.59, 86.10, 232.07, 232.28, 308.60, 517.69, 585.81,
...CONTENT_TRUNCATED...
W_L15287:      17       0.000451  -0.004688  -0.166719   0.1521
...CONTENT_TRUNCATED...
actant_opt normal=True artifacts/remote/submissions/sub_b9353505fd21/jobs/job_b9353505fd21_001/downloaded/ORCA.out#vibrational_frequencies@L25020:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 77.60, 177.60, 191.94, 222.02, 273.74, 304.68, 701.44, 74
...CONTENT_TRUNCATED...
W_L25114:      17      -0.037386  -0.000644  -0.169042   0.001561   0.151043   0.001440
L103: RAW_L25115:      18      -0.000438  -0.380697  -0.000119  -0.154115  -0.000187  -0.289256

### E010 — Product PBE0-D3(BJ) geometry optimization record
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.59, 86.10, 232.07, 232.28, 308.60, 517.69, 585.
...CONTENT_TRUNCATED...
5287:      17       0.000451  -0.004688  -0.16671
...CONTENT_TRUNCATED...
] job=reactant_opt normal=True artifacts/remote/submissions/sub_b9353505fd21/jobs/job_b9353505fd21_001/downloaded/ORCA.out#vibrational_frequencies@L25020:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 77.60, 177.60, 191.94, 222.02, 273.74, 304.68, 701.44
...CONTENT_TRUNCATED...
5114:      17      -0.037386  -0.000644  -0.169042   0.001561   0.151043   0.001440
L103: RAW_L25115:      18      -0.000438  -0.380697  -0.000119  -0.154115  -0.000187  -0.289256

### E011 — Reactant vibrational thermochemistry and frequency record
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.59, 86.10, 232.07, 232.28, 308.60,
...CONTENT_TRUNCATED...
7       0.00045
...CONTENT_TRUNCATED...
-0.260273
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_b9353505fd21/jobs/job_b9353505fd21_001/downloaded/ORCA.out#vibrational_frequencies@L25020:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 77.60, 177.60, 191.94, 222.02, 273.74, 30
...CONTENT_TRUNCATED...
7      -0.037386  -0.000644  -0.169042   0.001561   0.151043   0.001440
L103: RAW_L25115:      18      -0.000438  -0.380697  -0.000119  -0.154115  -0.000187  -0.289256

### E012 — NEB double-proton-transfer path calculation method
- [structured] job=neb_ci normal=True artifacts/remote/submissions/sub_5eb214adca38/jobs/job_5eb214adca38_001/downloaded/ORCA.out#neb_path@L468:15 ::
L9: RAW_L469: Energy                                    ....  -379.31306868 Eh
L10: RAW_L470: Max. abs. force                           ....  6.9983e-05 Eh/Bohr
L11: RAW_L471: 
L12:
...CONTENT_TRUNCATED...
AW_L548: [1789039933.151390] [node1461:256890:0]          parser.c:1911 UC
...CONTENT_TRUNCATED...
] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.59, 86.10, 232.07, 232.28, 308.60, 517.69, 585.81
...CONTENT_TRUNCATED...
L15287:      17       0.000451  -0.004688  -0.166719   0.152112   0.154978   0.000895
L103: RAW_L15288:      18       0.018425   0.000183   0.101367   0.178486  -0.000062  -0.260273

### E013 — NEB image count and convergence settings
- [orca_input] job=neb_ci normal=True artifacts/remote/submissions/sub_5eb214adca38/jobs/job_5eb214adca38_001/bundle/ORCA.inp:6 ::
L4: %neb
L5:   Product "formic_acid_dimer_product_opt.xyz"
L6:   NImages 8
L7:   Interpolation IDPP
L8: end
L9: * xyzfile 0 1 formic_acid_dimer_reactant_opt.xyz
- [orca_input] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/bundle/ORCA.inp:1 ::
L1: ! PBE0 D3BJ def2-TZVP RIJCOSX def2/J OptTS Freq TightOpt
L2: %maxcore 3000
L3: %pal nprocs 16 end
L4: %geom
L5:   Calc_Hess true
L6:   Trust 0.3
L7: end
L8: * xyzfile 0 1 formic_acid_dimer_ts_guess.xyz

### E014 — NEB path and climbing-image artifacts
- [structured] job=neb_ci normal=True artifacts/remote/submissions/sub_5eb214adca38/jobs/job_5eb214adca38_001/downloaded/ORCA.out#neb_path@L468:15 ::
L9: RAW_L469: Energy                                    ....  -379.31306868 Eh
L10: RAW_L470: Max. abs. force                           ....  6.9983e-05 Eh/Bohr
L11: R
...CONTENT_TRUNCATED...
039933.151390] [node1461:256890
...CONTENT_TRUNCATED...
s this warning)
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.59, 86.10, 232.07, 232.28, 308.60,
...CONTENT_TRUNCATED...
7       0.000451  -0.004688  -0.166719   0.152112   0.154978   0.000895
L103: RAW_L15288:      18       0.018425   0.000183   0.101367   0.178486  -0.000062  -0.260273

### E015 — NEB highest-energy image transition-state guess
- [structured] job=neb_ci normal=True artifacts/remote/submissions/sub_5eb214adca38/jobs/job_5eb214adca38_001/downloaded/ORCA.out#neb_path@L468:15 ::
L9: RAW_L469: Energy                                    ....  -379.31306868 Eh
L10: RAW_L470: Max. abs. force                           ....  6.9983e-05 Eh/Bohr
L11: RAW_L471:
...CONTENT_TRUNCATED...
8: [1789039933.151390] [node1461:256890:0]          par
...CONTENT_TRUNCATED...
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.59, 86.10, 232.07, 232.28, 308.60, 517.69,
...CONTENT_TRUNCATED...
:      17       0.000451  -0.004688  -0.166719   0.152112   0.154978   0.000895
L103: RAW_L15288:      18       0.018425   0.000183   0.101367   0.178486  -0.000062  -0.260273

### E016 — OptTS PBE0-D3(BJ) transition-state calculation record
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.59, 86.10, 232.07, 232.28, 308.60, 517.69, 585.81, 758.96
...CONTENT_TRUNCATED...
02: RAW_L15287:      17       0.000451  -0.004688  -0.166719   0.152112   0.154
...CONTENT_TRUNCATED...
normal=True artifacts/remote/submissions/sub_b9353505fd21/jobs/job_b9353505fd21_001/downloaded/ORCA.out#vibrational_frequencies@L25020:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 77.60, 177.60, 191.94, 222.02, 273.74, 304.68, 701.44, 740.50,
...CONTENT_TRUNCATED...
02: RAW_L25114:      17      -0.037386  -0.000644  -0.169042   0.001561   0.151043   0.001440
L103: RAW_L25115:      18      -0.000438  -0.380697  -0.000119  -0.154115  -0.000187  -0.289256

### E017 — Transition-state Hessian construction and update strategy
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.59, 86.10, 232.07, 232.28, 308.60,
...CONTENT_TRUNCATED...
7       0.0
...CONTENT_TRUNCATED...
-0.260273
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_b9353505fd21/jobs/job_b9353505fd21_001/downloaded/ORCA.out#vibrational_frequencies@L25020:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 77.60, 177.60, 191.94, 222.02, 273.74, 30
...CONTENT_TRUNCATED...
7      -0.037386  -0.000644  -0.169042   0.001561   0.151043   0.001440
L103: RAW_L25115:      18      -0.000438  -0.380697  -0.000119  -0.154115  -0.000187  -0.289256

### E018 — Optimized transition-state geometry candidate record
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.59, 86.10, 232.07, 232.28, 308.60, 517.69, 585.81, 7
...CONTENT_TRUNCATED...
AW_L15287:      17       0.000451  -0.004688  -0.166719   0.15
...CONTENT_TRUNCATED...
tant_opt normal=True artifacts/remote/submissions/sub_b9353505fd21/jobs/job_b9353505fd21_001/downloaded/ORCA.out#vibrational_frequencies@L25020:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 77.60, 177.60, 191.94, 222.02, 273.74, 304.68, 701.44, 740
...CONTENT_TRUNCATED...
AW_L25114:      17      -0.037386  -0.000644  -0.169042   0.001561   0.151043   0.001440
L103: RAW_L25115:      18      -0.000438  -0.380697  -0.000119  -0.154115  -0.000187  -0.289256

### E019 — Bidirectional IRC trajectory calculation setup
- [structured] job=irc normal=True artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA.out#irc_path@L1704:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/job
...CONTENT_TRUNCATED...
ually get cited in chemistry
...CONTENT_TRUNCATED...
he functionals or basis sets would not do anything.
- [structured] job=reactant/TS/IRC normal=True generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1:21 ::
L19: endpoint | energy_Eh | path
L20: IRC_F | -379.312818453019 | output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a3
...CONTENT_TRUNCATED...
oduct_xyz=output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_ca1d710b92e6/jobs/job_ca1d710b92e6_001/downloaded/ORCA.xyz

### E020 — IRC trajectory endpoint coverage records
- [structured] job=irc normal=True artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA.out#irc_path@L1704:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a9
...CONTENT_TRUNCATED...
asis sets usually get cited in chemistry papers
L108: RAW_L1804: G
...CONTENT_TRUNCATED...
sets would not do anything.
- [structured] job=reactant/TS/IRC normal=True generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1:21 ::
L19: endpoint | energy_Eh | path
L20: IRC_F | -379.312818453019 | output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/j
...CONTENT_TRUNCATED...
optimized_product_xyz=output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_ca1d710b92e6/jobs/job_ca1d710b92e6_001/downloaded/ORCA.xyz

### E021 — Transition-state imaginary vibrational mode analysis
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:8 ::
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out
L3: Job
...CONTENT_TRUNCATED...
:      17       0.000451  -0.004688
...CONTENT_TRUNCATED...
0.101367   0.178486  -0.000062  -0.260273
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:82 ::
L76: H      = −379.23438383 Eh
L77: G      = −379.27002278 Eh
L78: T·S    =   +0.03563894 Eh  (22.36 kcal/mol)
L79: Imaginary frequency: −1090.59 cm⁻¹  (exactly one → 1st-orde
...CONTENT_TRUNCATED...
529 Eh / 298.15 K = **−5.21 cal/(mol·K)** = **−21.8 J/(mol·K)**
L99: 
L100: Equivalently, T·ΔS‡ = −1.55 kcal/mol, so **ΔG‡ = ΔH‡ − T·ΔS‡ = 0.34 − (−1.55) = +1.89 kcal/mol** ✓.

### E022 — Double-proton-transfer normal-mode displacement character analysis
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8
...CONTENT_TRUNCATED...
7       0.0004
...CONTENT_TRUNCATED...
8425   0.000183   0.101367   0.178486  -0.000062  -0.260273
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:82 ::
L76: H      = −379.23438383 Eh
L77: G      = −379.27002278 Eh
L78: T·S    =   +0.03563894 Eh  (22.36 kcal/mol)
L79: Imaginary frequency: −1090.59 cm⁻¹  (exactly one →
...CONTENT_TRUNCATED...
298.15 K = **−5.21 cal/(mol·K)** = **−21.8 J/(mol·K)**
L99: 
L100: Equivalently, T·ΔS‡ = −1.55 kcal/mol, so **ΔG‡ = ΔH‡ − T·ΔS‡ = 0.34 − (−1.55) = +1.89 kcal/mol** ✓.

### E023 — IRC reactant-side endpoint connectivity record
- [structured] job=irc normal=True artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA.out#irc_path@L1704:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7
...CONTENT_TRUNCATED...
and basis sets usually get cited in chemistry papers
L108: RAW_L1804: Good! But
...CONTENT_TRUNCATED...
sets would not do anything.
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:59 ::
L55: ---
L56: 
L57: ### 3. Stationary points
L58: 
L59: #### Reactant = product (symmetric dimer, Ci)
L60: 
L61: ```
L62: E(el)  = −379.31306880 Eh
L63: ZPE    =   +0.07064684 Eh
L64
...CONTENT_TRUNCATED...
midpoint (O···H ≈ 1.12 Å), consistent with a concerted synchronous mechanism.
L83: 
L84: ---
L85: 
L86: ### 4. Activation parameters
L87: 
L88: Using ΔX‡ = X(TS) − X(minimum):
L89: 

### E024 — IRC product-side endpoint connectivity record
- [structured] job=irc normal=True artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA.out#irc_path@L1704:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341
...CONTENT_TRUNCATED...
is sets usually get cited in chemistry papers
L108: RAW_L180
...CONTENT_TRUNCATED...
nals or basis sets would not do anything.
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:59 ::
L55: ---
L56: 
L57: ### 3. Stationary points
L58: 
L59: #### Reactant = product (symmetric dimer, Ci)
L60: 
L61: ```
L62: E(el)  = −379.31306880 Eh
L63: ZPE    =   +0.07064684
...CONTENT_TRUNCATED...
nt (O···H ≈ 1.12 Å), consistent with a concerted synchronous mechanism.
L83: 
L84: ---
L85: 
L86: ### 4. Activation parameters
L87: 
L88: Using ΔX‡ = X(TS) − X(minimum):
L89: 

### E025 — IRC endpoint geometry and connectivity verification
- [structured] job=irc normal=True artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA.out#irc_path@L1704:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a
...CONTENT_TRUNCATED...
sets usually get cited in chemistry papers
L108
...CONTENT_TRUNCATED...
unctionals or basis sets would not do anything.
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:49 ::
L47: ```
L48: 
L49: All image separations were ~0.0002 Å and every image had the same energy (−379.31307 Eh). The NEB correctly reported "*path is strictly increasing in en
...CONTENT_TRUNCATED...
--
L56: 
L57: ### 3. Stationary points
L58: 
L59: #### Reactant = product (symmetric dimer, Ci)
L60: 
L61: ```
L62: E(el)  = −379.31306880 Eh
L63: ZPE    =   +0.07064684 Eh

### E026 — Reactant thermochemical quantity extraction records
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c
...CONTENT_TRUNCATED...
17       0.0004
...CONTENT_TRUNCATED...
0.000183   0.101367   0.178486  -0.000062  -0.260273
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:59 ::
L55: ---
L56: 
L57: ### 3. Stationary points
L58: 
L59: #### Reactant = product (symmetric dimer, Ci)
L60: 
L61: ```
L62: E(el)  = −379.31306880 Eh
L63: ZPE    =   +0.0
...CONTENT_TRUNCATED...
·H ≈ 1.12 Å), consistent with a concerted synchronous mechanism.
L83: 
L84: ---
L85: 
L86: ### 4. Activation parameters
L87: 
L88: Using ΔX‡ = X(TS) − X(minimum):
L89: 

### E027 — Transition-state thermochemical quantity extraction records
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1741ae2a/jo
...CONTENT_TRUNCATED...
5287:      17       0.000451  -0.004688  -0.1667
...CONTENT_TRUNCATED...
67   0.178486  -0.000062  -0.260273
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:49 ::
L47: ```
L48: 
L49: All image separations were ~0.0002 Å and every image had the same energy (−379.31307 Eh). The NEB correctly reported "*path is strictly increasing in energy*"
...CONTENT_TRUNCATED...
L55: ---
L56: 
L57: ### 3. Stationary points
L58: 
L59: #### Reactant = product (symmetric dimer, Ci)
L60: 
L61: ```
L62: E(el)  = −379.31306880 Eh
L63: ZPE    =   +0.07064684 Eh

### E028 — Activation free-energy difference calculation record
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1741ae2a/job
...CONTENT_TRUNCATED...
15287:      17       0.000451  -0.004688  -0.166719
...CONTENT_TRUNCATED...
0.178486  -0.000062  -0.260273
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:59 ::
L55: ---
L56: 
L57: ### 3. Stationary points
L58: 
L59: #### Reactant = product (symmetric dimer, Ci)
L60: 
L61: ```
L62: E(el)  = −379.31306880 Eh
L63: ZPE    =   +0.07064684 Eh
L
...CONTENT_TRUNCATED...
idpoint (O···H ≈ 1.12 Å), consistent with a concerted synchronous mechanism.
L83: 
L84: ---
L85: 
L86: ### 4. Activation parameters
L87: 
L88: Using ΔX‡ = X(TS) − X(minimum):
L89: 

### E029 — Activation enthalpy and entropy calculation
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1741ae2a
...CONTENT_TRUNCATED...
7:      17       0.000451  -0.004688  -0
...CONTENT_TRUNCATED...
101367   0.178486  -0.000062  -0.260273
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:82 ::
L76: H      = −379.23438383 Eh
L77: G      = −379.27002278 Eh
L78: T·S    =   +0.03563894 Eh  (22.36 kcal/mol)
L79: Imaginary frequency: −1090.59 cm⁻¹  (exactly one → 1st-order
...CONTENT_TRUNCATED...
7529 Eh / 298.15 K = **−5.21 cal/(mol·K)** = **−21.8 J/(mol·K)**
L99: 
L100: Equivalently, T·ΔS‡ = −1.55 kcal/mol, so **ΔG‡ = ΔH‡ − T·ΔS‡ = 0.34 − (−1.55) = +1.89 kcal/mol** ✓.

### E030 — Reaction-path and activation evidence synthesis
- [structured] job=ts_optts normal=True artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out#vibrational_frequencies@L15193:8 ::
L2: Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e
...CONTENT_TRUNCATED...
.000895
L103: RAW_L15288:      18       0.018425   0.000183   0.101367   0.178486  -0.000062  -0.260273
- [final_report] job= session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10:82 ::
L76: H      = −379.23438383 Eh
L77: G      = −379.27002278 Eh
L78: T·S    =   +0.03563894 Eh  (22.36 kcal/mol)
L79: Imaginary frequency: −1090.5
...CONTENT_TRUNCATED...
/(mol·K)** = **−21.8 J/(mol·K)**
L99: 
L100: Equivalently, T·ΔS‡ = −1.55 kcal/mol, so **ΔG‡ = ΔH‡ − T·ΔS‡ = 0.34 − (−1.55) = +1.89 kcal/mol** ✓.

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10
All calculations are complete and validated. Here is the final report.

---

# Double Proton Transfer in the Formic Acid Dimer
## NEB → OPTTS → IRC Workflow · PBE0-D3(BJ)/def2-TZVP · ORCA 6.0.0

### Executive summary

The double proton transfer in the cyclic formic acid dimer was characterized at the **PBE0-D3(BJ)/def2-TZVP** level (RIJCOSX, def2/J). The process is a **degenerate, concerted (synchronous) rearrangement**: the "reactant" (symmetric Ci dimer) and the "fully transferred" product are the *same* molecule, related by a C₂ rotation — transferring both hydroxyl protons maps the dimer onto itself. A single symmetric transition state (both protons at their O···O hydrogen-bond midpoints) connects the two equivalent minima.

| Activation quantity | Value |
|---|---|
| **ΔE‡** (electronic) | **+4.53 kcal/mol** |
| **ΔH‡** (298.15 K) | **+0.34 kcal/mol** |
| **ΔG‡** (298.15 K) | **+1.89 kcal/mol** |
| **ΔS‡** (298.15 K) | **−5.2 cal/(mol·K)** (−21.8 J/(mol·K)) |

The large zero-point correction (ΔZPE ≈ −3.65 kcal/mol, from softening of the two O–H stretches) reduces the electronic barrier substantially, yielding a small enthalpic barrier characteristic of light-atom (proton) transfer where tunneling/zero-point effects dominate.

---

### 1. Workflow

| Step | Calculation | Result |
|---|---|---|
| 1 | Reactant optimization + analytic frequency | Symmetric Ci dimer, true minimum (24 real modes) |
| 2 | Product optimization | Collapsed to the **same** symm
...CONTENT_TRUNCATED...
hat is immaterial at the reported precision.
- **Ideal-gas RRHO:** thermochemistry uses the standard ideal-gas rigid-rotor/harmonic-oscillator approximation (Quasi-RRHO, Grimme, cutoff 1 cm⁻¹). The two low-frequency intermolecular librations (77–305 cm⁻¹) are treated as harmonic vibrations.
- **Tunneling not included:** the reported barrier is a classical/quasi-thermodynamic quantity; proton tunneling would further lower the effective low-temperature rate.

---

### Artifacts (run `candidate_run_formic_acid_dimer_20260910_184920_bed36a61`)

- `inputs/reactant_opt.inp`, `inputs/product_opt.inp`, `inputs/neb_ci.inp`, `inputs/ts_optts.inp`, `inputs/irc.inp`
- Optimized geometries: reactant (`formic_acid_dimer_reactant_opt.xyz`), TS (`formic_acid_dimer_ts_opt.xyz`)
- Parsed outputs: `ORCA_7bfdaea1a6` (reactant Opt+Freq), `ORCA_27f360e2b1` (product Opt), `ORCA_5cdf45ecea` (NEB-CI), `ORCA_fab5310587` (OPTTS+Freq), `ORCA_727202a89c` (IRC)
- Images: `images/reactant_minimum_optimized_structure_avogadro.png`, `images/transition_state_optimized_structure_avogadro.png`

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/images/reactant_minimum_optimized_structure_avogadro.png

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/images/transition_state_optimized_structure_avogadro.png
