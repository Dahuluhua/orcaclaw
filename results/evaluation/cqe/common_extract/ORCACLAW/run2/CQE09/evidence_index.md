# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 2
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run2\CQE09
Indexed calculations=7; normal terminations=5; logical jobs=3; scientific artifacts=79
Artifact extensions: .engrad=5, .err=7, .hess=3, .inp=3, .json=10, .jsonl=4, .opt=4, .png=1, .txt=12, .xyz=30

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
irc | 1/1 | NORMAL | ! MP2 RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF IRC | -1/1 | -959.279236058385/-959.23586738/-959.26738023 | ;0 | DIPOLE;IRC;MECP_CI;MOLECULAR_DYNAMICS;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt;ORCA_IRC_B.xyz;ORCA_IRC_F.xyz;ts_optimized...
reactant_opt | 1/1 | NORMAL | ! MP2 RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF Opt NumFreq | -1/1 | -959.301181102234/-959.25634823/-959.29069818 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.opt;ORCA.property.txt;ORCA.xyz;reactant_complex.xyz
ts_opt | 5/3 | NORMAL | ! MP2 RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF ScanTS NumFreq | -1/1 | -959.279236167060/-959.23586991/-959.26738279 | -507.04;1 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.001.xyz;ORCA.002.xyz;ORCA.003.xyz;ORCA.004.refined.xyz;ORCA.004.xyz;ORCA.005.xy...

