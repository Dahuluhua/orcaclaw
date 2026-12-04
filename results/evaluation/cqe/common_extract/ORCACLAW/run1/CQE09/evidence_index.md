# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 1
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run1\CQE09
Indexed calculations=5; normal terminations=4; logical jobs=4; scientific artifacts=43
Artifact extensions: .engrad=4, .err=5, .hess=2, .inp=5, .json=8, .jsonl=3, .opt=2, .png=1, .txt=9, .xyz=4

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
reactant_freq | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C RIJCOSX TightSCF NumFreq | -1/1 | -959.301313368397/-959.25645356/-959.29181254 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
reactant_opt | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C RIJCOSX TightSCF Opt | -1/1 | -959.301313382968// | ;0 | DIPOLE;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
ts_freq_irc | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C RIJCOSX TightSCF NumFreq IRC | -1/1 | -959.279399527545/-959.23600112/-959.26919447 | -507.11;1 | DIPOLE;IRC;MECP_CI;MOLECULAR_DYNAMICS;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt;ORCA_IRC_B.xyz;...
ts_opt | 2/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C RIJCOSX TightSCF OptTS | -1/1 | -959.279399429683// | ;0 | DIPOLE;POPULATIONS | ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz

## High-value scientific sidecars
- artifacts/images/ts_optimized_structure.png | bytes=17844
- artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.hess | bytes=18291
- artifacts/remote/submissions/sub_8076abbcb944/jobs/job_8076abbcb944_001/downloaded/ORCA.xyz | bytes=503
- artifacts/remote/submissions/sub_ec8210c66a55/jobs/job_ec8210c66a55_001/downloaded/ORCA.xyz | bytes=503
- artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.hess | bytes=18291
- artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA_IRC_B.xyz | bytes=509
- artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA_IRC_F.xyz | bytes=509

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [trace] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.jsonl#L64:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:13:03.699Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orc
...CONTENT_TRUNCATED...
_opt.inp"], "resources": {"maxcore_mb":
...CONTENT_TRUNCATED...
3cl_sn2_reaction_20260910_185636_49f484aa"}
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remot
...CONTENT_TRUNCATED...
5   0.000007
L98: RAW_L2032: 
L99: RAW_L2033: 
L100: RAW_L2034: -----------
L101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [trace] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.jsonl#L64:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T11:13:03.699Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_re
...CONTENT_TRUNCATED...
["inputs/reactant_opt.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 26000, "nprocs"
...CONTENT_TRUNCATED...
20260910_185636_49f484aa"}
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#irc_path@L2305:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_f299b52ffbc7/j
...CONTENT_TRUNCATED...
155 104109
L106: RAW_L2403:      doi.org/doi: 10.1063/5.0058766.
L107: RAW_L2404:   6. Neese,F.
L108: RAW_L2405:      The SHARK Integral Generation and Digestion System

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [trace] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.jsonl#L64:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T11:13:03.699Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_
...CONTENT_TRUNCATED...
hs": ["inputs/reactant_opt.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 26000, "nprocs": 8}, "run
...CONTENT_TRUNCATED...
85636_49f484aa"}
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#irc_path@L2305:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_f299b52ffbc7/jobs/j
...CONTENT_TRUNCATED...
2021 155 104109
L106: RAW_L2403:      doi.org/doi: 10.1063/5.0058766.
L107: RAW_L2404:   6. Neese,F.
L108: RAW_L2405:      The SHARK Integral Generation and Digestion System

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [trace] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.jsonl#L64:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T11:13:03.699Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_o
...CONTENT_TRUNCATED...
ts/reactant_opt.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 2600
...CONTENT_TRUNCATED...
910_185636_49f484aa"}
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissio
...CONTENT_TRUNCATED...
9  -0.000005   0.000007
L98: RAW_L2032: 
L99: RAW_L2033: 
L100: RAW_L2034: -----------
L101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=ORCA artifacts/remote/submissions/sub_8076abbcb944/jobs/job_8076abbcb944_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_8076abbcb944/jobs/job_8076ab
...CONTENT_TRUNCATED...
28668229
L10: H -0.00003974 1.02223522 1.63322127
L11: H -0.88530545 -0.51109355 1
...CONTENT_TRUNCATED...
[structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_7ba50
...CONTENT_TRUNCATED...
80  -0.000349  -0.000005   0.000007
L98: RAW_L2032: 
L99: RAW_L2033: 
L100: RAW_L2034: -----------
L101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=ORCA artifacts/remote/submissions/sub_8076abbcb944/jobs/job_8076abbcb944_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_8076abbcb944/jobs/
...CONTENT_TRUNCATED...
10: H -0.00003974 1.02223522 1.63322127
L11: H -0.88530
...CONTENT_TRUNCATED...
04533 -0.52869118
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions
...CONTENT_TRUNCATED...
349  -0.000005   0.000007
L98: RAW_L2032: 
L99: RAW_L2033: 
L100: RAW_L2034: -----------
L101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=ORCA artifacts/remote/submissions/sub_8076abbcb944/jobs/job_8076abbcb944_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_8076abbcb944/jobs/job_8
...CONTENT_TRUNCATED...
229
L10: H -0.00003974 1.02223522 1.63322127
L11: H -0.88530545 -0.5
...CONTENT_TRUNCATED...
2869118
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_
...CONTENT_TRUNCATED...
0.000349  -0.000005   0.000007
L98: RAW_L2032: 
L99: RAW_L2033: 
L100: RAW_L2034: -----------
L101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=ORCA artifacts/remote/submissions/sub_8076abbcb944/jobs/job_8076abbcb944_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_8076abbcb944/jobs/job_8076abbc
...CONTENT_TRUNCATED...
1.28668229
L10: H -0.00003974 1.02223522 1.63322127
L11: H -0.88530545 -0.51109355 1.633
...CONTENT_TRUNCATED...
uctured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_7ba507a
...CONTENT_TRUNCATED...
0080  -0.000349  -0.000005   0.000007
L98: RAW_L2032: 
L99: RAW_L2033: 
L100: RAW_L2034: -----------
L101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05, 997.53
...CONTENT_TRUNCATED...
-0.000349  -0.0000
...CONTENT_TRUNCATED...
L2037: 
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#vibrational_frequencies@L1947:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.11, 219.12, 221.62, 242.44, 976.88, 979
...CONTENT_TRUNCATED...
0.001087   0.001661  -0.000767
L98: RAW_L2037: 
L99: RAW_L2038: 
L100: RAW_L2039: -----------
L101: RAW_L2040: IR SPECTRUM
L102: RAW_L2041: -----------
L103: RAW_L2042: 

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05, 997.53, 1327
...CONTENT_TRUNCATED...
0080  -0.000349  -0.000005   0.000007
...CONTENT_TRUNCATED...
ructured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#vibrational_frequencies@L1947:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.11, 219.12, 221.62, 242.44, 976.88, 979.60, 1
...CONTENT_TRUNCATED...
1024   0.001087   0.001661  -0.000767
L98: RAW_L2037: 
L99: RAW_L2038: 
L100: RAW_L2039: -----------
L101: RAW_L2040: IR SPECTRUM
L102: RAW_L2041: -----------
L103: RAW_L2042: 

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05, 997.
...CONTENT_TRUNCATED...
.000349  -0
...CONTENT_TRUNCATED...
AW_L2037: 
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#vibrational_frequencies@L1947:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.11, 219.12, 221.62, 242.44, 976.88, 9
...CONTENT_TRUNCATED...
.001087   0.001661  -0.000767
L98: RAW_L2037: 
L99: RAW_L2038: 
L100: RAW_L2039: -----------
L101: RAW_L2040: IR SPECTRUM
L102: RAW_L2041: -----------
L103: RAW_L2042: 

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05, 997.5
...CONTENT_TRUNCATED...
0.000349  -0.00
...CONTENT_TRUNCATED...
_L2037: 
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#vibrational_frequencies@L1947:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.11, 219.12, 221.62, 242.44, 976.88, 97
...CONTENT_TRUNCATED...
0.001087   0.001661  -0.000767
L98: RAW_L2037: 
L99: RAW_L2038: 
L100: RAW_L2039: -----------
L101: RAW_L2040: IR SPECTRUM
L102: RAW_L2041: -----------
L103: RAW_L2042: 

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05, 997.53, 1327.88, 14
...CONTENT_TRUNCATED...
-0.000080  -0.000349  -0.000005   0.000007
L98: RAW_L203
...CONTENT_TRUNCATED...
ob=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#vibrational_frequencies@L1947:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.11, 219.12, 221.62, 242.44, 976.88, 979.60, 1060.02,
...CONTENT_TRUNCATED...
0.001024   0.001087   0.001661  -0.000767
L98: RAW_L2037: 
L99: RAW_L2038: 
L100: RAW_L2039: -----------
L101: RAW_L2040: IR SPECTRUM
L102: RAW_L2041: -----------
L103: RAW_L2042: 

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05, 9
...CONTENT_TRUNCATED...
034
...CONTENT_TRUNCATED...
103: RAW_L2037: 
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#vibrational_frequencies@L1947:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.11, 219.12, 221.62, 242.44, 976.88
...CONTENT_TRUNCATED...
1087   0.001661  -0.000767
L98: RAW_L2037: 
L99: RAW_L2038: 
L100: RAW_L2039: -----------
L101: RAW_L2040: IR SPECTRUM
L102: RAW_L2041: -----------
L103: RAW_L2042: 

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05, 997.53, 1
...CONTENT_TRUNCATED...
0  -0.000349  -0.000005
...CONTENT_TRUNCATED...
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#vibrational_frequencies@L1947:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.11, 219.12, 221.62, 242.44, 976.88, 979.60
...CONTENT_TRUNCATED...
4   0.001087   0.001661  -0.000767
L98: RAW_L2037: 
L99: RAW_L2038: 
L100: RAW_L2039: -----------
L101: RAW_L2040: IR SPECTRUM
L102: RAW_L2041: -----------
L103: RAW_L2042: 

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/bundle/ORCA.inp:5 ::
L3: %pal nprocs 8 end
L4: 
L5: %irc
L6:   MaxIter 40
L7: end
L8: 
L9: * xyz -1 1
L10:   Cl   0.00000353406431     -0.00047096642361      2.11143622171584
L11:   C    -0.000001343
...CONTENT_TRUNCATED...
24070910     -2.44047507206855
L13:   H    -0.00000090654366      1.068113226
...CONTENT_TRUNCATED...
4     -0.16592531495863
- [orca_input] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/bundle/ORCA.inp:1 ::
L1: ! RI-MP2 cc-pVTZ cc-pVTZ/C RIJCOSX TightSCF NumFreq
L2: %maxcore 3000
L3: %pal nprocs 8 end
L4: 
L5: * xyz -1 1
L6:   Cl   0.00011422402804     -0.00015147637631      4.39253
...CONTENT_TRUNCATED...
522469520      1.63322126711334
L9:   H    -0.88530544776057     -0.51109354520252      1.63308227550488
L10:   H     0.88521776749436     -0.51108921958992      1.63316705334285

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#irc_path@L2305:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc
...CONTENT_TRUNCATED...
Chem. Phys., 2021 155 104109
L106: RAW_L2403:      doi.org/doi: 10.1063/5.0058766.
L1
...CONTENT_TRUNCATED...
req normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05, 997.53, 1327.88, 1479.4
...CONTENT_TRUNCATED...
0122  -0.000080  -0.000349  -0.000005   0.000007
L98: RAW_L2032: 
L99: RAW_L2033: 
L100: RAW_L2034: -----------
L101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#irc_path@L2305:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc
...CONTENT_TRUNCATED...
Chem. Phys., 2021 155 104109
L106: RAW_L2403:      doi.org/doi: 10.1063/5.0058766.
L1
...CONTENT_TRUNCATED...
req normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05, 997.53, 1327.88, 1479.4
...CONTENT_TRUNCATED...
0122  -0.000080  -0.000349  -0.000005   0.000007
L98: RAW_L2032: 
L99: RAW_L2033: 
L100: RAW_L2034: -----------
L101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 71.17, 76.57, 112.57, 673.18, 993.05,
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
L103: RAW_L2037: 
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#vibrational_frequencies@L1947:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.11, 219.12, 221.62, 242.44, 976.8
...CONTENT_TRUNCATED...
087   0.001661  -0.000767
L98: RAW_L2037: 
L99: RAW_L2038: 
L100: RAW_L2039: -----------
L101: RAW_L2040: IR SPECTRUM
L102: RAW_L2041: -----------
L103: RAW_L2042: 

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions
...CONTENT_TRUNCATED..
...CONTENT_TRUNCATED...
-
L103: RAW_L2037: 
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#vibrational_frequencies@L1947:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions
...CONTENT_TRUNCATED...
087   0.001661  -0.000767
L98: RAW_L2037: 
L99: RAW_L2038: 
L100: RAW_L2039: -----------
L101: RAW_L2040: IR SPECTRUM
L102: RAW_L2041: -----------
L103: RAW_L2042: 

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_7ba507a9f970/jo
...CONTENT_TRUNCATED...
2  -0.000080  -0.000349  -0.000005   0.000007
L98: RAW_L203
...CONTENT_TRUNCATED...
-----
L103: RAW_L2037: 
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:48 ::
L42: 
L43: ```
L44: mode  6:   -507.11 cm⁻¹  ***imaginary mode***
L45: modes 7–17: 219.12 … 3439.05 cm⁻¹  (all real)
L46: ```
L47: 
L48: The single imaginary mode (−507 cm⁻¹) correspon
...CONTENT_TRUNCATED...
---|---|---|
L64: | Reactant complex (Cl⁻···CH₃Cl) | −959.301313 | −959.256454 | −959.291813 | 22.19 |
L65: | Transition state | −959.279399 | −959.236001 | −959.269194 | 20.83 |
L66: 

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_7ba507
...CONTENT_TRUNCATED...
080  -0.000349  -0.000005   0.0000
...CONTENT_TRUNCATED...
RAW_L2036: -----------
L103: RAW_L2037: 
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:50 ::
L46: ```
L47: 
L48: The single imaginary mode (−507 cm⁻¹) corresponds to the asymmetric Cl–C–Cl stretch — the reaction coordinate in which one C–Cl bond lengthens while the ot
...CONTENT_TRUNCATED...
.
L79: - The negative vibrational energies (thermal contributions) reflect standard ideal-gas RRHO treatment including the quasi-RRHO correction for low-frequency modes.
L80: 

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#irc_path@L2305:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_f299b52ffbc7/jobs/jo
...CONTENT_TRUNCATED...
2021 155 104109
L106: RAW_L2403:      doi.org/do
...CONTENT_TRUNCATED...
RK Integral Generation and Digestion System
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:51 ::
L45: modes 7–17: 219.12 … 3439.05 cm⁻¹  (all real)
L46: ```
L47: 
L48: The single imaginary mode (−507 cm⁻¹) corresponds to the asymmetric Cl–C–Cl stretch — the reaction coor
...CONTENT_TRUNCATED...
−959.236001 | −959.269194 | 20.83 |
L66: 
L67: Activation parameters relative to the reactant ion–dipole complex:
L68: 
L69: - **ΔH‡ = H(TS) − H(reactant) = +12.83 kcal/mol**

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=ts_freq_irc normal=True artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job_f299b52ffbc7_001/downloaded/ORCA.out#irc_path@L2305:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_f299b52ffbc7/jobs/job
...CONTENT_TRUNCATED...
, 2021 155 104109
L106: RAW_L2403:      doi.org/d
...CONTENT_TRUNCATED...
K Integral Generation and Digestion System
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:51 ::
L45: modes 7–17: 219.12 … 3439.05 cm⁻¹  (all real)
L46: ```
L47: 
L48: The single imaginary mode (−507 cm⁻¹) corresponds to the asymmetric Cl–C–Cl stretch — the reaction coord
...CONTENT_TRUNCATED...
−959.236001 | −959.269194 | 20.83 |
L66: 
L67: Activation parameters relative to the reactant ion–dipole complex:
L68: 
L69: - **ΔH‡ = H(TS) − H(reactant) = +12.83 kcal/mol**

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_7b
...CONTENT_TRUNCATED...
-0.000349  -0.000005
...CONTENT_TRUNCATED...
RUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:96 ::
L90: ---
L91: 
L92: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/i
...CONTENT_TRUNCATED...
cm⁻¹) and a symmetric IRC connecting equivalent reactant/product minima, with **ΔG‡ = +14.19 kcal/mol, ΔH‡ = +12.83 kcal/mol, and ΔS‡ = −4.56 cal·mol⁻¹·K⁻¹** at 298.15 K.

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_7ba507a9f970
...CONTENT_TRUNCATED...
-0.000080  -0.000349  -0.000005   0.000007
L98: RAW_L
...CONTENT_TRUNCATED...
-----------
L103: RAW_L2037: 
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:96 ::
L90: ---
L91: 
L92: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/images/ts_o
...CONTENT_TRUNCATED...
mode (−507 cm⁻¹) and a symmetric IRC connecting equivalent reactant/product minima, with **ΔG‡ = +14.19 kcal/mol, ΔH‡ = +12.83 kcal/mol, and ΔS‡ = −4.56 cal·mol⁻¹·K⁻¹** at 298.15 K.

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_7ba507a9f970/
...CONTENT_TRUNCATED...
-0.000080  -0.000349  -0.000005   0.000007
L98: RAW_L
...CONTENT_TRUNCATED...
----------
L103: RAW_L2037: 
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:96 ::
L90: ---
L91: 
L92: MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/images/ts_op
...CONTENT_TRUNCATED...
mode (−507 cm⁻¹) and a symmetric IRC connecting equivalent reactant/product minima, with **ΔG‡ = +14.19 kcal/mol, ΔH‡ = +12.83 kcal/mol, and ΔS‡ = −4.56 cal·mol⁻¹·K⁻¹** at 298.15 K.

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submissions/sub_7ba507
...CONTENT_TRUNCATED...
080  -0.000349  -0.000005   0.0000
...CONTENT_TRUNCATED...
RAW_L2036: -----------
L103: RAW_L2037: 
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:36 ::
L30: | C | 0.000 | 0.000 | −0.163 |
L31: | Cl (entering) | 0.000 | −0.001 | −2.440 |
L32: | H | 0.000 | +1.068 | −0.166 |
L33: | H | −0.925 | −0.534 | −0.166 |
L34: | H | +0.9
...CONTENT_TRUNCATED...
was followed in **both** directions (forward and backward) starting from the TS:
L52: 
L53: | IRC direction | E(TS) start | E endpoint | ΔE (downhill) |
L54: |---|---|---|---|

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/submis
...CONTEN
...CONTENT_TRUNCATED...
101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:92 ::
L86: | TS NumFreq + IRC | `inputs/ts_freq_irc.inp` | 1 imaginary mode (−507 cm⁻¹); symmetric IRC |
L87: | Reactant optimization | `inputs/reactant_opt.inp` | C
...CONTENT_TRUNCATED...
symmetric IRC connecting equivalent reactant/product minima, with **ΔG‡ = +14.19 kcal/mol, ΔH‡ = +12.83 kcal/mol, and ΔS‡ = −4.56 cal·mol⁻¹·K⁻¹** at 298.15 K.

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=reactant_freq normal=True artifacts/remote/submissions/sub_7ba507a9f970/jobs/job_7ba507a9f970_001/downloaded/ORCA.out#vibrational_frequencies@L1942:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/remote/sub
...CONTENT_TRUNCATED...
---
L101: RAW_L2035: IR SPECTRUM
L102: RAW_L2036: -----------
L103: RAW_L2037: 
- [final_report] job= session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10:51 ::
L45: modes 7–17: 219.12 … 3439.05 cm⁻¹  (all real)
L46: ```
L47: 
L48: The single imaginary mode (−507 cm⁻¹) corresponds to the asymmetric Cl–C–Cl stretch —
...CONTENT_TRUNCATED...
.269194 | 20.83 |
L66: 
L67: Activation parameters relative to the reactant ion–dipole complex:
L68: 
L69: - **ΔH‡ = H(TS) − H(reactant) = +12.83 kcal/mol**

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/c5098dcb-4cca-46c3-b627-ba17d90c5207.trajectory.jsonl#model.completed.6.assistantTexts.10
I'll write the report using a direct file path via the shell isn't available for writing markdown through a dedicated tool — but I can use the `orca__write_orca_input_artifact` only for ORCA inputs. Instead, I'll write the report content directly in my response (the user asked to "generate a final markdown report"), and also save it to the workspace via a file write. Since there's no direct file-write tool exposed, I'll present the report inline.

Here is the complete final report:

---

# Transition State of the Cl⁻ + CH₃Cl (SN2) Reaction

**Method:** RI-MP2/cc-pVTZ (RIJCOSX, frozen core) · ORCA 6.0.0
**Level of thermochemistry:** ideal-gas RRHO (Quasi-RRHO for low modes), 298.15 K, 1 atm

## 1. Summary of Results

The symmetric gas-phase Sₙ2 exchange **Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻** was characterized. A symmetric transition state [Cl···CH₃···Cl]⁻ was located and verified by a single imaginary vibrational mode and by an intrinsic reaction coordinate that connects equivalent reactant/product ion–dipole complexes.

| Activation quantity | Value |
|---|---|
| **ΔE‡** (electronic) | **+13.75 kcal/mol** |
| **ΔH‡** (298.15 K) | **+12.83 kcal/mol** |
| **ΔG‡** (298.15 K) | **+14.19 kcal/mol** |
| **ΔS‡** (298.15 K) | **−4.56 cal·mol⁻¹·K⁻¹** |

## 2. Transition-State Geometry

The optimized TS is a nearly symmetric [Cl···C···Cl]⁻ arrangement (Cs point group):

| Atom | x (Å) | y (Å) | z (Å) |
|---|---|---|---|
| Cl (leaving) | 0.000 | −0.000 | +2.111 |
| C | 0.000
...CONTENT_TRUNCATED...
ethod caveat:** RI-MP2/cc-pVTZ gives a qualitatively correct description but is known to slightly underestimate/overestimate Sₙ2 central barriers depending on the system; the gas-phase chloride/methyl-chloride exchange has a net near-zero exothermicity and a small central barrier, consistent with the computed +13–14 kcal/mol electronic/activation barriers.
- The negative vibrational energies (thermal contributions) reflect standard ideal-gas RRHO treatment including the quasi-RRHO correction for low-frequency modes.

## 6. Evidence Artifacts

| Run | Input | Outcome |
|---|---|---|
| TS optimization | `inputs/ts_opt.inp` | Converged (`THE OPTIMIZATION HAS CONVERGED`) |
| TS NumFreq + IRC | `inputs/ts_freq_irc.inp` | 1 imaginary mode (−507 cm⁻¹); symmetric IRC |
| Reactant optimization | `inputs/reactant_opt.inp` | Converged ion–dipole complex |
| Reactant NumFreq | `inputs/reactant_freq.inp` | 12 real modes; thermochemistry extracted |

---

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/images/ts_optimized_structure.png

---

The task is complete. The transition state for the chloride attack on methyl chloride has been located at RI-MP2/cc-pVTZ, verified by a single imaginary mode (−507 cm⁻¹) and a symmetric IRC connecting equivalent reactant/product minima, with **ΔG‡ = +14.19 kcal/mol, ΔH‡ = +12.83 kcal/mol, and ΔS‡ = −4.56 cal·mol⁻¹·K⁻¹** at 298.15 K.
