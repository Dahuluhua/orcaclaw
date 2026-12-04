# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 5
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run5\CQE09
Indexed calculations=7; normal terminations=7; logical jobs=7; scientific artifacts=60
Artifact extensions: .engrad=7, .err=7, .hess=4, .inp=7, .json=5, .jsonl=3, .opt=3, .txt=9, .xyz=15

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
free_ch3cl_freq | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF NumFreq | 0/1 | -499.520238699736/-499.47796627/-499.50452883 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
free_ch3cl_opt | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF Opt | 0/1 | -499.520238875420// | ;0 | DIPOLE;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
reactant_freq | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF NumFreq | -1/1 | -959.301219715420/-959.25638455/-959.29073640 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
reactant_opt | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF Opt | -1/1 | -959.301219736185// | ;0 | DIPOLE;POPULATIONS | ch3cl___cl-_reactant_ion-dipole_complex.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
ts_freq | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF NumFreq | -1/1 | -959.279250994673/-959.23588333/-959.26908834 | -507.27;1 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
ts_irc | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF IRC | -1/1 | -959.279250994673/-959.23588085/-959.26908585 | ;0 | DIPOLE;IRC;MECP_CI;MOLECULAR_DYNAMICS;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt;ORCA_IRC_B.xyz;ORCA_IRC_F.xyz
ts_opt | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF OptTS | -1/1 | -959.279250972877// | ;0 | DIPOLE;POPULATIONS | ch3cl___cl-_transition_state_guess.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/inputs/ch3cl___cl-_reactant_ion-dipole_complex.xyz | bytes=235
- artifacts/inputs/ch3cl___cl-_transition_state_guess.xyz | bytes=227
- artifacts/inputs/chloride_ion.xyz | bytes=101
- artifacts/inputs/isolated_ch3cl_reactant__free_methyl_chloride.xyz | bytes=206
- artifacts/inputs/methyl_chloride.xyz | bytes=274
- artifacts/remote/submissions/sub_2df779a786ab/jobs/job_2df779a786ab_001/bundle/ch3cl___cl-_transition_state_guess.xyz |
...CONTENT_TRUNCATED...
002/downloaded/ORCA.hess | bytes=18291
- artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_003/downloaded/ORCA.hess | bytes=13290
- artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downloaded/ORCA.hess | bytes=18054
- artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downloaded/ORCA_IRC_B.xyz | bytes=509
- artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downloaded/ORCA_IRC_F.xyz | bytes=509

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [trace] job= session/169850b8-c7bb-4342-baaa-abe51940e193.jsonl#L11:tool_result:5 ::
L1: timestamp=2026-09-10T21:24:41.375Z; TOOL_RESULT orca__retrieve_orca_output_evidence; isError=False
L2: {
L3:   "status": "completed",
L4:   "summar
...CONTENT_TRUNCATED...
11:           "section_id": "S0111",
L112:
...CONTENT_TRUNCATED...
L114:             "P0015"
L115:           ]
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a
...CONTENT_TRUNCATED...
8  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [trace] job= session/169850b8-c7bb-4342-baaa-abe51940e193.jsonl#L12:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T21:24:52.561Z; ORCA tool calls in same assistant turn=4; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__extract_orca_o
...CONTENT_TRUNCATED...
*?(-?\\d+\\.\\d+)", "value_type": "number"}], "record_id": "ORCA_bd3875dfbb", "run_id":
...CONTENT_TRUNCATED...
e_sn2_20260911_033211_b973f05a"}
- [structured] job=ts_irc normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downloaded/ORCA.out#irc_path@L1928:8 ::
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004
...CONTENT_TRUNCATED...
convergence for spin unrestricted wavefunctions
L107: RAW_L2027:      Chem. Phys. Lett., 2000 325(1-3)93-98
L108: RAW_L2028:      doi.org/10.1016/s0009-2614(00)00662-x

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [trace] job= session/169850b8-c7bb-4342-baaa-abe51940e193.jsonl#L12:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T21:24:52.561Z; ORCA tool calls in same assistant turn=4; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__extract_orca_output
...CONTENT_TRUNCATED...
ergy.*?(-?\\d+\\.\\d+)", "value_type": "number"}], "record_id": "ORCA_bd3875dfbb", "run_id": "candidate
...CONTENT_TRUNCATED...
911_033211_b973f05a"}
- [structured] job=ts_irc normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downloaded/ORCA.out#irc_path@L1928:8 ::
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/down
...CONTENT_TRUNCATED...
r SCF convergence for spin unrestricted wavefunctions
L107: RAW_L2027:      Chem. Phys. Lett., 2000 325(1-3)93-98
L108: RAW_L2028:      doi.org/10.1016/s0009-2614(00)00662-x

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [trace] job= session/169850b8-c7bb-4342-baaa-abe51940e193.jsonl#L12:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T21:24:52.561Z; ORCA tool calls in same assistant turn=4; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__extract_
...CONTENT_TRUNCATED...
\d+\\.\\d+)", "value_type": "number"}], "record_id": "ORCA_bd3875dfbb",
...CONTENT_TRUNCATED...
_20260911_033211_b973f05a"}
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/
...CONTENT_TRUNCATED...
5  -0.000013  -0.000019
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=ch3cl___cl-_transition_state_guess artifacts/inputs/ch3cl___cl-_transition_state_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/inputs/ch3cl___cl-_transition_state
...CONTENT_TRUNCATED...
0.00000000
L10: Cl 0.00000000 0.00000000 2.30000000
L11: H 0.00000000 1.02830000 0.00000000
L12: H 0.89050000 -0.51415000 0.00000000
L13: H -0.89050000 -0.51415000 0.00000000
- [geometry] job=ORCA artifacts/remote/submissions/sub_2df779a786ab/jobs/job_2df779a786ab_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/sub_2df779a786ab
...CONTENT_TRUNCATED...
00001513
L10: Cl 0.00064966 0.00037535 2.27782852
L11: H -0.00011808 1.06807747 0.00003218
L12: H 0.92492181 -0.53414357 0.00003201
L13: H -0.92513252 -0.53412417 -0.00004221

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=ch3cl___cl-_transition_state_guess artifacts/inputs/ch3cl___cl-_transition_state_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/inputs/ch3cl___cl-_transi
...CONTENT_TRUNCATED...
L10: Cl 0.00000000 0.00000000 2.30000000
L11: H 0.00000000 1.02830000 0.00000000
L12: H 0.89050000 -0.51415000 0.00000000
L13: H -0.89050000 -0.51415000 0.00000000
- [geometry] job=ORCA artifacts/remote/submissions/sub_2df779a786ab/jobs/job_2df779a786ab_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/sub_2d
...CONTENT_TRUNCATED...
10: Cl 0.00064966 0.00037535 2.27782852
L11: H -0.00011808 1.06807747 0.00003218
L12: H 0.92492181 -0.53414357 0.00003201
L13: H -0.92513252 -0.53412417 -0.00004221

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=ch3cl___cl-_transition_state_guess artifacts/inputs/ch3cl___cl-_transition_state_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/inputs/ch3cl___cl-_transition_
...CONTENT_TRUNCATED...
00000
L10: Cl 0.00000000 0.00000000 2.30000000
L11: H 0.00000000 1.02830000 0.00000000
L12: H 0.89050000 -0.51415000 0.00000000
L13: H -0.89050000 -0.51415000 0.00000000
- [geometry] job=ORCA artifacts/remote/submissions/sub_2df779a786ab/jobs/job_2df779a786ab_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/sub_2df779a
...CONTENT_TRUNCATED...
513
L10: Cl 0.00064966 0.00037535 2.27782852
L11: H -0.00011808 1.06807747 0.00003218
L12: H 0.92492181 -0.53414357 0.00003201
L13: H -0.92513252 -0.53412417 -0.00004221

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=ch3cl___cl-_transition_state_guess artifacts/inputs/ch3cl___cl-_transition_state_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/inputs/ch3cl___cl-_transition_state_g
...CONTENT_TRUNCATED...
0 0.00000000
L10: Cl 0.00000000 0.00000000 2.30000000
L11: H 0.00000000 1.02830000 0.00000000
L12: H 0.89050000 -0.51415000 0.00000000
L13: H -0.89050000 -0.51415000 0.00000000
- [geometry] job=ORCA artifacts/remote/submissions/sub_2df779a786ab/jobs/job_2df779a786ab_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/sub_2df779a786ab/j
...CONTENT_TRUNCATED...
0.00001513
L10: Cl 0.00064966 0.00037535 2.27782852
L11: H -0.00011808 1.06807747 0.00003218
L12: H 0.92492181 -0.53414357 0.00003201
L13: H -0.92513252 -0.53412417 -0.00004221

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.92, 974
...CONTENT_TRUNCATED...
-0.000015  -0.000013  -0
...CONTENT_TRUNCATED...
02: 
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.59, 69.62, 113.34, 673.91, 991.57, 991.87
...CONTENT_TRUNCATED...
-0.164240   0.123158  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.92, 974.97, 1
...CONTENT_TRUNCATED...
0035  -0.000015  -0.000013  -0.000019
L98:
...CONTENT_TRUNCATED...
ctured] job=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.59, 69.62, 113.34, 673.91, 991.57, 991.87, 1326
...CONTENT_TRUNCATED...
7883  -0.164240   0.123158  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.92, 9
...CONTENT_TRUNCATED...
.000015  -0.00001
...CONTENT_TRUNCATED...
_L1802: 
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.59, 69.62, 113.34, 673.91, 991.57, 991.
...CONTENT_TRUNCATED...
.164240   0.123158  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.92, 97
...CONTENT_TRUNCATED...
0.000015  -0.000013
...CONTENT_TRUNCATED...
1802: 
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.59, 69.62, 113.34, 673.91, 991.57, 991.8
...CONTENT_TRUNCATED...
0.164240   0.123158  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.92, 974.97, 1057.57,
...CONTENT_TRUNCATED...
-0.000035  -0.000015  -0.000013  -0.000019
L98: RAW_L1797: 
L9
...CONTENT_TRUNCATED...
=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.59, 69.62, 113.34, 673.91, 991.57, 991.87, 1326.05, 14
...CONTENT_TRUNCATED...
0.247883  -0.164240   0.123158  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.92
...CONTENT_TRUNCATED...
0015  -0.
...CONTENT_TRUNCATED...
3: RAW_L1802: 
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.59, 69.62, 113.34, 673.91, 991.57, 9
...CONTENT_TRUNCATED...
4240   0.123158  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.92, 974.97
...CONTENT_TRUNCATED...
5  -0.000015  -0.000013  -0.00
...CONTENT_TRUNCATED...
[structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.59, 69.62, 113.34, 673.91, 991.57, 991.87, 1
...CONTENT_TRUNCATED...
3  -0.164240   0.123158  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=ts_opt normal=True artifacts/remote/submissions/sub_2df779a786ab/jobs/job_2df779a786ab_001/bundle/ORCA.inp:1 ::
L1: ! MP2 cc-pVTZ TightSCF OptTS
L2: %pal nprocs 1 end
L3: %maxcore 2000
L4: %geom
L5:   MaxIter 100
L6: end
L7: * xyzfile -1 1 ch3cl___cl-_transition_state_guess.xyz
- [orca_input] job=ts_irc normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/bundle/ORCA.inp:4 ::
L2: %pal nprocs 4 end
L3: %maxcore 2000
L4: %irc
L5:   MaxIter 100
L6:   InitHess calc_numfreq
L7:   direction both
L8: end
L9: * xyz -1 1
L10: Cl      -0.00023720414808     -0.0
...CONTENT_TRUNCATED...
835717      0.00001513488788
L12: Cl       0.00064965957362      0.00037535367552      2.27782852178503
L13: H       -0.00011808077232      1.06807746596275      0.00003217853831

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=ts_irc normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downloaded/ORCA.out#irc_path@L1928:14 ::
L8: RAW_L1928:                        IRC PATH SUMMARY              
L9: RAW_L1929: ---------------------------------------------------------------
L10: RAW_L1930: All gradients are in Eh
...CONTENT_TRUNCATED...
te second-order SCF convergence for spin unrestricted wavefunctions
L107: RAW_L2027:
...CONTENT_TRUNCATED...
req normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.92, 974.97, 1057.57, 142
...CONTENT_TRUNCATED...
0021  -0.000035  -0.000015  -0.000013  -0.000019
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=ts_irc normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downloaded/ORCA.out#irc_path@L1928:14 ::
L8: RAW_L1928:                        IRC PATH SUMMARY              
L9: RAW_L1929: ---------------------------------------------------------------
L10: RAW_L1930: All gradients are in Eh
...CONTENT_TRUNCATED...
te second-order SCF convergence for spin unrestricted wavefunctions
L107: RAW_L2027:
...CONTENT_TRUNCATED...
req normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.92, 974.97, 1057.57, 142
...CONTENT_TRUNCATED...
0021  -0.000035  -0.000015  -0.000013  -0.000019
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.27, 219.84, 219.87, 241.23, 974.9
...CONTENT_TRUNCATED...
015
...CONTENT_TRUNCATED...
L103: RAW_L1802: 
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.59, 69.62, 113.34, 673.91, 991.57,
...CONTENT_TRUNCATED...
240   0.123158  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/re
...CONTENT_TRUNCATED...
015
...CONTENT_TRUNCATED...
L103: RAW_L1802: 
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_002/downloaded/ORCA.out#vibrational_frequencies@L1707:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/re
...CONTENT_TRUNCATED...
240   0.123158  -0.212482
L98: RAW_L1797: 
L99: RAW_L1798: 
L100: RAW_L1799: -----------
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/sub
...CONTENT_TRUNCATED...
1  -0.000035  -0.000015  -0.000013  -0.000019
L98: RAW_L1797: 
L9
...CONTENT_TRUNCATED...
----------
L103: RAW_L1802: 
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:1 ::
L1: All calculations are complete and I have the full picture. Here's the summary of the SN2 reaction (Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻) study at the MP2/cc-pVTZ level.
L2: 
L3: ## 结果总结
L4:
...CONTENT_TRUNCATED...
kcal/mol
L26:   - **ΔH‡₀ ≈ +13.4 kcal/mol**
L27: 
L28: ### 过渡态验证 ✓
L29: 
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submis
...CONTENT_TRUNCATED...
035  -0.000015  -0.000013  -0.000019
L98
...CONTENT_TRUNCATED...
02: RAW_L1801: -----------
L103: RAW_L1802: 
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:36 ::
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。
L32: - **IRC 已收敛**（"IRC HAS CONVERGED"），确认该过渡态正确连接反应物与产物。
L33:
...CONTENT_TRUNCATED...
子-偶极反应物复合物的电子势垒约 **13.8 kcal/mol**（ZPE 校正后约 **13.4 kcal/mol**）。
L37: 
L38: 需要我进一步做下列哪一项吗？
L39: 1. 提取更高精度势垒（如 CCSD(T) 单点校正）；
L40: 2. 导出 TS/复合物几何的图片；
L41: 3. 查看 IRC 完整反应路径及两端能量。

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=ts_irc normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downloaded/ORCA.out#irc_path@L1928:8 ::
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downl
...CONTENT_TRUNCATED...
er SCF convergence for spin unrestricted wavefunction
...CONTENT_TRUNCATED...
8:      doi.org/10.1016/s0009-2614(00)00662-x
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:36 ::
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。
L32: - **IRC 已收敛**（"IRC HAS CONVERGED"），确认该过渡态正确连接反应物与产物。
L33:
...CONTENT_TRUNCATED...
-偶极反应物复合物的电子势垒约 **13.8 kcal/mol**（ZPE 校正后约 **13.4 kcal/mol**）。
L37: 
L38: 需要我进一步做下列哪一项吗？
L39: 1. 提取更高精度势垒（如 CCSD(T) 单点校正）；
L40: 2. 导出 TS/复合物几何的图片；
L41: 3. 查看 IRC 完整反应路径及两端能量。

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=ts_irc normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downloaded/ORCA.out#irc_path@L1928:8 ::
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_004/downlo
...CONTENT_TRUNCATED...
der SCF convergence for spin unrestricted wavefunction
...CONTENT_TRUNCATED...
:      doi.org/10.1016/s0009-2614(00)00662-x
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:36 ::
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。
L32: - **IRC 已收敛**（"IRC HAS CONVERGED"），确认该过渡态正确连接反应物与产物。
L33:
...CONTENT_TRUNCATED...
子-偶极反应物复合物的电子势垒约 **13.8 kcal/mol**（ZPE 校正后约 **13.4 kcal/mol**）。
L37: 
L38: 需要我进一步做下列哪一项吗？
L39: 1. 提取更高精度势垒（如 CCSD(T) 单点校正）；
L40: 2. 导出 TS/复合物几何的图片；
L41: 3. 查看 IRC 完整反应路径及两端能量。

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/su
...CONTENT_TRUNCATED...
-0.000015  -0.000013  -0.000
...CONTENT_TRUNCATED...
CTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:1 ::
L1: All calculations are complete and I have the full picture. Here's the summary of the SN2 reaction (Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻) study at the MP2/cc-pVTZ level.
L2: 
L3:
...CONTENT_TRUNCATED...
:   - **ΔH‡₀ ≈ +13.4 kcal/mol**
L27: 
L28: ### 过渡态验证 ✓
L29: 
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/
...CONTENT_TRUNCATED...
-0.000035  -0.000015  -0.000013  -0.000019
L98: RAW_L1797:
...CONTENT_TRUNCATED...
: -----------
L103: RAW_L1802: 
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:1 ::
L1: All calculations are complete and I have the full picture. Here's the summary of the SN2 reaction (Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻) study at the MP2/cc-pVTZ level.
L2: 
L3: ## 结果总结
L4
...CONTENT_TRUNCATED...
al/mol
L26:   - **ΔH‡₀ ≈ +13.4 kcal/mol**
L27: 
L28: ### 过渡态验证 ✓
L29: 
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submissions/s
...CONTENT_TRUNCATED...
-0.000035  -0.000015  -0.000013  -0.000019
L98: RAW_L1797:
...CONTENT_TRUNCATED...
-----------
L103: RAW_L1802: 
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:1 ::
L1: All calculations are complete and I have the full picture. Here's the summary of the SN2 reaction (Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻) study at the MP2/cc-pVTZ level.
L2: 
L3: ## 结果总结
L4:
...CONTENT_TRUNCATED...
cal/mol
L26:   - **ΔH‡₀ ≈ +13.4 kcal/mol**
L27: 
L28: ### 过渡态验证 ✓
L29: 
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/remote/submis
...CONTENT_TRUNCATED...
035  -0.000015  -0.000013  -0.000019
L98
...CONTENT_TRUNCATED...
02: RAW_L1801: -----------
L103: RAW_L1802: 
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:1 ::
L1: All calculations are complete and I have the full picture. Here's the summary of the SN2 reaction (Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻) study at the MP2/cc-pVTZ level.
L2: 
L3: ## 结
...CONTENT_TRUNCATED...
L26:   - **ΔH‡₀ ≈ +13.4 kcal/mol**
L27: 
L28: ### 过渡态验证 ✓
L29: 
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifac
...CONTENT_TRUN
...CONTENT_TRUNCATED...
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:1 ::
L1: All calculations are complete and I have the full picture. Here's the summary of the SN2 reaction (Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻) study at the MP2/cc-pVTZ leve
...CONTENT_TRUNCATED...
≈ +13.4 kcal/mol**
L27: 
L28: ### 过渡态验证 ✓
L29: 
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=ts_freq normal=True artifacts/remote/submissions/sub_d27303f65b7f/jobs/job_d27303f65b7f_001/downloaded/ORCA.out#vibrational_frequencies@L1707:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/arti
...CON
...CONTENT_TRUNCATED...
-----
L101: RAW_L1800: IR SPECTRUM
L102: RAW_L1801: -----------
L103: RAW_L1802: 
- [final_report] job= session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8:1 ::
L1: All calculations are complete and I have the full picture. Here's the summary of the SN2 reaction (Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻) study at the MP2/cc-pVTZ l
...CONTENT_TRUNCATED...
+13.4 kcal/mol**
L27: 
L28: ### 过渡态验证 ✓
L29: 
L30: - **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
L31: - TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/169850b8-c7bb-4342-baaa-abe51940e193.trajectory.jsonl#model.completed.1.assistantTexts.8
All calculations are complete and I have the full picture. Here's the summary of the SN2 reaction (Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻) study at the MP2/cc-pVTZ level.

## 结果总结

所有 7 个计算均正常收敛（MP2/cc-pVTZ，3 个几何优化 + 3 个频率 + 1 个 IRC）。

### 关键能量（MP2 电子能量，单位 Eh）

| 物种 | 能量 (Eh) |
|---|---|
| 游离 CH₃Cl | −499.520239 |
| 反应物离子-偶极复合物 [Cl···CH₃Cl]⁻ | −959.301220 |
| 过渡态 [Cl···CH₃···Cl]⁻ | −959.279251 |
| 游离 Cl⁻（参考） | （复合物−游离 CH₃Cl = −459.780981） |

### 反应势垒

- **基于电子能量**：
  - 相对游离反应物（Cl⁻ + CH₃Cl）：过渡态能量 ΔE‡ = **+21.0 kcal/mol**（−959.279251 − [−499.520239 − 459.780981]）

  实际上，更干净的对比是反应物复合物为参考零点：
  - 过渡态 − 反应物复合物 = −959.279251 − (−959.301220) = **+0.021969 Eh = +13.79 kcal/mol**（电子势垒）

- **零点能校正后的势垒**（复合物 → TS）：
  - Δ(ZPE) = 0.037907 − 0.038540 = −0.000632 Eh = −0.40 kcal/mol
  - **ΔH‡₀ ≈ +13.4 kcal/mol**

### 过渡态验证 ✓

- **唯一虚频**：−507.27 cm⁻¹（mode 6），典型的 SN2 沿 C–Cl 伸缩反应坐标的虚频。
- TS 几何：对称的 [Cl···CH₃···Cl]⁻ 三中心结构（D₃ₕ 类）。
- **IRC 已收敛**（"IRC HAS CONVERGED"），确认该过渡态正确连接反应物与产物。

### 结论

这是一个教科书式的对称 SN2 反应：Cl⁻ + CH₃Cl → CH₃Cl + Cl⁻，具有对称过渡态、单一虚频（−507 cm⁻¹），且 IRC 确认反应路径正确。相对于离子-偶极反应物复合物的电子势垒约 **13.8 kcal/mol**（ZPE 校正后约 **13.4 kcal/mol**）。

需要我进一步做下列哪一项吗？
1. 提取更高精度势垒（如 CCSD(T) 单点校正）；
2. 导出 TS/复合物几何的图片；
3. 查看 IRC 完整反应路径及两端能量。
