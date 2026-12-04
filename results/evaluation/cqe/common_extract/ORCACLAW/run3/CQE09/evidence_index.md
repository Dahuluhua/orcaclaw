# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 3
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run3\CQE09
Indexed calculations=4; normal terminations=3; logical jobs=3; scientific artifacts=50
Artifact extensions: .engrad=4, .err=4, .hess=3, .inp=3, .json=11, .jsonl=3, .opt=2, .png=2, .txt=8, .xyz=10

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
irc_from_ts | 2/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C IRC TightSCF | -1/1 | -959.279236059543/-959.23586829/-959.26803584 | ;0 | DIPOLE;IRC;MECP_CI;MOLECULAR_DYNAMICS;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt;ORCA_IRC_B.xyz;ORCA_IRC_F.xyz
reactant_opt_numfreq | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C Opt NumFreq TightOpt TightSCF | -1/1 | -959.301181398599/-959.25633939/-959.29175872 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz;reactants_sepa...
ts_optts_numfreq | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C OptTS NumFreq TightOpt TightSCF | -1/1 | -959.279236131898/-959.23587079/-959.26803839 | -507.0;1 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | chloride___methyl_chloride_sn2.xyz;ORCA.engrad;ORCA.hess;ORCA.opt;ORCA....

## High-value scientific sidecars
- artifacts/images/reactant_complex_optimized_structure.png | bytes=19804
- artifacts/images/ts_optimized_structure.png | bytes=18063
- artifacts/inputs/chloride___methyl_chloride_sn2.xyz | bytes=292
- artifacts/inputs/reactants_separated.xyz | bytes=322
- artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORCA.hess | bytes=18054
- artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/download
...CONTENT_TRUNCATED...
loaded/ORCA.xyz | bytes=503
- artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/bundle/reactants_separated.xyz | bytes=322
- artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.hess | bytes=18291
- artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.xyz | bytes=503
- artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/reactants_separated.xyz | bytes=322

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [trace] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.jsonl#L29:assistant_tool_batch:6 ::
L1: timestamp=2026-09-13T05:49:32.876Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orc
...CONTENT_TRUNCATED...
00, "nprocs": 4}, "retain_output_files"
...CONTENT_TRUNCATED...
ride_sn2_20260913_134656_d10c7eed"}
- [structured] job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts
...CONTENT_TRUNCATED...
550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [trace] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.jsonl#L29:assistant_tool_batch:6 ::
L1: timestamp=2026-09-13T05:49:32.876Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_re
...CONTENT_TRUNCATED...
00, "mem_mb": 16000, "nprocs": 4}, "retain_output_files": ["reactant_opt_numfreq.xyz"],
...CONTENT_TRUNCATED...
20260913_134656_d10c7eed"}
- [structured] job=irc_from_ts normal=True artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORCA.out#irc_path@L2034:8 ::
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloade
...CONTENT_TRUNCATED...
additional citations
L106: RAW_L2132: 
L107: RAW_L2133:   1. Neese,F.
L108: RAW_L2134:      Approximate second-order SCF convergence for spin unrestricted wavefunctions

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [trace] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.jsonl#L29:assistant_tool_batch:6 ::
L1: timestamp=2026-09-13T05:49:32.876Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_
...CONTENT_TRUNCATED...
": 3000, "mem_mb": 16000, "nprocs": 4}, "retain_output_files": ["reactant_opt_numfreq.xyz"], "run_id":
...CONTENT_TRUNCATED...
34656_d10c7eed"}
- [structured] job=irc_from_ts normal=True artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORCA.out#irc_path@L2034:8 ::
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORC
...CONTENT_TRUNCATED...
onal additional citations
L106: RAW_L2132: 
L107: RAW_L2133:   1. Neese,F.
L108: RAW_L2134:      Approximate second-order SCF convergence for spin unrestricted wavefunctions

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [trace] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.jsonl#L29:assistant_tool_batch:5 ::
L1: timestamp=2026-09-13T05:49:32.876Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_o
...CONTENT_TRUNCATED...
em_mb": 16000, "nprocs": 4}, "retain_output_files": ["reactant_opt_numf
...CONTENT_TRUNCATED...
134656_d10c7eed"}
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/sub
...CONTENT_TRUNCATED...
000020   0.000034
L98: RAW_L18879: 
L99: RAW_L18880: 
L100: RAW_L18881: -----------
L101: RAW_L18882: IR SPECTRUM
L102: RAW_L18883: -----------
L103: RAW_L18884: 

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=reactants_separated artifacts/inputs/reactants_separated.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/inputs/reactants_separated.xyz
L3: atom_count
...CONTENT_TRUNCATED...
09
L10: Cl -4.92447414 0.70902912 -4.45524614
L11: H -1.84051732 -0.47270692 -1.87549779
L12: H -2.11231416 -0.59464365 -3.63832058
L13: H -0.44773385 -0.47895013 -2.99639096
- [geometry] job=ORCA artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_6a55f8359983/jobs/job_
...CONTENT_TRUNCATED...
4992020
L10: Cl -0.00000000 -0.00000197 -2.12772787
L11: H 0.00000000 1.06815122 0.14995937
L12: H 0.92504601 -0.53407538 0.14996012
L13: H -0.92504601 -0.53407538 0.14996012

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=reactants_separated artifacts/inputs/reactants_separated.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/inputs/reactants_separated.xyz
L3:
...CONTENT_TRUNCATED...
-4.92447414 0.70902912 -4.45524614
L11: H -1.84051732 -0.47270692 -1.87549779
L12: H -2.11231416 -0.59464365 -3.63832058
L13: H -0.44773385 -0.47895013 -2.99639096
- [geometry] job=ORCA artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_6a55f8359983
...CONTENT_TRUNCATED...
0: Cl -0.00000000 -0.00000197 -2.12772787
L11: H 0.00000000 1.06815122 0.14995937
L12: H 0.92504601 -0.53407538 0.14996012
L13: H -0.92504601 -0.53407538 0.14996012

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=reactants_separated artifacts/inputs/reactants_separated.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/inputs/reactants_separated.xyz
L3: atom_
...CONTENT_TRUNCATED...
0: Cl -4.92447414 0.70902912 -4.45524614
L11: H -1.84051732 -0.47270692 -1.87549779
L12: H -2.11231416 -0.59464365 -3.63832058
L13: H -0.44773385 -0.47895013 -2.99639096
- [geometry] job=ORCA artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_6a55f8359983/jobs
...CONTENT_TRUNCATED...
20
L10: Cl -0.00000000 -0.00000197 -2.12772787
L11: H 0.00000000 1.06815122 0.14995937
L12: H 0.92504601 -0.53407538 0.14996012
L13: H -0.92504601 -0.53407538 0.14996012

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=reactants_separated artifacts/inputs/reactants_separated.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/inputs/reactants_separated.xyz
L3: atom_count=6
...CONTENT_TRUNCATED...
5409
L10: Cl -4.92447414 0.70902912 -4.45524614
L11: H -1.84051732 -0.47270692 -1.87549779
L12: H -2.11231416 -0.59464365 -3.63832058
L13: H -0.44773385 -0.47895013 -2.99639096
- [geometry] job=ORCA artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a
...CONTENT_TRUNCATED...
.14992020
L10: Cl -0.00000000 -0.00000197 -2.12772787
L11: H 0.00000000 1.06815122 0.14995937
L12: H 0.92504601 -0.53407538 0.14996012
L13: H -0.92504601 -0.53407538 0.14996012

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.81, 974
...CONTENT_TRUNCATED...
026  -0.000020
...CONTENT_TRUNCATED...
structured] job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 65.77, 66.40, 113.13, 673.44, 993.61, 994.08
...CONTENT_TRUNCATED...
626   0.015551   0.550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.81, 974.81, 1
...CONTENT_TRUNCATED...
-0.000026  -0.000020   0.000034
L
...CONTENT_TRUNCATED...
job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 65.77, 66.40, 113.13, 673.44, 993.61, 994.08, 1325
...CONTENT_TRUNCATED...
-0.380626   0.015551   0.550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.81, 9
...CONTENT_TRUNCATED...
6  -0.0
...CONTENT_TRUNCATED...
- [structured] job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 65.77, 66.40, 113.13, 673.44, 993.61, 994.
...CONTENT_TRUNCATED...
6   0.015551   0.550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.81, 97
...CONTENT_TRUNCATED...
26  -0.0000
...CONTENT_TRUNCATED...
[structured] job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 65.77, 66.40, 113.13, 673.44, 993.61, 994.0
...CONTENT_TRUNCATED...
26   0.015551   0.550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.81, 974.81, 1057.47,
...CONTENT_TRUNCATED...
00086  -0.000026  -0.000020   0.000034
L98: RAW_L188
...CONTENT_TRUNCATED...
pt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 65.77, 66.40, 113.13, 673.44, 993.61, 994.08, 1325.26, 14
...CONTENT_TRUNCATED...
23236  -0.380626   0.015551   0.550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.81
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
18884: 
- [structured] job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 65.77, 66.40, 113.13, 673.44, 993.61, 9
...CONTENT_TRUNCATED...
0.015551   0.550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.81, 974.81
...CONTENT_TRUNCATED...
000026  -0.000020
...CONTENT_TRUNCATED...
ured] job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 65.77, 66.40, 113.13, 673.44, 993.61, 994.08, 1
...CONTENT_TRUNCATED...
380626   0.015551   0.550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/bundle/ORCA.inp:1 ::
L1: ! RI-MP2 cc-pVTZ cc-pVTZ/C Opt NumFreq TightOpt TightSCF
L2: %pal nprocs 4 end
L3: %maxcore 3000
L4: %geom
L5:   MaxIter 100
L6: end
L7: * xyzfile -1 1 reactants_separated.xyz
- [orca_input] job=irc_from_ts normal=True artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/bundle/ORCA.inp:4 ::
L2: %pal nprocs 8 end
L3: %maxcore 3000
L4: %irc
L5:   MaxIter 60
L6:   Direction both
L7:   InitHess calc_numfreq
L8: end
L9: * xyz -1 1
L10:   Cl         -0.00000000000971
...CONTENT_TRUNCATED...
0.14992019620797
L12:   Cl         -0.00000000000878     -0.00000197427222     -2.12772786732123
L13:   H           0.00000000000399      1.06815121894594      0.14995936532640

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=irc_from_ts normal=True artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORCA.out#irc_path@L2034:14 ::
L8: RAW_L2034:                        IRC PATH SUMMARY              
L9: RAW_L2035: ---------------------------------------------------------------
L10: RAW_L2036: All gradients are in Eh
...CONTENT_TRUNCATED...
: List of optional additional citations
L106: RAW_L2132: 
L107: RAW_L2133:   1. Nees
...CONTENT_TRUNCATED...
req normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.81, 974.81, 1057.47, 142
...CONTENT_TRUNCATED...
0.000086  -0.000026  -0.000020   0.000034
L98: RAW_L18879: 
L99: RAW_L18880: 
L100: RAW_L18881: -----------
L101: RAW_L18882: IR SPECTRUM
L102: RAW_L18883: -----------
L103: RAW_L18884: 

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=irc_from_ts normal=True artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORCA.out#irc_path@L2034:14 ::
L8: RAW_L2034:                        IRC PATH SUMMARY              
L9: RAW_L2035: ---------------------------------------------------------------
L10: RAW_L2036: All gradients are in Eh
...CONTENT_TRUNCATED...
: List of optional additional citations
L106: RAW_L2132: 
L107: RAW_L2133:   1. Nees
...CONTENT_TRUNCATED...
req normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.81, 974.81, 1057.47, 142
...CONTENT_TRUNCATED...
0.000086  -0.000026  -0.000020   0.000034
L98: RAW_L18879: 
L99: RAW_L18880: 
L100: RAW_L18881: -----------
L101: RAW_L18882: IR SPECTRUM
L102: RAW_L18883: -----------
L103: RAW_L18884: 

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.00, 219.87, 219.88, 241.24, 974.8
...CONTENT_TRUNCAT
...CONTENT_TRUNCATED...
_L18884: 
- [structured] job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 65.77, 66.40, 113.13, 673.44, 993.61,
...CONTENT_TRUNCATED...
0.015551   0.550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submi
...CONTENT_TRUNCAT
...CONTENT_TRUNCATED...
_L18884: 
- [structured] job=reactant_opt_numfreq normal=True artifacts/remote/submissions/sub_c8b999c53210/jobs/job_c8b999c53210_001/downloaded/ORCA.out#vibrational_frequencies@L29453:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submi
...CONTENT_TRUNCATED...
0.015551   0.550689
L98: RAW_L29543: 
L99: RAW_L29544: 
L100: RAW_L29545: -----------
L101: RAW_L29546: IR SPECTRUM
L102: RAW_L29547: -----------
L103: RAW_L29548: 

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_6a55f8359
...CONTENT_TRUNCATED...
000086  -0.000026  -0.000020   0.000034
L98: RAW_L18879
...CONTENT_TRUNCATED...
-
L103: RAW_L18884: 
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY, VIBRATIONAL FREQUENCIES, IRC PATH SUMMARY) of run `candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_
...CONTENT_TRUNCATED...
0.000026  -0.000020   0.000034
...CONTENT_TRUNCATED...
RAW_L18883: -----------
L103: RAW_L18884: 
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY, VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
n_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=irc_from_ts normal=True artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORCA.out#irc_path@L2034:8 ::
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORCA
...CONTENT_TRUNCATED...
ional additional citations
L106: RAW_L2132: 
L10
...CONTENT_TRUNCATED...
vergence for spin unrestricted wavefunctions
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY, VIBRATIONAL FRE
...CONTENT_TRUNCATED...
_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=irc_from_ts normal=True artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORCA.out#irc_path@L2034:8 ::
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_531c4d7ac2a2/jobs/job_531c4d7ac2a2_001/downloaded/ORCA.
...CONTENT_TRUNCATED...
tional additional citations
L106: RAW_L2132: 
L10
...CONTENT_TRUNCATED...
rgence for spin unrestricted wavefunctions
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY, VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
n_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/
...CONTENT_TRUNCATED...
0026  -0.000020
...CONTENT_TRUNCATED...
UM
L102: RAW_L18883: -----------
L103: RAW_L18884: 
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY, VIBRATIONAL
...CONTENT_TRUNCATED...
loride_methyl_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_6a55f8
...CONTENT_TRUNCATED...
086  -0.000026  -0.000020   0.000034
L98: RAW_L18
...CONTENT_TRUNCATED...
-
L103: RAW_L18884: 
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY, VIBRATIONAL FREQUENCIES, IRC PATH SUMMARY) of run `candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_6a55f83
...CONTENT_TRUNCATED...
0086  -0.000026  -0.000020   0.000034
L98: RAW_L1
...CONTENT_TRUNCATED...
-
L103: RAW_L18884: 
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY, VIBRATIONAL FREQUENCIES, IRC PATH SUMMARY) of run `candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/submissions/sub_
...CONTENT_TRUNCATED...
0.000026  -0.000020   0.000034
...CONTENT_TRUNCATED...
RAW_L18883: -----------
L103: RAW_L18884: 
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY, VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
n_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/remote/
...CO
...CONTENT_TRUNCATED...
1: RAW_L18882: IR SPECTRUM
L102: RAW_L18883: -----------
L103: RAW_L18884: 
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY,
...CONTENT_TRUNCATED...
l_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=ts_optts_numfreq normal=True artifacts/remote/submissions/sub_6a55f8359983/jobs/job_6a55f8359983_001/downloaded/ORCA.out#vibrational_frequencies@L18789:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/r
...CONTENT_TRUNCATED...
-
L101: RAW_L18882: IR SPECTRUM
L102: RAW_L18883: -----------
L103: RAW_L18884: 
- [final_report] job= session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9:56 ::
L53: 
L54: ## 5. Evidence provenance
L55: 
L56: All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERG
...CONTENT_TRUNCATED...
hloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/60ecefc2-d2bf-48b7-b8f8-635896172417.trajectory.jsonl#model.completed.5.assistantTexts.9
All evidence is collected and reconciled. Here is the final report.

---

# Transition State of Chloride Attack on Methyl Chloride (Identity Sₙ2)

**Level of theory:** RI-MP2/cc-pVTZ (with cc-pVTZ/C auxiliary basis), ORCA 6.0.0
**System:** Cl⁻ + CH₃Cl → ClCH₃ + Cl⁻ (identity Sₙ2, charge −1, singlet)

## 1. Stationary points located

| Species | Status | Frequencies | E(el) / Eh | H / Eh (298 K) | G / Eh (298 K) |
|---|---|---|---|---|---|
| Reactant ion–dipole complex Cl⁻···CH₃Cl | Min (all real) | 65.8, 66.4, 113.1 … 3282 cm⁻¹, no imaginary | −959.30118135 | −959.25633939 | −959.29175872 |
| Transition state [Cl···CH₃···Cl]⁻ | 1st-order saddle | **−507.00 cm⁻¹ (single imaginary)** | −959.27923610 | −959.23587079 | −959.26803839 |

The transition state is a **C₃ᵥ-symmetric linear [Cl···CH₃···Cl]⁻** structure with equal incipient C–Cl distances of **2.278 Å** and a (nearly) planar CH₃ group. The single imaginary mode (−507 cm⁻¹) corresponds to the antisymmetric Cl···C···Cl stretch — the reaction coordinate.

![TS structure](images/ts_optimized_structure.png)
![Reactant complex structure](images/reactant_complex_optimized_structure.png)

## 2. IRC validation of connectivity

An IRC was integrated in **both** directions from the converged TS (numerical Hessian, `InitHess calc_numfreq`). The resulting path is symmetric and monotonic:

- **TS** sits at the summit (E = −959.279236 Eh, max gradient 3.6×10⁻⁵ Eh/Bohr).
- **Forward** and **backward** branches each d
...CONTENT_TRUNCATED...
- The computed barrier is of the **gas-phase identity Sₙ2** type. The reference state is the pre-reaction **ion–dipole complex**, not infinitely separated Cl⁻ + CH₃Cl; referencing the fully separated fragments would remove the shallow well and alter the barrier by that binding energy.
- The **negative ΔS‡** is expected: two free fragments associate into a single, more constrained TS (loss of translational/rotational freedom).
- Thermochemistry uses the rigid-rotor/harmonic-oscillator (RRHO) approximation with the Grimme quasi-RRHO correction (`Quasi RRHO = True`), standard for an ideal gas at 1 atm, 298.15 K.
- The point group was detected as **C₃ᵥ (symmetry number 3)**; the near-degenerate low rotational constants confirm the TS is very close to, but not exactly, D₃ₕ. This has a negligible effect on the reported barrier but is noted for completeness.
- MP2 analytic Hessians are disabled in ORCA 6.0 (the first IRC attempt with `InitHess calc_anfreq` failed); both the frequency and IRC Hessians were therefore evaluated numerically via NumFreq, which is consistent across all three jobs.

## 5. Evidence provenance

All values were read from the parsed ORCA output sections (INNER ENERGY, ENTHALPY, ENTROPY, GIBBS FREE ENERGY, VIBRATIONAL FREQUENCIES, IRC PATH SUMMARY) of run `candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed` (jobs `job_6a55f8359983_001` for the TS, `job_c8b999c53210_001` for the reactant, `job_531c4d7ac2a2_001` for the IRC).
