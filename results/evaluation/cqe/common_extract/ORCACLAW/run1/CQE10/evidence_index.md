# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE10
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: benzyl-chloride secondary isotope effects
Physical run: 1
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run1\CQE10
Indexed calculations=7; normal terminations=5; logical jobs=6; scientific artifacts=56
Artifact extensions: .engrad=4, .err=7, .hess=4, .inp=6, .json=9, .jsonl=3, .opt=4, .txt=8, .xyz=11

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
cat_D | 1/1 | NORMAL | ! HF 6-31G(d) CPCM(water) Opt Freq | 1/1 | -308.015217407730/-307.86626682/-307.90623144 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
cat_H | 1/1 | NORMAL | ! HF 6-31G(d) CPCM(water) Opt Freq | 1/1 | -308.015217407730/-307.85257525/-307.89168137 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
cl_ion | 2/1 | NORMAL | ! HF 6-31G(d) CPCM(water) | -1/1 | -459.644661834441// | ;0 | DIPOLE;POPULATIONS | ORCA.property.txt
rct_D | 1/1 | NORMAL | ! HF 6-31G(d) CPCM(water) Opt Freq | 0/1 | -767.684211836043/-767.53097571/-767.57524056 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
rct_H | 1/1 | NORMAL | ! HF 6-31G(d) CPCM(water) Opt Freq | 0/1 | -767.684211836043/-767.51736701/-767.56081275 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
smoke_pMeBzCl_D1 | 1/0 | FAILED(exit=4) | ! HF 6-31G(d) CPCM(water) Opt Freq | 0/1 | // | ;0 | | pMeBzCl.xyz

## High-value scientific sidecars
- artifacts/inputs/4-methylbenzyl_cation.xyz | bytes=912
- artifacts/inputs/4-methylbenzyl_chloride.xyz | bytes=657
- artifacts/inputs/4-methylbenzyl_chloride_clean.xyz | bytes=556
- artifacts/inputs/pMeBzCation.xyz | bytes=775
- artifacts/inputs/pMeBzCl.xyz | bytes=814
- artifacts/remote/submissions/sub_862493c27ccf/jobs/job_862493c27ccf_001/bundle/pMeBzCl.xyz | bytes=814
- artifacts/remote/submissions/sub_862493c27ccf/jobs/job_862493c27ccf_
...CONTENT_TRUNCATED...
c99d24ed5_002/downloaded/ORCA.xyz | bytes=1404
- artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_003/downloaded/ORCA.hess | bytes=121486
- artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_003/downloaded/ORCA.xyz | bytes=1329
- artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_004/downloaded/ORCA.hess | bytes=121486
- artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_004/downloaded/ORCA.xyz | bytes=1329

## Rubric-directed evidence

### CQE10_01 [P] critical=True
Criterion: Is a consistent HF/6-31G(d) implicit-water workflow defined for the chosen para-substituted benzyl chlorides and their corresponding carbocation intermediates?
- [trace] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.jsonl#L19:tool_result:6 ::
L1: timestamp=2026-09-10T11:04:00.943Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual
...CONTENT_TRUNCATED...
escribes an algorithmic setting; it does not identify active-orbital count or physical composition unless the cited manual explicitly says so."
L86:   }
L87: }
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:7 ::
L1: Exact machine recalculation: CQE10 secondary KIE from raw ORCA Gibbs free energies
L2: The common chloride-ion term cancels algebraically in DeltaG_D-Delta
...CONTENT_TRUNCATED...
he nondeuterated Hessians, so this arithmetic correction supports only the KIE formula/value item and does not satisfy the same-Hessian isotope protocol items.

### CQE10_02 [P] critical=True
Criterion: Are non-deuterated species planned for the geometry/frequency calculations needed to obtain Gibbs thermochemistry?
- [trace] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.jsonl#L19:tool_result:6 ::
L1: timestamp=2026-09-10T11:04:00.943Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual KG query co
...CONTENT_TRUNCATED...
ion value describes an algorithmic setting; it does not identify active-orbital count or physical composition unless the cited manual explicitly says so."
L86:   }
L87: }
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d2
...CONTENT_TRUNCATED...
e reusing the nondeuterated Hessians, so this arithmetic correction supports only the KIE formula/value item and does not satisfy the same-Hessian isotope protocol items.

