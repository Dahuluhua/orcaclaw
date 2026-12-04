# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 4
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run4\CQE09
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=48
Artifact extensions: .engrad=3, .err=3, .hess=3, .inp=3, .json=13, .jsonl=4, .opt=2, .png=1, .txt=6, .xyz=10

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
irc_mp2_ccpvtz | 1/1 | NORMAL | ! MP2 cc-pVTZ IRC TightSCF | -1/1 | -959.279251004640/-959.23587999/-959.26804724 | ;0 | DIPOLE;IRC;MECP_CI;MOLECULAR_DYNAMICS;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt;ORCA_IRC_B.xyz;ORCA_IRC_F.xyz
reactant_opt_mp2_ccpvtz | 1/1 | NORMAL | ! MP2 cc-pVTZ Opt NumFreq TightSCF | -1/1 | -959.301219753023/-959.25638636/-959.29073715 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | cl_ch3cl_reactant_complex.xyz;ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz
ts_opt_mp2_ccpvtz | 1/1 | NORMAL | ! MP2 cc-pVTZ OptTS NumFreq TightSCF | -1/1 | -959.279250992862/-959.23588251/-959.26804980 | -507.3;1 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | cl_ch3_cl_ts_guess.xyz;ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/images/ts_geometry_optimized_structure.png | bytes=18360
- artifacts/inputs/cl_ch3_cl_ts_guess.xyz | bytes=285
- artifacts/inputs/cl_ch3cl_reactant_complex.xyz | bytes=320
- artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/bundle/cl_ch3_cl_ts_guess.xyz | bytes=285
- artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/cl_ch3_cl_ts_guess.xyz | bytes=285
- artifacts/remote/submiss
...CONTENT_TRUNCATED...
51_001/downloaded/ORCA.hess | bytes=18291
- artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.xyz | bytes=503
- artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded/ORCA.hess | bytes=18054
- artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded/ORCA_IRC_B.xyz | bytes=509
- artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded/ORCA_IRC_F.xyz | bytes=509

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [trace] job= session/381c9681-9029-4e24-bf23-fe0658a32194.jsonl#L90:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T18:44:08.856Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orc
...CONTENT_TRUNCATED...
esources": {"maxcore_mb": 12000, "mem_m
...CONTENT_TRUNCATED...
oride_20260911_012312_a4dcfe77"}
- [structured] job=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/art
...CONTENT_TRUNCATED...
212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [trace] job= session/381c9681-9029-4e24-bf23-fe0658a32194.jsonl#L90:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T18:44:08.856Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_re
...CONTENT_TRUNCATED...
_ccpvtz.inp"], "resources": {"maxcore_mb": 12000, "mem_mb": 110000, "nprocs": 8}, "run_i
...CONTENT_TRUNCATED...
60911_012312_a4dcfe77"}
- [structured] job=irc_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded/ORCA.out#irc_path@L1948:8 ::
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/dow
...CONTENT_TRUNCATED...
additional citations
L106: RAW_L2046: 
L107: RAW_L2047:   1. Neese,F.
L108: RAW_L2048:      Approximate second-order SCF convergence for spin unrestricted wavefunctions

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [trace] job= session/381c9681-9029-4e24-bf23-fe0658a32194.jsonl#L90:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T18:44:08.856Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_
...CONTENT_TRUNCATED...
t_mp2_ccpvtz.inp"], "resources": {"maxcore_mb": 12000, "mem_mb": 110000, "nprocs": 8}, "run_id": "candi
...CONTENT_TRUNCATED...
12_a4dcfe77"}
- [structured] job=irc_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded/ORCA.out#irc_path@L1948:8 ::
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/download
...CONTENT_TRUNCATED...
onal additional citations
L106: RAW_L2046: 
L107: RAW_L2047:   1. Neese,F.
L108: RAW_L2048:      Approximate second-order SCF convergence for spin unrestricted wavefunctions

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [trace] job= session/381c9681-9029-4e24-bf23-fe0658a32194.jsonl#L90:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T18:44:08.856Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_o
...CONTENT_TRUNCATED...
z.inp"], "resources": {"maxcore_mb": 12000, "mem_mb": 110000, "nprocs":
...CONTENT_TRUNCATED...
12312_a4dcfe77"}
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remo
...CONTENT_TRUNCATED...
000029   0.000051
L98: RAW_L11066: 
L99: RAW_L11067: 
L100: RAW_L11068: -----------
L101: RAW_L11069: IR SPECTRUM
L102: RAW_L11070: -----------
L103: RAW_L11071: 

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=ORCA artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_afcf36caf14b/job
...CONTENT_TRUNCATED...
00012853
L10: Cl 0.00000006 0.00000011 -2.27786180
L11: H 1.06813329 -0.00000004 0
...CONTENT_TRUNCATED...
ctured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissio
...CONTENT_TRUNCATED...
.000039  -0.000029   0.000051
L98: RAW_L11066: 
L99: RAW_L11067: 
L100: RAW_L11068: -----------
L101: RAW_L11069: IR SPECTRUM
L102: RAW_L11070: -----------
L103: RAW_L11071: 

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=ORCA artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_afcf36
...CONTENT_TRUNCATED...
10: Cl 0.00000006 0.00000011 -2.27786180
L11: H 1.06813
...CONTENT_TRUNCATED...
1 0.00007210
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote
...CONTENT_TRUNCATED...
0.000029   0.000051
L98: RAW_L11066: 
L99: RAW_L11067: 
L100: RAW_L11068: -----------
L101: RAW_L11069: IR SPECTRUM
L102: RAW_L11070: -----------
L103: RAW_L11071: 

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=ORCA artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_afcf36caf14
...CONTENT_TRUNCATED...
853
L10: Cl 0.00000006 0.00000011 -2.27786180
L11: H 1.06813329 -0.0
...CONTENT_TRUNCATED...
10
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/subm
...CONTENT_TRUNCATED...
39  -0.000029   0.000051
L98: RAW_L11066: 
L99: RAW_L11067: 
L100: RAW_L11068: -----------
L101: RAW_L11069: IR SPECTRUM
L102: RAW_L11070: -----------
L103: RAW_L11071: 

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=ORCA artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_afcf36caf14b/jobs/
...CONTENT_TRUNCATED...
0.00012853
L10: Cl 0.00000006 0.00000011 -2.27786180
L11: H 1.06813329 -0.00000004 0.000
...CONTENT_TRUNCATED...
red] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions
...CONTENT_TRUNCATED...
0.000039  -0.000029   0.000051
L98: RAW_L11066: 
L99: RAW_L11067: 
L100: RAW_L11068: -----------
L101: RAW_L11069: IR SPECTRUM
L102: RAW_L11070: -----------
L103: RAW_L11071: 

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.10, 975
...CONTENT_TRUNCATED...
039  -0.00002
...CONTENT_TRUNCATED...
uctured] job=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.75, 69.78, 113.30, 673.90, 991.71, 992.01
...CONTENT_TRUNCATED...
246   0.123166  -0.212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.10, 975.10, 1
...CONTENT_TRUNCATED...
0.000039  -0.000029   0.000051
L
...CONTENT_TRUNCATED...
=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.75, 69.78, 113.30, 673.90, 991.71, 992.01, 1326
...CONTENT_TRUNCATED...
-0.164246   0.123166  -0.212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.10, 9
...CONTENT_TRUNCATED...
9  -0.
...CONTENT_TRUNCATED...
[structured] job=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.75, 69.78, 113.30, 673.90, 991.71, 992.
...CONTENT_TRUNCATED...
6   0.123166  -0.212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.10, 97
...CONTENT_TRUNCATED...
39  -0.000
...CONTENT_TRUNCATED...
tructured] job=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.75, 69.78, 113.30, 673.90, 991.71, 992.0
...CONTENT_TRUNCATED...
46   0.123166  -0.212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.10, 975.10, 1057.66,
...CONTENT_TRUNCATED...
00140   0.000039  -0.000029   0.000051
L98: RAW_L11
...CONTENT_TRUNCATED...
mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.75, 69.78, 113.30, 673.90, 991.71, 992.01, 1326.16, 14
...CONTENT_TRUNCATED...
47990  -0.164246   0.123166  -0.212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.10
...CONTENT_TRUNCATED..
...CONTENT_TRUNCATED...
71: 
- [structured] job=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.75, 69.78, 113.30, 673.90, 991.71, 9
...CONTENT_TRUNCATED...
0.123166  -0.212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.10, 975.10
...CONTENT_TRUNCATED...
000039  -0.000029
...CONTENT_TRUNCATED...
d] job=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.75, 69.78, 113.30, 673.90, 991.71, 992.01, 1
...CONTENT_TRUNCATED...
164246   0.123166  -0.212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/bundle/ORCA.inp:1 ::
L1: ! MP2 cc-pVTZ OptTS NumFreq TightSCF
L2: %scf
L3:   MaxIter 200
L4: end
L5: %pal nprocs 8 end
L6: %maxcore 12000
L7: * xyzfile -1 1 cl_ch3_cl_ts_guess.xyz
- [orca_input] job=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/bundle/ORCA.inp:1 ::
L1: ! MP2 cc-pVTZ Opt NumFreq TightSCF
L2: %scf
L3:   MaxIter 200
L4: end
L5: %pal nprocs 8 end
L6: %maxcore 12000
L7: * xyzfile -1 1 cl_ch3cl_reactant_complex.xyz

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=irc_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded/ORCA.out#irc_path@L1948:14 ::
L8: RAW_L1948:                        IRC PATH SUMMARY              
L9: RAW_L1949: ---------------------------------------------------------------
L10: RAW_L1950: All gradients are in Eh
...CONTENT_TRUNCATED...
: List of optional additional citations
L106: RAW_L2046: 
L107: RAW_L2047:   1. N
...CONTENT_TRUNCATED...
vtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.10, 975.10, 1057.66, 142
...CONTENT_TRUNCATED...
0.000140   0.000039  -0.000029   0.000051
L98: RAW_L11066: 
L99: RAW_L11067: 
L100: RAW_L11068: -----------
L101: RAW_L11069: IR SPECTRUM
L102: RAW_L11070: -----------
L103: RAW_L11071: 

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=irc_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded/ORCA.out#irc_path@L1948:14 ::
L8: RAW_L1948:                        IRC PATH SUMMARY              
L9: RAW_L1949: ---------------------------------------------------------------
L10: RAW_L1950: All gradients are in Eh
...CONTENT_TRUNCATED...
: List of optional additional citations
L106: RAW_L2046: 
L107: RAW_L2047:   1. N
...CONTENT_TRUNCATED...
vtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.10, 975.10, 1057.66, 142
...CONTENT_TRUNCATED...
0.000140   0.000039  -0.000029   0.000051
L98: RAW_L11066: 
L99: RAW_L11067: 
L100: RAW_L11068: -----------
L101: RAW_L11069: IR SPECTRUM
L102: RAW_L11070: -----------
L103: RAW_L11071: 

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.30, 219.85, 219.85, 241.31, 975.1
...CONTENT_TRUNCA
...CONTENT_TRUNCATED...
1071: 
- [structured] job=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.75, 69.78, 113.30, 673.90, 991.71,
...CONTENT_TRUNCATED...
0.123166  -0.212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote
...CONTENT_TRUNCA
...CONTENT_TRUNCATED...
1071: 
- [structured] job=reactant_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_b5f2cb370351/jobs/job_b5f2cb370351_001/downloaded/ORCA.out#vibrational_frequencies@L10563:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote
...CONTENT_TRUNCATED...
0.123166  -0.212491
L98: RAW_L10653: 
L99: RAW_L10654: 
L100: RAW_L10655: -----------
L101: RAW_L10656: IR SPECTRUM
L102: RAW_L10657: -----------
L103: RAW_L10658: 

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_afc
...CONTENT_TRUNCATED...
000140   0.000039  -0.000029   0.000051
L98: RAW_L1106
...CONTENT_TRUNCATED...
-----
L103: RAW_L11071: 
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:18 ::
L12: A first-order saddle point was optimized with `OptTS + NumFreq` (numerical Hessian, required for MP2).
L13: 
L14: **Validation — exactly one imaginary frequency:**
L15: 
L16: | Mo
...CONTENT_TRUNCATED...
ed TS to <10⁻⁶ Eh)
L35: - **Backward path** → minimum at **−959.30108 Eh** (reactant well)
L36: - **Forward path** → minimum at **−959.30108 Eh** (product well, same energy — identity)

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submission
...CONTENT_TRUNCATED...
0.000039  -0.000029   0.00005
...CONTENT_TRUNCATED...
RAW_L11070: -----------
L103: RAW_L11071: 
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:32 ::
L30: ## 2. Connectivity Validated by IRC
L31: 
L32: The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY` shows a clean, symm
...CONTENT_TRUNCATED...
3: 
L44: | Quantity | TS | Reactant | Barrier (‡) |
L45: |----------|-----|----------|-------------|
L46: | E_el (Eh) | −959.279250993 | −959.301219753 | **+13.79 kcal/mol** |

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=irc_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded/ORCA.out#irc_path@L1948:8 ::
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloade
...CONTENT_TRUNCATED...
ional additional citations
L106: RAW_L2046:
...CONTENT_TRUNCATED...
vergence for spin unrestricted wavefunctions
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:38 ::
L32: The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY` shows a clean, symmetric double-well:
L33: 
L34: - **Step 15 (TS)
...CONTENT_TRUNCATED...
L53: | **ΔH‡** | **+12.87 kcal/mol** (54.0 kJ/mol) |
L54: | **ΔG‡** | **+14.24 kcal/mol** (59.6 kJ/mol) |
L55: | **ΔS‡** | **−4.60 cal·mol⁻¹·K⁻¹** (−19.2 J·mol⁻¹·K⁻¹) |
L56: 

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=irc_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded/ORCA.out#irc_path@L1948:8 ::
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_e263601559d9/jobs/job_e263601559d9_001/downloaded
...CONTENT_TRUNCATED...
tional additional citations
L106: RAW_L2046:
...CONTENT_TRUNCATED...
ergence for spin unrestricted wavefunctions
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:38 ::
L32: The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY` shows a clean, symmetric double-well:
L33: 
L34: - **Step 15 (TS):
...CONTENT_TRUNCATED...
L53: | **ΔH‡** | **+12.87 kcal/mol** (54.0 kJ/mol) |
L54: | **ΔG‡** | **+14.24 kcal/mol** (59.6 kJ/mol) |
L55: | **ΔS‡** | **−4.60 cal·mol⁻¹·K⁻¹** (−19.2 J·mol⁻¹·K⁻¹) |
L56: 

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submis
...CONTENT_TRUNCATED...
0039  -0.000029
...CONTENT_TRUNCATED...
M
L102: RAW_L11070: -----------
L103: RAW_L11071: 
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:38 ::
L32: The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY` shows a clean, symmetric double-well:
L33: 
L34: - **Step 15 (
...CONTENT_TRUNCATED...
: | **ΔH‡** | **+12.87 kcal/mol** (54.0 kJ/mol) |
L54: | **ΔG‡** | **+14.24 kcal/mol** (59.6 kJ/mol) |
L55: | **ΔS‡** | **−4.60 cal·mol⁻¹·K⁻¹** (−19.2 J·mol⁻¹·K⁻¹) |
L56: 

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_
...CONTENT_TRUNCATED...
140   0.000039  -0.000029   0.000051
L98: RAW_L1
...CONTENT_TRUNCATED...
-----------
L103: RAW_L11071: 
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:38 ::
L32: The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY` shows a clean, symmetric double-well:
L33: 
L34: - **Step 15 (TS):** E =
...CONTENT_TRUNCATED...
ol** |
L53: | **ΔH‡** | **+12.87 kcal/mol** (54.0 kJ/mol) |
L54: | **ΔG‡** | **+14.24 kcal/mol** (59.6 kJ/mol) |
L55: | **ΔS‡** | **−4.60 cal·mol⁻¹·K⁻¹** (−19.2 J·mol⁻¹·K⁻¹) |
L56: 

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submissions/sub_a
...CONTENT_TRUNCATED...
0140   0.000039  -0.000029   0.000051
L98: RAW_L
...CONTENT_TRUNCATED...
----------
L103: RAW_L11071: 
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:38 ::
L32: The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY` shows a clean, symmetric double-well:
L33: 
L34: - **Step 15 (TS):** E =
...CONTENT_TRUNCATED...
mol** |
L53: | **ΔH‡** | **+12.87 kcal/mol** (54.0 kJ/mol) |
L54: | **ΔG‡** | **+14.24 kcal/mol** (59.6 kJ/mol) |
L55: | **ΔS‡** | **−4.60 cal·mol⁻¹·K⁻¹** (−19.2 J·mol⁻¹·K⁻¹) |
L56: 

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/remote/submission
...CONTENT_TRUNCATED...
0.000039  -0.000029   0.00005
...CONTENT_TRUNCATED...
RAW_L11070: -----------
L103: RAW_L11071: 
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:38 ::
L32: The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY` shows a clean, symmetric double-well:
L33: 
L34: - **Step 15 (TS):
...CONTENT_TRUNCATED...
L53: | **ΔH‡** | **+12.87 kcal/mol** (54.0 kJ/mol) |
L54: | **ΔG‡** | **+14.24 kcal/mol** (59.6 kJ/mol) |
L55: | **ΔS‡** | **−4.60 cal·mol⁻¹·K⁻¹** (−19.2 J·mol⁻¹·K⁻¹) |
L56: 

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/r
...C
...CONTENT_TRUNCATED...
: RAW_L11069: IR SPECTRUM
L102: RAW_L11070: -----------
L103: RAW_L11071: 
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:38 ::
L32: The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY` shows a clean, symmetric double-well:
L33: 
L34: -
...CONTENT_TRUNCATED...
| **+12.87 kcal/mol** (54.0 kJ/mol) |
L54: | **ΔG‡** | **+14.24 kcal/mol** (59.6 kJ/mol) |
L55: | **ΔS‡** | **−4.60 cal·mol⁻¹·K⁻¹** (−19.2 J·mol⁻¹·K⁻¹) |
L56: 

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=ts_opt_mp2_ccpvtz normal=True artifacts/remote/submissions/sub_afcf36caf14b/jobs/job_afcf36caf14b_001/downloaded/ORCA.out#vibrational_frequencies@L10976:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/arti
...CONTENT_TRUNCATED...
---
L101: RAW_L11069: IR SPECTRUM
L102: RAW_L11070: -----------
L103: RAW_L11071: 
- [final_report] job= session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5:32 ::
L30: ## 2. Connectivity Validated by IRC
L31: 
L32: The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY`
...CONTENT_TRUNCATED...
| TS | Reactant | Barrier (‡) |
L45: |----------|-----|----------|-------------|
L46: | E_el (Eh) | −959.279250993 | −959.301219753 | **+13.79 kcal/mol** |

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/381c9681-9029-4e24-bf23-fe0658a32194.trajectory.jsonl#model.completed.7.assistantTexts.5
That tool is for ORCA inputs only, not markdown reports. I'll write the report directly to the filesystem using the `read`/file approach. Actually, I don't have a generic file-write tool exposed. The report belongs inline in my reply, and I can reference the artifact image. Let me deliver the final report directly.

---

# SN2 Transition State of Chloride Attack on Methyl Chloride

**Method:** MP2 / cc-pVTZ · **Software:** ORCA 6.0.0 (remote Slurm, hfacexclu08)
**Reaction:** Cl⁻ + CH₃Cl → [Cl⋯CH₃⋯Cl]⁻‡ → ClCH₃ + Cl⁻ (identity SN2)

## 1. Transition State Located and Verified

A first-order saddle point was optimized with `OptTS + NumFreq` (numerical Hessian, required for MP2).

**Validation — exactly one imaginary frequency:**

| Mode | Frequency | Assignment |
|------|-----------|-----------|
| 6 | **−507.30 cm⁻¹** (imaginary) | Antisymmetric Cl–C–Cl stretch (reaction coordinate) |
| 0–5 | ≈ 0 | Translations + rotations |
| 7–17 | +220 → +3438 cm⁻¹ | 11 real modes (bends, breathing, C–H stretches) |

A single negative Hessian eigenvalue confirms a genuine transition state (not a minimum or higher-order saddle).

**Optimized TS geometry** (C₃ᵥ symmetry, ideal-gas):
- Cl–C–Cl: **2.278 Å** (linear, D₃ₕ-like)
- C–H: 1.068 Å

![TS structure](images/ts_geometry_optimized_structure.png)

## 2. Connectivity Validated by IRC

The intrinsic reaction coordinate was traced in **both** directions from the TS. The `IRC PATH SUMMARY` shows a clean, symmetric double-well
...CONTENT_TRUNCATED...
enchmark values (CCSD(T)/CBS ≈ 2–3 kcal/mol for this identity reaction); MP2 is known to slightly overestimate SN2 barriers, so this should be regarded as an upper-bound estimate.

## 4. Sources of Evidence

| Artifact | Role |
|----------|------|
| `job_afcf36caf14b_001` (OptTS+NumFreq) | TS energy, geometry, Hessian, thermochemistry |
| `job_e263601559d9_001` (IRC) | Reaction-path connectivity (fwd/bwd to shared minimum) |
| `job_b5f2cb370351_001` (Opt+NumFreq) | Reactant ion-dipole complex reference |

## 5. Caveats

- Barrier referenced to the **ion-dipole complex**, not infinitely separated Cl⁻ + CH₃Cl (standard practice; the complex is the true reactant stationary point).
- MP2/cc-pVTZ slightly overestimates SN2 barriers relative to coupled-cluster benchmarks; values are quantitative but should be treated as upper bounds.
- Ideal-gas rigid-rotor/harmonic-oscillator thermal corrections (QRRHO) applied.
- Literature query (PaperQA) returned no local citations for benchmark comparison; the above is based entirely on the current calculations.

---

All calculations completed and validated. The transition state is confirmed by exactly one imaginary mode and IRC connectivity to symmetric reactant/product wells; ΔH‡, ΔG‡, and ΔS‡ are reported at 298.15 K.

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/images/ts_geometry_optimized_structure.png
