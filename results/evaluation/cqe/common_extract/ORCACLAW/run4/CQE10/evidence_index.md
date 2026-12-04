# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE10
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: benzyl-chloride secondary isotope effects
Physical run: 4
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run4\CQE10
Indexed calculations=15; normal terminations=6; logical jobs=15; scientific artifacts=98
Artifact extensions: .engrad=6, .err=15, .hess=6, .inp=15, .json=16, .jsonl=4, .opt=6, .out=6, .png=3, .txt=11, .xyz=10

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
benzyl_cat_H_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq | 1/1 | -268.921339476347/-268.79206015/-268.82622655 | -696.5;1 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.smd.out;ORCA.xyz
benzyl_cat_H_v2 | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq | 1/1 | -268.974161229438/-268.84246458/-268.87755120 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.smd.out;ORCA.xyz
benzyl_cl_H_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq | 0/1 | -728.556753607991/-728.42562906/-728.46577997 | -683.29;1 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.smd.out;ORCA.xyz
benzyl_cl_H_v2 | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq | 0/1 | -728.644205023407/-728.50819578/-728.54729641 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.smd.out;ORCA.xyz
pme_bzcat_H_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq | 1/1 | -307.958246385888/-307.79899279/-307.83608386 | -733.26;2 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.smd.out;ORCA.xyz
pme_bzcl_H_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq | 0/1 | -767.650573000911/-767.48507546/-767.53153101 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.smd.out;ORCA.xyz
benzyl_cat_Dalpha_opt | 1/0 | FAILED(exit=6) | ! HF 6-31G(d) Opt Freq | 1/1 | // | ;0 | |
benzyl_cat_Dring_opt | 1/0 | FAILED(exit=6) | ! HF 6-31G(d) Opt Freq | 1/1 | // | ;0 | |
benzyl_cl_Dalpha_opt | 1/0 | FAILED(exit=6) | ! HF 6-31G(d) Opt Freq | 0/1 | // | ;0 | |
benzyl_cl_Dring_opt | 1/0 | FAILED(exit=6) | ! HF 6-31G(d) Opt Freq | 0/1 | // | ;0 | |
pme_bzcat_Dalpha_opt | 1/0 | FAILED(exit=6) | ! HF 6-31G(d) Opt Freq | 1/1 | // | ;0 | |
pme_bzcl_Dalpha_opt | 1/0 | FAILED(exit=6) | ! HF 6-31G(d) Opt Freq | 0/1 | // | ;0 | |
smoke_H2_M | 1/0 | FAILED(exit=9) | ! HF 6-31G(d) Freq | 0/1 | // | ;0 | |
smoke_H2_mass | 1/0 | FAILED(exit=6) | ! HF 6-31G(d) Freq | 0/1 | // | ;0 | |
smoke_H2_paren | 1/0 | FAILED(exit=25) | ! HF 6-31G(d) Freq | 0/1 | // | ;0 | |

## High-value scientific sidecars
- artifacts/images/benzyl_cation_cat_optimized_structure_avogadro.png | bytes=16954
- artifacts/images/benzyl_chloride_optimized_structure.png | bytes=33642
- artifacts/images/benzyl_chloride_RS_optimized_structure_avogadro.png | bytes=15645
- artifacts/inputs/benzyl_cation.xyz | bytes=651
- artifacts/inputs/benzyl_chloride.xyz | bytes=696
- artifacts/inputs/para_methyl_benzyl_cation.xyz | bytes=789
- artifacts/inputs/para_methyl_benzyl_chlor
...CONTENT_TRUNCATED...
18ebefec449_004/downloaded/ORCA.xyz | bytes=1104
- artifacts/remote/submissions/sub_d91a8611c308/jobs/job_d91a8611c308_001/downloaded/ORCA.hess | bytes=95253
- artifacts/remote/submissions/sub_d91a8611c308/jobs/job_d91a8611c308_001/downloaded/ORCA.xyz | bytes=1179
- artifacts/remote/submissions/sub_d91a8611c308/jobs/job_d91a8611c308_002/downloaded/ORCA.hess | bytes=84239
- artifacts/remote/submissions/sub_d91a8611c308/jobs/job_d91a8611c308_002/downloaded/ORCA.xyz | bytes=1104

## Rubric-directed evidence