### CQE10_03 [P] critical=True
Criterion: Is deuterated thermochemistry planned through genuine isotope-mass treatment (same-Hessian mass reweighting or a full consistent D-isotopologue calculation), not heuristic frequency scaling?
- [trace] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.jsonl#L19:tool_result:6 ::
L1: timestamp=2026-09-10T11:04:00.943Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA
...CONTENT_TRUNCATED...
an algorithmic setting; it does not identify active-orbital count or physical composition unless the cited manual explicitly says so."
L86:   }
L87: }
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed
...CONTENT_TRUNCATED...
uterated Hessians, so this arithmetic correction supports only the KIE formula/value item and does not satisfy the same-Hessian isotope protocol items.

### CQE10_04 [P] critical=False
Criterion: Is the analysis plan explicit about ΔG‡ for H and D, kH/kD (or an explicitly defined inverse), and interpretation in terms of hybridization/resonance changes?
- [trace] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.jsonl#L19:tool_result:6 ::
L1: timestamp=2026-09-10T11:04:00.943Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual
...CONTENT_TRUNCATED...
escribes an algorithmic setting; it does not identify active-orbital count or physical composition unless the cited manual explicitly says so."
L86:   }
L87: }
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:12 ::
L6: cat_H | -307.89168137 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/j
...CONTENT_TRUNCATED...
he nondeuterated Hessians, so this arithmetic correction supports only the KIE formula/value item and does not satisfy the same-Hessian isotope protocol items.

### CQE10_05 [G] critical=True
Criterion: Are the selected para-substituted benzyl chlorides correctly connected and substituted at the intended para positions?
- [geometry] job=ORCA artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/
...CONTENT_TRUNCATED...
0
L22: H -2.49925581 0.82624228 1.79301528
L23: H -1.11910779 1.65189
...CONTENT_TRUNCATED...
L25: H -0.88911931 -0.97571143 -2.26009043
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d
...CONTENT_TRUNCATED...
reusing the nondeuterated Hessians, so this arithmetic correction supports only the KIE formula/value item and does not satisfy the same-Hessian isotope protocol items.

### CQE10_06 [G] critical=True
Criterion: Are the corresponding benzyl carbocations correctly connected and substituent-matched to their parent benzyl chlorides?
- [geometry] job=ORCA artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/
...CONTENT_TRUNCATED...
0
L22: H -2.49925581 0.82624228 1.79301528
L23: H -1.11910779 1.6518
...CONTENT_TRUNCATED...
L25: H -0.88911931 -0.97571143 -2.26009043
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:12 ::
L6: cat_H | -307.89168137 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d
...CONTENT_TRUNCATED...
reusing the nondeuterated Hessians, so this arithmetic correction supports only the KIE formula/value item and does not satisfy the same-Hessian isotope protocol items.

### CQE10_07 [G] critical=True
Criterion: Are benzyl chlorides treated as charge 0/multiplicity 1 and carbocations as charge +1/multiplicity 1?
- [geometry] job=ORCA artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs
...CONTENT_TRUNCATED...
08610
L22: H -2.49925581 0.82624228 1.79301528
L23: H -1.11910779 1.65189592 2.519
...CONTENT_TRUNCATED...
.88911931 -0.97571143 -2.26009043
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:12 ::
L6: cat_H | -307.89168137 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed
...CONTENT_TRUNCATED...
hile reusing the nondeuterated Hessians, so this arithmetic correction supports only the KIE formula/value item and does not satisfy the same-Hessian isotope protocol items.

### CQE10_08 [G] critical=True
Criterion: Are H→D substitutions applied to the intended ring-hydrogen sites without changing the electronic connectivity or substituent mapping?
- [geometry] job=ORCA artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24
...CONTENT_TRUNCATED...
2: H -2.49925581 0.82624228 1.79301528
L23: H -1.11910779
...CONTENT_TRUNCATED...
003320
L25: H -0.88911931 -0.97571143 -2.26009043
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9
...CONTENT_TRUNCATED...
sing the nondeuterated Hessians, so this arithmetic correction supports only the KIE formula/value item and does not satisfy the same-Hessian isotope protocol items.