## High-value scientific sidecars
- artifacts/images/ts_structure.png | bytes=18350
- artifacts/inputs/reactant_complex.xyz | bytes=279
- artifacts/inputs/ts_guess.xyz | bytes=272
- artifacts/inputs/ts_guess2.xyz | bytes=275
- artifacts/inputs/ts_optimized.xyz | bytes=360
- artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/bundle/reactant_complex.xyz | bytes=279
- artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.hes
...CONTENT_TRUNCATED...
cda5142600d4_001/bundle/ts_guess.xyz | bytes=272
- artifacts/remote/submissions/sub_cda5142600d4/jobs/job_cda5142600d4_001/downloaded/ts_guess.xyz | bytes=272
- artifacts/remote/submissions/sub_ece5711d2695/jobs/job_ece5711d2695_001/bundle/ts_guess.xyz | bytes=272
- artifacts/remote/submissions/sub_ece5711d2695/jobs/job_ece5711d2695_001/downloaded/ORCA.xyz | bytes=503
- artifacts/remote/submissions/sub_ece5711d2695/jobs/job_ece5711d2695_001/downloaded/ts_guess.xyz | bytes=272

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [trace] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.jsonl#L174:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T14:31:45.168Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orc
...CONTENT_TRUNCATED...
np"], "resources": {"maxcore_mb": 3000
...CONTENT_TRUNCATED...
thyl_chloride_sn2_20260910_210508_25586cb4"}
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts
...CONTENT_TRUNCATED...
4   0.212423
L98: RAW_L7511: 
L99: RAW_L7512: 
L100: RAW_L7513: -----------
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [trace] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.jsonl#L174:assistant_tool_batch:6 ::
L1: timestamp=2026-09-10T14:31:45.168Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_re
...CONTENT_TRUNCATED...
ts/reactant_opt.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 30000, "nprocs": 8},
...CONTENT_TRUNCATED...
ide_sn2_20260910_210508_25586cb4"}
- [structured] job=irc normal=True artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloaded/ORCA.out#irc_path@L2041:8 ::
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloade
...CONTENT_TRUNCATED...
additional citations
L106: RAW_L2139: 
L107: RAW_L2140:   1. Neese,F.
L108: RAW_L2141:      Approximate second-order SCF convergence for spin unrestricted wavefunctions

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [trace] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.jsonl#L174:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T14:31:45.168Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_orca_remote_
...CONTENT_TRUNCATED...
"inputs/reactant_opt.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 30000, "nprocs": 8}, "run_id":
...CONTENT_TRUNCATED...
260910_210508_25586cb4"}
- [structured] job=irc normal=True artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloaded/ORCA.out#irc_path@L2041:8 ::
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloaded/ORC
...CONTENT_TRUNCATED...
onal additional citations
L106: RAW_L2139: 
L107: RAW_L2140:   1. Neese,F.
L108: RAW_L2141:      Approximate second-order SCF convergence for spin unrestricted wavefunctions

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [trace] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.jsonl#L174:assistant_tool_batch:5 ::
L1: timestamp=2026-09-10T14:31:45.168Z; ORCA tool calls in same assistant turn=2; calls were issued as one concurrent tool-call batch
L2: TOOL_CALL orca__submit_o
...CONTENT_TRUNCATED...
ctant_opt.inp"], "resources": {"maxcore_mb": 3000, "mem_mb": 30000, "n
...CONTENT_TRUNCATED...
0910_210508_25586cb4"}
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/sub
...CONTENT_TRUNCATED...
8   0.123124   0.212423
L98: RAW_L7511: 
L99: RAW_L7512: 
L100: RAW_L7513: -----------
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=ORCA artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_
...CONTENT_TRUNCATED...
9362
L10: Cl -0.00000006 0.00000000 -3.06845085
L11: H 1.02228231 -0.00000000 -0.3
...CONTENT_TRUNCATED...
[structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub
...CONTENT_TRUNCATED...
51  -0.164188   0.123124   0.212423
L98: RAW_L7511: 
L99: RAW_L7512: 
L100: RAW_L7513: -----------
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=ORCA artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_2e62e8e188b8
...CONTENT_TRUNCATED...
Cl -0.00000006 0.00000000 -3.06845085
L11: H 1.02228231
...CONTENT_TRUNCATED...
532243 -0.31005040
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submi
...CONTENT_TRUNCATED...
188   0.123124   0.212423
L98: RAW_L7511: 
L99: RAW_L7512: 
L100: RAW_L7513: -----------
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=ORCA artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_2e62e8e188b8/jobs
...CONTENT_TRUNCATED...
L10: Cl -0.00000006 0.00000000 -3.06845085
L11: H 1.02228231 -0.0000
...CONTENT_TRUNCATED...
31005040
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submission
...CONTENT_TRUNCATED...
0.164188   0.123124   0.212423
L98: RAW_L7511: 
L99: RAW_L7512: 
L100: RAW_L7513: -----------
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=ORCA artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e
...CONTENT_TRUNCATED...
199362
L10: Cl -0.00000006 0.00000000 -3.06845085
L11: H 1.02228231 -0.00000000 -0.31005
...CONTENT_TRUNCATED...
ructured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:5 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_2
...CONTENT_TRUNCATED...
7851  -0.164188   0.123124   0.212423
L98: RAW_L7511: 
L99: RAW_L7512: 
L100: RAW_L7513: -----------
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62, 991.93
...CONTENT_TRUNCATED...
-0.164188   0.12312
...CONTENT_TRUNCATED...
AW_L7516: 
- [structured] job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#vibrational_frequencies@L45839:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.04, 219.87, 219.87, 241.29, 974.86, 974
...CONTENT_TRUNCATED...
009  -0.000007   0.000012
L98: RAW_L45929: 
L99: RAW_L45930: 
L100: RAW_L45931: -----------
L101: RAW_L45932: IR SPECTRUM
L102: RAW_L45933: -----------
L103: RAW_L45934: 

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62, 991.93, 1325
...CONTENT_TRUNCATED...
7851  -0.164188   0.123124   0.212423
...CONTENT_TRUNCATED...
- [structured] job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#vibrational_frequencies@L45839:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.04, 219.87, 219.87, 241.29, 974.86, 974.86, 1
...CONTENT_TRUNCATED...
0.000009  -0.000007   0.000012
L98: RAW_L45929: 
L99: RAW_L45930: 
L100: RAW_L45931: -----------
L101: RAW_L45932: IR SPECTRUM
L102: RAW_L45933: -----------
L103: RAW_L45934: 

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#casscf_scan@L31416:50 ::
L44: RAW_L31452: Energy Change            TolE     ....  5.0000e-06 Eh
L45: RAW_L31453: Max. Gradient            TolMAXG  ....  3.0000e-04 Eh/bohr
L46: RAW_L31454: RMS
...CONTENT_TRUNCATED...
97: RAW_L31505:      19. A(Cl
...CONTENT_TRUNCATED...
295411   
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62, 991.
...CONTENT_TRUNCATED...
.164188   0.123124   0.212423
L98: RAW_L7511: 
L99: RAW_L7512: 
L100: RAW_L7513: -----------
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62, 991.9
...CONTENT_TRUNCATED...
0.164188   0.123
...CONTENT_TRUNCATED...
RAW_L7516: 
- [structured] job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#vibrational_frequencies@L45839:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.04, 219.87, 219.87, 241.29, 974.86, 97
...CONTENT_TRUNCATED...
09  -0.000007   0.000012
L98: RAW_L45929: 
L99: RAW_L45930: 
L100: RAW_L45931: -----------
L101: RAW_L45932: IR SPECTRUM
L102: RAW_L45933: -----------
L103: RAW_L45934: 

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62, 991.93, 1325.95, 14
...CONTENT_TRUNCATED...
0.247851  -0.164188   0.123124   0.212423
L98: RAW_L7511:
...CONTENT_TRUNCATED...
job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#vibrational_frequencies@L45839:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.04, 219.87, 219.87, 241.29, 974.86, 974.86, 1057.49,
...CONTENT_TRUNCATED...
00029   0.000009  -0.000007   0.000012
L98: RAW_L45929: 
L99: RAW_L45930: 
L100: RAW_L45931: -----------
L101: RAW_L45932: IR SPECTRUM
L102: RAW_L45933: -----------
L103: RAW_L45934: 

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62, 9
...CONTENT_TRUNCATED...
4188
...CONTENT_TRUNCATED...
--
L103: RAW_L7516: 
- [structured] job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#vibrational_frequencies@L45839:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.04, 219.87, 219.87, 241.29, 974.86
...CONTENT_TRUNCATED...
-0.000007   0.000012
L98: RAW_L45929: 
L99: RAW_L45930: 
L100: RAW_L45931: -----------
L101: RAW_L45932: IR SPECTRUM
L102: RAW_L45933: -----------
L103: RAW_L45934: 

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62, 991.93, 1
...CONTENT_TRUNCATED...
1  -0.164188   0.123124
...CONTENT_TRUNCATED...
16: 
- [structured] job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#vibrational_frequencies@L45839:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.04, 219.87, 219.87, 241.29, 974.86, 974.86
...CONTENT_TRUNCATED...
000009  -0.000007   0.000012
L98: RAW_L45929: 
L99: RAW_L45930: 
L100: RAW_L45931: -----------
L101: RAW_L45932: IR SPECTRUM
L102: RAW_L45933: -----------
L103: RAW_L45934: 

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=irc normal=True artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/bundle/ORCA.inp:16 ::
L14: end
L15: 
L16: * xyzfile -1 1 ts_optimized.xyz
- [orca_input] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/bundle/ORCA.inp:1 ::
L1: ! MP2 RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF Opt NumFreq
L2: 
L3: %pal nprocs 8 end
L4: %maxcore 3000
L5: * xyzfile -1 1 reactant_complex.xyz

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=irc normal=True artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloaded/ORCA.out#irc_path@L2041:14 ::
L8: RAW_L2041:                        IRC PATH SUMMARY              
L9: RAW_L2042: ---------------------------------------------------------------
L10: RAW_L2043: All gradients are in Eh
...CONTENT_TRUNCATED...
: List of optional additional citations
L106: RAW_L2139: 
L107: RAW_L2140:   1. Neese,F.
L10
...CONTENT_TRUNCATED...
opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62, 991.93, 1325.95, 1479.1
...CONTENT_TRUNCATED...
1325   0.247851  -0.164188   0.123124   0.212423
L98: RAW_L7511: 
L99: RAW_L7512: 
L100: RAW_L7513: -----------
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=irc normal=True artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloaded/ORCA.out#irc_path@L2041:14 ::
L8: RAW_L2041:                        IRC PATH SUMMARY              
L9: RAW_L2042: ---------------------------------------------------------------
L10: RAW_L2043: All gradients are in Eh
...CONTENT_TRUNCATED...
: List of optional additional citations
L106: RAW_L2139: 
L107: RAW_L2140:   1. Neese,F.
L10
...CONTENT_TRUNCATED...
opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62, 991.93, 1325.95, 1479.1
...CONTENT_TRUNCATED...
1325   0.247851  -0.164188   0.123124   0.212423
L98: RAW_L7511: 
L99: RAW_L7512: 
L100: RAW_L7513: -----------
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.78, 69.82, 113.40, 673.69, 991.62,
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
----
L103: RAW_L7516: 
- [structured] job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#vibrational_frequencies@L45839:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.04, 219.87, 219.87, 241.29, 974.8
...CONTENT_TRUNCATED...
0.000007   0.000012
L98: RAW_L45929: 
L99: RAW_L45930: 
L100: RAW_L45931: -----------
L101: RAW_L45932: IR SPECTRUM
L102: RAW_L45933: -----------
L103: RAW_L45934: 

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submi
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
-----
L103: RAW_L7516: 
- [structured] job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#vibrational_frequencies@L45839:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submi
...CONTENT_TRUNCATED...
0.000007   0.000012
L98: RAW_L45929: 
L99: RAW_L45930: 
L100: RAW_L45931: -----------
L101: RAW_L45932: IR SPECTRUM
L102: RAW_L45933: -----------
L103: RAW_L45934: 

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_2e62e8e18
...CONTENT_TRUNCATED...
5   0.247851  -0.164188   0.123124   0.212423
L98: RAW_L7511
...CONTENT_TRUNCATED...
-----
L103: RAW_L7516: 
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may modestly affect the barrier)
...CONTENT_TRUNCATED...
tempts, including the diagnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_
...CONTENT_TRUNCATED...
851  -0.164188   0.123124   0.21242
...CONTENT_TRUNCATED...
RAW_L7515: -----------
L103: RAW_L7516: 
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may modestly affect the
...CONTENT_TRUNCATED...
ncluding the diagnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=irc normal=True artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloaded/ORCA.out#irc_path@L2041:8 ::
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloaded/ORCA
...CONTENT_TRUNCATED...
ional additional citations
L106: RAW_L2139: 
L107: RAW_L
...CONTENT_TRUNCATED...
ergence for spin unrestricted wavefunctions
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may modestly affect th
...CONTENT_TRUNCATED...
cluding the diagnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=irc normal=True artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloaded/ORCA.out#irc_path@L2041:8 ::
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_339a88a94278/jobs/job_339a88a94278_001/downloaded/ORCA.
...CONTENT_TRUNCATED...
tional additional citations
L106: RAW_L2139: 
L107: RAW_L
...CONTENT_TRUNCATED...
gence for spin unrestricted wavefunctions
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may modestly affect the
...CONTENT_TRUNCATED...
ncluding the diagnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/
...CONTENT_TRUNCATED...
-0.164188   0.123124
...CONTENT_TRUNCATED...
UM
L102: RAW_L7515: -----------
L103: RAW_L7516: 
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may modestly affect
...CONTENT_TRUNCATED...
ding the diagnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_2e62e8
...CONTENT_TRUNCATED...
0.247851  -0.164188   0.123124   0.212423
L98: RAW_L75
...CONTENT_TRUNCATED...
-----------
L103: RAW_L7516: 
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may modestly affect the barri
...CONTENT_TRUNCATED...
pts, including the diagnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_2e62e8e
...CONTENT_TRUNCATED...
0.247851  -0.164188   0.123124   0.212423
L98: RAW_L75
...CONTENT_TRUNCATED...
---------
L103: RAW_L7516: 
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may modestly affect the barrie
...CONTENT_TRUNCATED...
mpts, including the diagnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remote/submissions/sub_
...CONTENT_TRUNCATED...
851  -0.164188   0.123124   0.21242
...CONTENT_TRUNCATED...
RAW_L7515: -----------
L103: RAW_L7516: 
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may modestly affect the
...CONTENT_TRUNCATED...
ncluding the diagnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=ts_opt normal=True artifacts/remote/submissions/sub_c1378f329295/jobs/job_c1378f329295_001/downloaded/ORCA.out#casscf_scan@L31416:22 ::
L16: RAW_L31424:    2.00000000 -958.72203303
L17: RAW_L31425:    2.10000000 -958.71572985
L18: RAW_L31426:    2.20000000 -958.70899728
L19: RAW_L31427:    2.30
...CONTENT_TRUNCATED...
31
...CONTENT_TRUNCATED...
1506:      20. A(Cl  2,C   0,H   4)           96.7282         0.295411   
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may mod
...CONTENT_TRUNCATED...
gnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=reactant_opt normal=True artifacts/remote/submissions/sub_2e62e8e188b8/jobs/job_2e62e8e188b8_001/downloaded/ORCA.out#vibrational_frequencies@L7421:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/remo
.
...CONTENT_TRUNCATED...
----
L101: RAW_L7514: IR SPECTRUM
L102: RAW_L7515: -----------
L103: RAW_L7516: 
- [final_report] job= session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6:66 ::
L60: - *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may
...CONTENT_TRUNCATED...
sed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/e1f63cfb-0b23-4cbc-8a1e-7e8d1b1cc9dc.trajectory.jsonl#model.completed.10.assistantTexts.6
The image exists. I have all the results. Here is the complete final report.

---

# SN2 Transition State of Chloride Attack on Methyl Chloride

**Method:** RI-MP2 / cc-pVTZ (cc-pVTZ/C auxiliary) · **Software:** ORCA 6.0.0 · **System:** [Cl···CH₃···Cl]⁻ (charge −1, singlet)

## 1. Objective
Locate and verify the TS for the symmetric gas-phase SN2 reaction Cl⁻ + CH₃Cl → [Cl···CH₃···Cl]⁻‡ → ClCH₃ + Cl⁻, validate connectivity by IRC, and extract ΔG‡, ΔH‡, ΔS‡.

## 2. Transition State

**Location strategy.** Direct `OptTS` with ORCA's model Hessian repeatedly drifted to the dissociative asymptote (C–Cl → 3–5 Å) rather than the symmetric saddle. The flat, degenerate surface was instead mapped with a **relaxed surface scan (`ScanTS`)** along C–Cl (2.0 → 3.5 Å), then refined with tight OptTS (converged in 8 cycles).

**Geometry (converged, D₃h):**
| Parameter | Value |
|---|---|
| Point group | **D₃h** (symmetry number 6) |
| r(C–Cl) × 2 | **2.278 Å** (symmetric) |
| r(C–H) × 3 | 1.068 Å |
| ∠Cl–C–Cl | 180° (linear) |
| ∠H–C–H | 120° (planar) |

**Saddle-point verification (NumFreq):** exactly **one imaginary mode at −507.0 cm⁻¹**, the asymmetric Cl···C···Cl stretch (eigenvector coeff. ~0.96 on the halides) — a genuine first-order saddle.

## 3. IRC Connectivity
Backward + forward IRC (numerical Hessian, monitored C–Cl bonds):

| IRC point | E (Eh) | ΔE (kcal/mol) | r(C–Cl)₁ | r(C–Cl)₂ |
|---|---|---|---|---|
| reactant complex | −959.301059 | −13.69 | 3.03 Å | 1
...CONTENT_TRUNCATED...
E (electron) | −959.279236 | −959.301181 | +13.77 kcal/mol |
| H | −959.235870 | −959.256348 | +12.85 kcal/mol |
| G | −959.267383 | −959.290698 | +14.63 kcal/mol |

| **Activation parameter** | **Value** |
|---|---|
| **ΔE‡** | **+13.77 kcal/mol** |
| **ΔH‡** | **+12.85 kcal/mol** |
| **ΔG‡** | **+14.63 kcal/mol** |
| **ΔS‡** | **−6.0 cal/(mol·K)** |

ΔS‡ = (ΔH‡ − ΔG‡)/T = −0.002837 Eh / 298.15 K ≈ −9.5×10⁻⁶ Eh/K.

## 5. Summary & Caveats
- TS located at MP2/cc-pVTZ: **D₃h symmetric [Cl···CH₃···Cl]⁻**, r(C–Cl) = 2.278 Å, single imaginary frequency −507 cm⁻¹.
- IRC confirms correct connectivity; barrier ≈ 13.7 kcal/mol (electronic) relative to the ion–dipole complex.
- **ΔH‡ = +12.85 kcal/mol, ΔG‡ = +14.63 kcal/mol, ΔS‡ = −6.0 cal/(mol·K).**
- *Caveats:* gas-phase values referenced to the ion–dipole complex (not separated Cl⁻ + CH₃Cl, which lie higher); no counterpoise correction (BSSE may modestly affect the barrier); MP2 analytic Hessians are unavailable in ORCA, so `ScanTS` + `NumFreq` was required.

---

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/images/ts_structure.png

The full report text is also available in the run's artifacts. The complete workflow (7 attempts, including the diagnosed failures and final successful TS/IRC/reactant calculations) is recorded under run `candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4`.