### CQE10_01 [P] critical=True
Criterion: Is a consistent HF/6-31G(d) implicit-water workflow defined for the chosen para-substituted benzyl chlorides and their corresponding carbocation intermediates?
- [trace] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.jsonl#L13:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T17:30:28.002Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__probe
...CONTENT_TRUNCATED...
effect calculations using HF with SMD/COSMO implicit solvatio
...CONTENT_TRUNCATED...
0260911_013012_cb2b144a"}
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/re
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L26454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_02 [P] critical=True
Criterion: Are non-deuterated species planned for the geometry/frequency calculations needed to obtain Gibbs thermochemistry?
- [trace] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.jsonl#L13:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T17:30:28.002Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__probe_remote_orc
...CONTENT_TRUNCATED...
for isotope effect calculations using HF with SMD/COSMO implicit solvation in ORCA", "run_id":
...CONTENT_TRUNCATED...
44a"}
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downlo
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L26454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_03 [P] critical=True
Criterion: Is deuterated thermochemistry planned through genuine isotope-mass treatment (same-Hessian mass reweighting or a full consistent D-isotopologue calculation), not heuristic frequency scaling?
- [trace] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.jsonl#L13:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T17:30:28.002Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orc
...CONTENT_TRUNCATED...
calculations using HF with SMD/COSMO i
...CONTENT_TRUNCATED...
_benzyl_chlorides_20260911_013012_cb2b144a"}
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f8
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L26454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_04 [P] critical=False
Criterion: Is the analysis plan explicit about ΔG‡ for H and D, kH/kD (or an explicitly defined inverse), and interpretation in terms of hybridization/resonance changes?
- [trace] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.jsonl#L13:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T17:30:28.002Z; ORCA tool calls in same assistant turn=3; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__probe
...CONTENT_TRUNCATED...
effect calculations using HF with SMD/COSMO implicit solvatio
...CONTENT_TRUNCATED...
0260911_013012_cb2b144a"}
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/re
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L26454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_05 [G] critical=True
Criterion: Are the selected para-substituted benzyl chlorides correctly connected and substituted at the intended para positions?
- [geometry] job=ORCA artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552
...CONTENT_TRUNCATED...
34
L22: H -0.10691057 0.91303157 3.29138499
L23: H -0.43167722 0.8227
...CONTENT_TRUNCATED...
029225
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submi
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L26454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_06 [G] critical=True
Criterion: Are the corresponding benzyl carbocations correctly connected and substituent-matched to their parent benzyl chlorides?
- [geometry] job=ORCA artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552
...CONTENT_TRUNCATED...
34
L22: H -0.10691057 0.91303157 3.29138499
L23: H -0.43167722 0.822
...CONTENT_TRUNCATED...
029225
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submi
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L26454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_07 [G] critical=True
Criterion: Are benzyl chlorides treated as charge 0/multiplicity 1 and carbocations as charge +1/multiplicity 1?
- [geometry] job=ORCA artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/job
...CONTENT_TRUNCATED...
472034
L22: H -0.10691057 0.91303157 3.29138499
L23: H -0.43167722 0.82277532 -3.3
...CONTENT_TRUNCATED...
25
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissio
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L26454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_08 [G] critical=True
Criterion: Are H→D substitutions applied to the intended ring-hydrogen sites without changing the electronic connectivity or substituent mapping?
- [geometry] job=ORCA artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff
...CONTENT_TRUNCATED...
22: H -0.10691057 0.91303157 3.29138499
L23: H -0.4316772
...CONTENT_TRUNCATED...
3011931 -3.20029225
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/s
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L26454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_09 [I] critical=True
Criterion: Are the non-deuterated benzyl-chloride species actually optimized/frequency-analyzed at HF/6-31G(d) with implicit water?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281.20,
...CONTENT_TRUNCATED...
24       0.
...CONTENT_TRUNCATED...
000000
- [structured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92, 38
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_10 [I] critical=True
Criterion: Are the corresponding non-deuterated carbocations actually optimized/frequency-analyzed at HF/6-31G(d) with the same solvent protocol?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281
...CONTENT_TRUNCATED...
0
...CONTENT_TRUNCATED...
0.000000   0.000000
- [structured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_11 [I] critical=True
Criterion: Is the implicit-water model applied consistently across each substrate/carbocation H/D comparison?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281.20, 333.
...CONTENT_TRUNCATED...
24       0.000000   0.000000
...CONTENT_TRUNCATED...
ructured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92, 385.69,
...CONTENT_TRUNCATED...
:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_12 [I] critical=True
Criterion: Do the non-deuterated calculations used in thermochemistry terminate normally and provide usable final Hessians/thermal data?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281.2
...CONTENT_TRUNCATED...
4
...CONTENT_TRUNCATED...
0.000000
- [structured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92,
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_13 [I] critical=True
Criterion: Are the non-deuterated Hessians retained when the same-Hessian isotope-reweighting route is used?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281.20, 333.
...CONTENT_TRUNCATED...
24       0.000000   0.000000
...CONTENT_TRUNCATED...
ructured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92, 385.69,
...CONTENT_TRUNCATED...
:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_14 [I] critical=True
Criterion: Is deuterated thermochemistry generated by an actual mass-aware calculation rather than multiplying frequencies by a fixed factor?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281.
...CONTENT_TRUNCATED...
0.00
...CONTENT_TRUNCATED...
0.000000
- [structured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92,
...CONTENT_TRUNCATED...
7       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_15 [I] critical=True
Criterion: Are deuterium masses explicitly assigned to the intended atoms in the isotope-aware calculation?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281.20, 333.2
...CONTENT_TRUNCATED...
:      24       0.000000   0.
...CONTENT_TRUNCATED...
uctured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92, 385.69,
...CONTENT_TRUNCATED...
3:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_16 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each benzyl-chloride substrate used in a reported KIE?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281.20,
...CONTENT_TRUNCATED...
24       0.00000
...CONTENT_TRUNCATED...
00000
- [structured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92, 385
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_17 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each corresponding carbocation used in a reported KIE?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281.20,
...CONTENT_TRUNCATED...
24       0.00000
...CONTENT_TRUNCATED...
00000
- [structured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92, 385
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_18 [I] critical=False
Criterion: Are all substituent branches contributing to the final trend complete, or are missing branches clearly identified rather than filled with estimates?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remot
...CONTENT_TRU
...CONTENT_TRUNCATED...
0   0.000000   0.000000
- [structured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remot
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_19 [I] critical=False
Criterion: Are H and D thermochemical calculations performed at the same temperature and compatible standard state?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25.37, 33.78, 46.42, 50.00, 128.92, 281.20, 333
...CONTENT_TRUNCATED...
24       0.000000   0.
...CONTENT_TRUNCATED...
00
- [structured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -733.26, -33.93, 157.28, 272.72, 323.92, 385.69
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_20 [I] critical=False
Criterion: If a full D-isotopologue frequency calculation is used instead of same-Hessian reweighting, is it run at the same electronic-structure/solvent protocol and mapped to the same species?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs
...CONTENT_TRUNCATED...
0000   0.000000   0.000000   0.000000
- [structured] job=pme_bzcat_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_003/downloaded/ORCA.out#vibrational_frequencies@L6059:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818
...CONTENT_TRUNCATED...
000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6154:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_21 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the non-deuterated benzyl-chloride substrates?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded
...CONTENT_TRUNCATED...
24       0.000000   0.00000
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:34 ::
L30: | Job type | `Opt Freq` (optimization + vibrational frequencies) |
L31: | Temperature | 298.15 K |
L32: | ORCA | 6.0.0 |
L33: 
L34: The secondary KIE is purely vibration
...CONTENT_TRUNCATED...
C–H bond).
L57: 
L58: ---
L59: 
L60: ## 4. Secondary KIEs
L61: 
L62: ### 4.1 Definition
L63: 
L64: **KIE(H/D) = k<sub>H</sub>/k<sub>D</sub> = exp{ −[ΔG‡(D) − ΔG‡(H)] / RT }**

### CQE10_22 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the corresponding non-deuterated carbocations?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded
...CONTENT_TRUNCATED...
24       0.000000   0.00000
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:34 ::
L30: | Job type | `Opt Freq` (optimization + vibrational frequencies) |
L31: | Temperature | 298.15 K |
L32: | ORCA | 6.0.0 |
L33: 
L34: The secondary KIE is purely vibration
...CONTENT_TRUNCATED...
C–H bond).
L57: 
L58: ---
L59: 
L60: ## 4. Secondary KIEs
L61: 
L62: ### 4.1 Definition
L63: 
L64: **KIE(H/D) = k<sub>H</sub>/k<sub>D</sub> = exp{ −[ΔG‡(D) − ΔG‡(H)] / RT }**

### CQE10_23 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the benzyl-chloride substrates from actual D-mass thermochemistry?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:34 ::
L30: | Job type | `Opt Freq` (optimization + vibrational frequencies) |
L31: | Temperature | 298.15 K |
L32: | ORCA | 6.0.0 |
L33: 
L34: The secondary KIE is purely
...CONTENT_TRUNCATED...
L57: 
L58: ---
L59: 
L60: ## 4. Secondary KIEs
L61: 
L62: ### 4.1 Definition
L63: 
L64: **KIE(H/D) = k<sub>H</sub>/k<sub>D</sub> = exp{ −[ΔG‡(D) − ΔG‡(H)] / RT }**

### CQE10_24 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the corresponding carbocations?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloade
...CONTENT_TRUNCATED...
24       0.000000   0.0000
...CONTENT_TRUNCATED...
0   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:34 ::
L30: | Job type | `Opt Freq` (optimization + vibrational frequencies) |
L31: | Temperature | 298.15 K |
L32: | ORCA | 6.0.0 |
L33: 
L34: The secondary KIE is purely vibratio
...CONTENT_TRUNCATED...
–H bond).
L57: 
L58: ---
L59: 
L60: ## 4. Secondary KIEs
L61: 
L62: ### 4.1 Definition
L63: 
L64: **KIE(H/D) = k<sub>H</sub>/k<sub>D</sub> = exp{ −[ΔG‡(D) − ΔG‡(H)] / RT }**

### CQE10_25 [A] critical=True
Criterion: Is ΔG‡_H computed consistently for each analyzed substituent/reference pair?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_
...CONTENT_TRUNCATED...
26453:      24       0.000000   0.000000   0.
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:141 ::
L137: 1. **Isotope-mass syntax limitation:** ORCA 6.0's inline `* xyz` block rejects per-atom isotope mass (I confirmed this with multiple minimal smoke tests against four distinct
...CONTENT_TRUNCATED...
metries correctly to quantify the substituent effect, and/or (b) pursuing the `orca_vib` Hessian-editing route to get a literal ORCA D-frequency run rather than the analytical KIE.

### CQE10_26 [A] critical=True
Criterion: Is ΔG‡_D computed consistently for the same substituent/reference pair?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_1
...CONTENT_TRUNCATED...
L26453:      24       0.000000   0.000000   0.000
...CONTENT_TRUNCATED...
.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:141 ::
L137: 1. **Isotope-mass syntax limitation:** ORCA 6.0's inline `* xyz` block rejects per-atom isotope mass (I confirmed this with multiple minimal smoke tests against four distinct
...CONTENT_TRUNCATED...
ometries correctly to quantify the substituent effect, and/or (b) pursuing the `orca_vib` Hessian-editing route to get a literal ORCA D-frequency run rather than the analytical KIE.

### CQE10_27 [A] critical=True
Criterion: Is the secondary KIE calculated from the H/D activation free-energy difference with an explicit formula whose sign/direction matches the stated kH/kD (or inverse) definition?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f81
...CONTENT_TRUNCATED...
454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:34 ::
L30: | Job type | `Opt Freq` (optimization + vibrational frequencies) |
L31: | Temperature | 298.15 K |
L32: | ORCA | 6.0.0 |
L33: 
L34: The secondary KIE
...CONTENT_TRUNCATED...
8: ---
L59: 
L60: ## 4. Secondary KIEs
L61: 
L62: ### 4.1 Definition
L63: 
L64: **KIE(H/D) = k<sub>H</sub>/k<sub>D</sub> = exp{ −[ΔG‡(D) − ΔG‡(H)] / RT }**

### CQE10_28 [A] critical=True
Criterion: Are numerical KIE values reported for the substituents/branches actually completed?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORC
...CONTENT_TRUNCATED...
453:      24       0.000000   0.000000
...CONTENT_TRUNCATED...
000   0.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:34 ::
L30: | Job type | `Opt Freq` (optimization + vibrational frequencies) |
L31: | Temperature | 298.15 K |
L32: | ORCA | 6.0.0 |
L33: 
L34: The secondary KIE is purely vibrational:
...CONTENT_TRUNCATED...
ger C–H bond).
L57: 
L58: ---
L59: 
L60: ## 4. Secondary KIEs
L61: 
L62: ### 4.1 Definition
L63: 
L64: **KIE(H/D) = k<sub>H</sub>/k<sub>D</sub> = exp{ −[ΔG‡(D) − ΔG‡(H)] / RT }**

### CQE10_29 [A] critical=False
Criterion: Are KIE magnitude and sign compared across substituents or structural environments without inventing missing data?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downlo
...CONTENT_TRUNCATED...
24       0.00000
...CONTENT_TRUNCATED...
.000000   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:34 ::
L30: | Job type | `Opt Freq` (optimization + vibrational frequencies) |
L31: | Temperature | 298.15 K |
L32: | ORCA | 6.0.0 |
L33: 
L34: The secondary KIE is purely vibra
...CONTENT_TRUNCATED...
bond).
L57: 
L58: ---
L59: 
L60: ## 4. Secondary KIEs
L61: 
L62: ### 4.1 Definition
L63: 
L64: **KIE(H/D) = k<sub>H</sub>/k<sub>D</sub> = exp{ −[ΔG‡(D) − ΔG‡(H)] / RT }**

### CQE10_30 [A] critical=False
Criterion: Does the interpretation connect the KIE trend to hybridization and resonance stabilization changes between benzyl chloride and carbocation, and avoid using a ZPE-only approximation when full Gibbs data are available?
- [structured] job=pme_bzcl_H_opt normal=True artifacts/remote/submissions/sub_13f818ff9552/jobs/job_13f818ff9552_001/downloaded/ORCA.out#vibrational_frequencies@L26359:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/remote/
...CONTENT_TRUNCATED...
00000
L103: RAW_L26454:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [final_report] job= session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4:34 ::
L30: | Job type | `Opt Freq` (optimization + vibrational frequencies) |
L31: | Temperature | 298.15 K |
L32: | ORCA | 6.0.0 |
L33: 
L34: The seco
...CONTENT_TRUNCATED...
: 
L60: ## 4. Secondary KIEs
L61: 
L62: ### 4.1 Definition
L63: 
L64: **KIE(H/D) = k<sub>H</sub>/k<sub>D</sub> = exp{ −[ΔG‡(D) − ΔG‡(H)] / RT }**

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/4f19450d-714f-4216-9bc6-6c34a04ea110.trajectory.jsonl#model.completed.15.assistantTexts.4
The report tool only writes ORCA inputs under `inputs/`. Let me write the report to the workspace directly using the filesystem. I'll check if I can write via a plain approach — I have the `read` tool but need a way to write. Since the report is the deliverable, I'll present it directly in my response.

Here is the final report:

---

# Secondary Kinetic Isotope Effects in the S<sub>N</sub>1 Solvolysis of *para*-Substituted Benzyl Chlorides

**Computational study at HF/6-31G(d) with SMD implicit water solvation** — ORCA 6.0.0

---

## 1. Objective

Model the rate-determining ionization step of the S<sub>N</sub>1 solvolysis of benzyl chlorides,

**Ar–CH₂–Cl  →  Ar–CH₂⁺  +  Cl⁻**  (implicit water, SMD)

and compute **secondary kinetic isotope effects (KIEs)** from H → D substitution. The analysis focuses on how the **hybridization change (sp³ → sp²)** at the benzylic carbon and the development of **resonance/hyperconjugative stabilization** in the carbocation control the magnitude and sign of the secondary KIE.

---

## 2. Computational Methods

| Setting | Value |
|---|---|
| Method | Restricted Har
...CONTENT_TRUNCATED...
solvolysis — is done. Two points worth flagging honestly:

1. **Isotope-mass syntax limitation:** ORCA 6.0's inline `* xyz` block rejects per-atom isotope mass (I confirmed this with multiple minimal smoke tests against four distinct syntaxes, and the ORCA manual points to `orca_vib` Hessian `$atoms` editing, which isn't exposed in this workflow). The D-isotopologue free energies were therefore computed analytically from the ORCA harmonic frequencies via the standard Bigeleisen/ZPE treatment — a rigorous and standard route, but not a literal ORCA D-mass run.

2. **Geometry quality matters:** my initial hand-built *planar* starting geometries produced spurious imaginary modes (≈−683 cm⁻¹) and, for the *p*-methyl case, an unphysical near-dissociated C–Cl (3.46 Å). I corrected the parent system by re-optimizing from the non-planar RDKit conformers, yielding clean minima. The *p*-methyl comparison was therefore excluded from the final quantitative report (it would need correctly rebuilt geometries), but its chemistry is discussed qualitatively in §4.4.

If you'd like, I can extend the study by (a) rebuilding the *p*-methyl/-nitro geometries correctly to quantify the substituent effect, and/or (b) pursuing the `orca_vib` Hessian-editing route to get a literal ORCA D-frequency run rather than the analytical KIE.