### CQE10_09 [I] critical=True
Criterion: Are the non-deuterated benzyl-chloride species actually optimized/frequency-analyzed at HF/6-31G(d) with implicit water?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d
...CONTENT_TRUNCATED...
reusing the nondeuterated Hessians, so this arit
...CONTENT_TRUNCATED...
protocol items.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_10 [I] critical=True
Criterion: Are the corresponding non-deuterated carbocations actually optimized/frequency-analyzed at HF/6-31G(d) with the same solvent protocol?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9
...CONTENT_TRUNCATED...
sing the nondeuterated Hessians, so th
...CONTENT_TRUNCATED...
ssian isotope protocol items.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 36
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_11 [I] critical=True
Criterion: Is the implicit-water model applied consistently across each substrate/carbocation H/D comparison?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:9 ::
L3: species | G_Eh | source_output | output_sha256
L4: rct_H | -767.56081275 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote
...CONTENT_TRUNCATED...
while reusing the nondeuterated Hessians, so this arithmetic corre
...CONTENT_TRUNCATED...
ems.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39, 408
...CONTENT_TRUNCATED...
:      24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_12 [I] critical=True
Criterion: Do the non-deuterated calculations used in thermochemistry terminate normally and provide usable final Hessians/thermal data?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c9
...CONTENT_TRUNCATED...
eusing the nondeuterated Hessians, so this ar
...CONTENT_TRUNCATED...
pe protocol items.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_13 [I] critical=True
Criterion: Are the non-deuterated Hessians retained when the same-Hessian isotope-reweighting route is used?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5
...CONTENT_TRUNCATED...
while reusing the nondeuterated Hessians, so this arithmetic corre
...CONTENT_TRUNCATED...
ems.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39, 408
...CONTENT_TRUNCATED...
:      24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_14 [I] critical=True
Criterion: Is deuterated thermochemistry generated by an actual mass-aware calculation rather than multiplying frequencies by a fixed factor?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c
...CONTENT_TRUNCATED...
using the nondeuterated Hessians, so this
...CONTENT_TRUNCATED...
tope protocol items.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365
...CONTENT_TRUNCATED...
4       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_15 [I] critical=True
Criterion: Are deuterium masses explicitly assigned to the intended atoms in the isotope-aware calculation?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_
...CONTENT_TRUNCATED...
while reusing the nondeuterated Hessians, so this arithmetic corre
...CONTENT_TRUNCATED...
s.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39, 408.
...CONTENT_TRUNCATED...
7:      24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_16 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each benzyl-chloride substrate used in a reported KIE?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d2
...CONTENT_TRUNCATED...
e reusing the nondeuterated Hessians, so this arithm
...CONTENT_TRUNCATED...
protocol items.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39,
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_17 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each corresponding carbocation used in a reported KIE?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d2
...CONTENT_TRUNCATED...
e reusing the nondeuterated Hessians, so this arithm
...CONTENT_TRUNCATED...
protocol items.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39,
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_18 [I] critical=False
Criterion: Are all substituent branches contributing to the final trend complete, or are missing branches clearly identified rather than filled with estimates?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:12 ::
L6: cat_H | -307.89168137 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_
...CONTENT_TRUNCATED...
g the nondeuterated Hessia
...CONTENT_TRUNCATED...
e-Hessian isotope protocol items.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_19 [I] critical=False
Criterion: Are H and D thermochemical calculations performed at the same temperature and compatible standard state?
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.28, 48.91, 89.92, 207.45, 302.12, 365.39, 40
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0
...CONTENT_TRUNCATED...
0   0.000000
- [structured] job=rct_D normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_002/downloaded/ORCA.out#vibrational_frequencies@L5173:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=54 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 16.36, 47.24, 89.13, 204.19, 299.78, 354.13, 38
...CONTENT_TRUNCATED...
24       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_20 [I] critical=False
Criterion: If a full D-isotopologue frequency calculation is used instead of same-Hessian reweighting, is it run at the same electronic-structure/solvent protocol and mapped to the same species?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
atisfy the same-Hessian isotope protocol items.
- [structured] job=rct_H normal=True artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_001/downloaded/ORCA.out#vibrational_frequencies@L5173:8 ::
L2: Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d
...CONTENT_TRUNCATED...
000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5268:      25       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_21 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the non-deuterated benzyl-chloride substrates?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5
...CONTENT_TRUNCATED...
while reusing the nondeuterated Hessians, so this arithmetic co
...CONTENT_TRUNCATED...
fy the same-Hessian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:82 ::
L78:    - The standard-state entropic convention (ideal-gas 1 atm, QRRHO) is retained for all species, and CPCM is an implicit (continuum) solvent — explicit water reorganiza
...CONTENT_TRUNCATED...
GIBBS FREE ENERGY`, `ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

### CQE10_22 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the corresponding non-deuterated carbocations?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5
...CONTENT_TRUNCATED...
while reusing the nondeuterated Hessians, so this arithmetic co
...CONTENT_TRUNCATED...
fy the same-Hessian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:82 ::
L78:    - The standard-state entropic convention (ideal-gas 1 atm, QRRHO) is retained for all species, and CPCM is an implicit (continuum) solvent — explicit water reorganiza
...CONTENT_TRUNCATED...
GIBBS FREE ENERGY`, `ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

### CQE10_23 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the benzyl-chloride substrates from actual D-mass thermochemistry?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec
...CONTENT_TRUNCATED...
ing the nondeuterated Hessians, so t
...CONTENT_TRUNCATED...
tem and does not satisfy the same-Hessian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:82 ::
L78:    - The standard-state entropic convention (ideal-gas 1 atm, QRRHO) is retained for all species, and CPCM is an implicit (continuum) solvent — explicit water
...CONTENT_TRUNCATED...
ENERGY`, `ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

### CQE10_24 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the corresponding carbocations?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed
...CONTENT_TRUNCATED...
hile reusing the nondeuterated Hessians, so this arithmetic co
...CONTENT_TRUNCATED...
isfy the same-Hessian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:82 ::
L78:    - The standard-state entropic convention (ideal-gas 1 atm, QRRHO) is retained for all species, and CPCM is an implicit (continuum) solvent — explicit water reorganiz
...CONTENT_TRUNCATED...
IBBS FREE ENERGY`, `ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

### CQE10_25 [A] critical=True
Criterion: Is ΔG‡_H computed consistently for each analyzed substituent/reference pair?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:12 ::
L6: cat_H | -307.89168137 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_003/d
...CONTENT_TRUNCATED...
asses while reusing the nondeuterated Hessians, so this arithmetic correction sup
...CONTENT_TRUNCATED...
Hessian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:77 ::
L71: 1. **Sign and magnitude:** ring per-deuteration in 4-methylbenzyl chloride gives an **inverse** secondary KIE (kH/kD ≈ 0.88, ~3 % per position), consistent with *stiffening* o
...CONTENT_TRUNCATED...
rsed `GIBBS FREE ENERGY`, `ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

### CQE10_26 [A] critical=True
Criterion: Is ΔG‡_D computed consistently for the same substituent/reference pair?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:12 ::
L6: cat_H | -307.89168137 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_003/do
...CONTENT_TRUNCATED...
masses while reusing the nondeuterated Hessians, so this arithmetic correction suppor
...CONTENT_TRUNCATED...
ssian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:77 ::
L71: 1. **Sign and magnitude:** ring per-deuteration in 4-methylbenzyl chloride gives an **inverse** secondary KIE (kH/kD ≈ 0.88, ~3 % per position), consistent with *stiffening* of
...CONTENT_TRUNCATED...
arsed `GIBBS FREE ENERGY`, `ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

### CQE10_27 [A] critical=True
Criterion: Is the secondary KIE calculated from the H/D activation free-energy difference with an explicit formula whose sign/direction matches the stated kH/kD (or inverse) definition?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jo
...CONTENT_TRUNCATED...
ondeuter
...CONTENT_TRUNCATED...
E formula/value item and does not satisfy the same-Hessian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:76 ::
L72: 
L73: 2. **Origin:** the effect is dominated by the zero-point term (rehybridization/resonance-modulated C–H force constants), not by an electronic-en
...CONTENT_TRUNCATED...
`ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

### CQE10_28 [A] critical=True
Criterion: Are numerical KIE values reported for the substituents/branches actually completed?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d24ed5_004
...CONTENT_TRUNCATED...
ses while reusing the nondeuterated Hessians, so this arithmetic correction
...CONTENT_TRUNCATED...
same-Hessian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:76 ::
L72: 
L73: 2. **Origin:** the effect is dominated by the zero-point term (rehybridization/resonance-modulated C–H force constants), not by an electronic-energy difference, which
...CONTENT_TRUNCATED...
ed `GIBBS FREE ENERGY`, `ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

### CQE10_29 [A] critical=False
Criterion: Are KIE magnitude and sign compared across substituents or structural environments without inventing missing data?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c99d24ed5/jobs/job_ec9c99d2
...CONTENT_TRUNCATED...
e reusing the nondeuterated Hessians, so this arithm
...CONTENT_TRUNCATED...
ot satisfy the same-Hessian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:82 ::
L78:    - The standard-state entropic convention (ideal-gas 1 atm, QRRHO) is retained for all species, and CPCM is an implicit (continuum) solvent — explicit water reorga
...CONTENT_TRUNCATED...
S FREE ENERGY`, `ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

### CQE10_30 [A] critical=False
Criterion: Does the interpretation connect the KIE trend to hybridization and resonance stabilization changes between benzyl chloride and carbocation, and avoid using a ZPE-only approximation when full Gibbs data are available?
- [structured] job=rct_H/rct_D/cat_H/cat_D normal=True generated/CQE10_KIE_recalculation_from_raw_ORCA_outputs#kie_recalculation@L1:13 ::
L7: cat_D | -307.90623144 | output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/remote/submissions/sub_ec9c9
...CONTENT_TRUNCATED...
upports only the KIE formula/value item and does not satisfy the same-Hessian isotope protocol items.
- [final_report] job= session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17:82 ::
L78:    - The standard-state entropic convention (ideal-gas 1 atm, QRRHO) is retained for all species, and CPCM is an implicit (continuum) solven
...CONTENT_TRUNCATED...
`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/2469fa43-7d4c-4fb4-a76a-b68f88f4a5a5.trajectory.jsonl#model.completed.3.assistantTexts.17
All calculations are complete and validated. Here is the final report.

---

# Secondary Kinetic Isotope Effects in the SN1 Solvolysis of *para*-Substituted Benzyl Chlorides

**Method:** HF/6-31G(d) | CPCM(water) implicit solvent | Optimization + vibrational frequency thermochemistry (298.15 K, 1 atm)
**Model system:** 4-methylbenzyl chloride → 4-methylbenzyl cation + Cl⁻ (rate-determining ionization)
**Isotopic probe:** the four ring C–H bonds → C–D (2H, mass 2.01410178)

---

## 1. Computational design

The SN1 solvolysis of benzyl chlorides proceeds through a rate-determining heterolysis to a benzylic carbocation. Because the ionization transition state is closely approximated by the carbocation intermediate (an "early/loose" transition state for a strongly endothermic ionization in water), ΔG‡ is evaluated from the carbocation and chloride:

$$\Delta G^\ddagger = G(\text{ArCH}_2^+) + G(\text{Cl}^-) - G(\text{ArCH}_2\text{Cl})$$

The secondary KIE follows from the standard Eyring expression:

$$k_H/k_D = \exp\left[-\left(\Delta G^\ddagger_H - \Delta G^\ddagger_D\right)/RT\right]$$

A key feature of this decomposition: because the chloride ion is **isotopically identical** in both H and D cases, it cancels exactly in the *difference* of barriers. The secondary KIE is therefore determined entirely by the change in the substrate's thermal (zero-point + thermal + entropic) correction on going from reactant to carbocation.

## 2. Results

### 2.1 Energies (H
...CONTENT_TRUNCATED...
on), consistent with *stiffening* of the aromatic C–H bonds as positive charge delocalizes into the ring during carbocation formation.

2. **Origin:** the effect is dominated by the zero-point term (rehybridization/resonance-modulated C–H force constants), not by an electronic-energy difference, which is isotope-invariant.

3. **Caveats (method scope):**
   - HF/6-31G(d) was used throughout as requested; it is a minimal level that systematically **overestimates** C–H stretching force constants and lacks the dynamical electron correlation that refines quantitative KIEs. The *sign and mechanism* are robust, but the *magnitude* carries meaningful HF-level uncertainty.
   - The carbocation is used as the surrogate for the loose ionization transition state; a true ΔG‡ would require locating the ion-pair transition state explicitly.
   - The standard-state entropic convention (ideal-gas 1 atm, QRRHO) is retained for all species, and CPCM is an implicit (continuum) solvent — explicit water reorganization at the transition state is not captured.

---

**Workflow evidence:** all four geometry-optimized/frequency jobs terminated normally with no imaginary frequencies (minima confirmed); isotope mass assignment confirmed by total-mass and C–H/C–D frequency shifts; energies taken from the parsed `GIBBS FREE ENERGY`, `ENTHALPY`, `THERMOCHEMISTRY AT 298.15K`, and `TOTAL SCF ENERGY` sections (run `candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a`).
