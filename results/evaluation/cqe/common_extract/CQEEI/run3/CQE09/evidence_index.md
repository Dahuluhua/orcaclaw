# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 3
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Reaction_Mechanisms_iter3
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=56
Artifact extensions: .csv=2, .engrad=3, .gbw=5, .hess=4, .inp=7, .md=1, .opt=2, .out=9, .txt=6, .xyz=17

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
sn2_irc | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF IRC | -1/1 | -959.279251007977// | ;0 | DIPOLE;IRC;MOLECULAR_DYNAMICS;POPULATIONS |
sn2_reactant_opt | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF Opt NumFreq | -1/1 | -959.301219630886/-959.25638631/-959.29073839 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
sn2_ts_opt | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF OptTS NumFreq | -1/1 | -959.279250934825/-959.23588373/-959.26739704 | -507.25;1 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- sn2_final_report/irc_full_trajectory.xyz | bytes=9369
- sn2_final_report/reactant_optimized.xyz | bytes=526
- sn2_final_report/SN2_Reaction_Report.md | bytes=6678
- sn2_final_report/ts_optimized.xyz | bytes=520
- sn2_irc/sn2_irc_IRC_B.xyz | bytes=512
- sn2_irc/sn2_irc_IRC_B_trj.xyz | bytes=4472
- sn2_irc/sn2_irc_IRC_F.xyz | bytes=512
- sn2_irc/sn2_irc_IRC_F_trj.xyz | bytes=4472
- sn2_irc/sn2_irc_IRC_Full_trj.xyz | bytes=9369
- sn2_irc/sn2_t
...CONTENT_TRUNCATED...
ess | bytes=18291
- sn2_reactant_opt/sn2_reactant_opt_Compound_1.xyz | bytes=526
- sn2_reactant_opt/sn2_reactant_opt_Compound_1_trj.xyz | bytes=2506
- sn2_ts_guess/sn2_ts.xyz | bytes=340
- sn2_ts_opt/sn2_ts.xyz | bytes=340
- sn2_ts_opt/sn2_ts_opt_Compound_1.001.hess | bytes=18291
- sn2_ts_opt/sn2_ts_opt_Compound_1.hess | bytes=18291
- sn2_ts_opt/sn2_ts_opt_Compound_1.xyz | bytes=520
- sn2_ts_opt/sn2_ts_opt_Compound_1_trj.xyz | bytes=1760
- sn2_ts_opt/ts_thermo.csv | bytes=110

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:126 ::
L121: ```
L122: 
L123: ### 4.4 Interpretation of ΔS‡
L124: 
L125: The **negative activation entropy** (ΔS‡ = -5.97 cal/(mol·K)) is physically meaningfu
...CONTENT_TRUNCATED...
vation Parameters:**
L139:    - **ΔG‡ = +14.65 kcal/mol** (298.15 K)
L140:    - **ΔH‡ = +12.87 kcal/mol**
L141:    - **ΔS‡ = -5.97 cal/(mol·K)**
L142: 
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada4
...CONTENT_TRUNCATED...
3   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:119 ::
L114:     |                [TS]
L115:     |                 ||
L116:     |           +12.87 kcal/mol (ΔH‡)
L117:     |                 ||
L118:     |    Cl⁻...CH₃Cl ===
...CONTENT_TRUNCATED...
MP2/cc-pVTZ OptTS optimization yielded a symmetric D₃ₕ transition state with C-Cl distances of 2.28 Å, confirmed by exactly one imaginary frequency (-474 cm⁻¹).
L135: 
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1741:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_42e374db31; normal termination: True
L4: RAW_L1737:                       *****************************
...CONTENT_TRUNCATED...
erty calculations            ...        0.282 sec (=   0.005 min)   0.0 %
L108: RAW_L1841: MP2 module                       ...     2236.665 sec (=  37.278 min)  79.9 %

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:136 ::
L131: 
L132: ## 5. Conclusions
L133: 
L134: 1. **Transition State Verified:** MP2/cc-pVTZ OptTS optimization yielded a symmetric D₃ₕ transition state with C-Cl distances of
...CONTENT_TRUNCATED...
iption |
L150: |------|-------------|
L151: | `sn2_ts_opt/sn2_ts_opt_Compound_1.xyz` | Optimized TS geometry |
L152: | `sn2_ts_opt/sn2_ts_opt_Compound_1.hess` | TS Hessian |
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1741:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_42e374db31; normal termination: True
L4: RAW_L1737:                       **********************************
...CONTENT_TRUNCATED...
Property calculations            ...        0.282 sec (=   0.005 min)   0.0 %
L108: RAW_L1841: MP2 module                       ...     2236.665 sec (=  37.278 min)  79.9 %

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:107 ::
L102: | Parameter | This Work (MP2/cc-pVTZ) | Literature (CCSD(T)/CBS) | Reference |
L103: |-----------|------------------------|-------------------------|-------
...CONTENT_TRUNCATED...
19:     |    (Reactant)        (Product)
L120:     |____________________________________> Reaction Coordinate
L121: ```
L122: 
L123: ### 4.4 Interpretation of ΔS‡
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751a; nor
...CONTENT_TRUNCATED...
0   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=sn2_ts sn2_ts_opt/sn2_ts.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_opt/sn2_ts.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b993d61cccf24
...CONTENT_TRUNCATED...
.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=ts_optimized sn2_final_report/ts_optimized.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_final_report/ts_optimized.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=7606e14cc7508725f81ef26dbaed52431efda6498e8f
...CONTENT_TRUNCATED...
86449
L10: Cl 0.00000004 -0.00000006 -2.27786411
L11: H 1.06814380 0.00000003 -0.00000008
L12: H -0.53407195 0.92503963 -0.00000009
L13: H -0.53407196 -0.92503958 -0.00000010

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=sn2_ts sn2_ts_opt/sn2_ts.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_opt/sn2_ts.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b99
...CONTENT_TRUNCATED...
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=ts_optimized sn2_final_report/ts_optimized.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_final_report/ts_optimized.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=7606e14cc7508725f81ef26dbaed52431e
...CONTENT_TRUNCATED...
Cl 0.00000004 -0.00000006 -2.27786411
L11: H 1.06814380 0.00000003 -0.00000008
L12: H -0.53407195 0.92503963 -0.00000009
L13: H -0.53407196 -0.92503958 -0.00000010

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=sn2_ts sn2_ts_opt/sn2_ts.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_opt/sn2_ts.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b993d61c
...CONTENT_TRUNCATED...
0000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=ts_optimized sn2_final_report/ts_optimized.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_final_report/ts_optimized.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=7606e14cc7508725f81ef26dbaed52431efda64
...CONTENT_TRUNCATED...
L10: Cl 0.00000004 -0.00000006 -2.27786411
L11: H 1.06814380 0.00000003 -0.00000008
L12: H -0.53407195 0.92503963 -0.00000009
L13: H -0.53407196 -0.92503958 -0.00000010

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=sn2_ts sn2_ts_opt/sn2_ts.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_opt/sn2_ts.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b993d61cccf2453
...CONTENT_TRUNCATED...
2.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=ts_optimized sn2_final_report/ts_optimized.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_final_report/ts_optimized.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=7606e14cc7508725f81ef26dbaed52431efda6498e8fc8
...CONTENT_TRUNCATED...
7786449
L10: Cl 0.00000004 -0.00000006 -2.27786411
L11: H 1.06814380 0.00000003 -0.00000008
L12: H -0.53407195 0.92503963 -0.00000009
L13: H -0.53407196 -0.92503958 -0.00000010

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71, 992.02
...CONTENT_TRUNCATED...
-0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4847:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 974
...CONTENT_TRUNCATED...
-0.000000   0.000000   0.000000
L98: RAW_L4937: 
L99: RAW_L4938: 
L100: RAW_L4939: -----------
L101: RAW_L4940: IR SPECTRUM
L102: RAW_L4941: -----------
L103: RAW_L4942: 

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71, 992.02, 1326
...CONTENT_TRUNCATED...
7934  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4847:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 974.96, 1
...CONTENT_TRUNCATED...
0000  -0.000000   0.000000   0.000000
L98: RAW_L4937: 
L99: RAW_L4938: 
L100: RAW_L4939: -----------
L101: RAW_L4940: IR SPECTRUM
L102: RAW_L4941: -----------
L103: RAW_L4942: 

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71, 992.
...CONTENT_TRUNCATED...
.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4847:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 9
...CONTENT_TRUNCATED...
.000000   0.000000   0.000000
L98: RAW_L4937: 
L99: RAW_L4938: 
L100: RAW_L4939: -----------
L101: RAW_L4940: IR SPECTRUM
L102: RAW_L4941: -----------
L103: RAW_L4942: 

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71, 992.0
...CONTENT_TRUNCATED...
0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4847:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 97
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
L98: RAW_L4937: 
L99: RAW_L4938: 
L100: RAW_L4939: -----------
L101: RAW_L4940: IR SPECTRUM
L102: RAW_L4941: -----------
L103: RAW_L4942: 

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71, 992.02, 1326.22, 14
...CONTENT_TRUNCATED...
0.247934  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4847:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 974.96, 1057.58,
...CONTENT_TRUNCATED...
0.000000  -0.000000   0.000000   0.000000
L98: RAW_L4937: 
L99: RAW_L4938: 
L100: RAW_L4939: -----------
L101: RAW_L4940: IR SPECTRUM
L102: RAW_L4941: -----------
L103: RAW_L4942: 

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71, 9
...CONTENT_TRUNCATED...
4250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4847:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96
...CONTENT_TRUNCATED...
0000   0.000000   0.000000
L98: RAW_L4937: 
L99: RAW_L4938: 
L100: RAW_L4939: -----------
L101: RAW_L4940: IR SPECTRUM
L102: RAW_L4941: -----------
L103: RAW_L4942: 

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71, 992.02, 1
...CONTENT_TRUNCATED...
4  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4847:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 974.96
...CONTENT_TRUNCATED...
0  -0.000000   0.000000   0.000000
L98: RAW_L4937: 
L99: RAW_L4938: 
L100: RAW_L4939: -----------
L101: RAW_L4940: IR SPECTRUM
L102: RAW_L4941: -----------
L103: RAW_L4942: 

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.inp:35 ::
L33:   print("Free Energy (G)   : %18.10lf Eh\n", Gval);
L34:   print("T*S               : %18.10lf Eh\n", TSval);
L35:   print("NOTE: Check output file for imaginary frequency c
...CONTENT_TRUNCATED...
"echo 'Species,ZPE_Eh,H_Eh,G_Eh,TS_Eh' > ts_thermo.csv");
L38:   SYS_CMD("echo 'TS,%18.10lf,%18.10lf,%18.10lf,%18.10lf' >> ts_thermo.csv", ZPE, Hval, Gval, TSval);
L39: 
L40: End
- [orca_input] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.inp:31 ::
L29:   print("Free Energy (G)   : %18.10lf Eh\n", Gval);
L30:   print("T*S               : %18.10lf Eh\n", TSval);
L31:   print("NOTE: Check output file for imaginary frequency c
...CONTENT_TRUNCATED...
_Eh,H_Eh,G_Eh,TS_Eh' > reactant_thermo.csv");
L34:   SYS_CMD("echo 'Reactant,%18.10lf,%18.10lf,%18.10lf,%18.10lf' >> reactant_thermo.csv", ZPE, Hval, Gval, TSval);
L35: 
L36: End

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1741:14 ::
L8: RAW_L1741:                        IRC PATH SUMMARY              
L9: RAW_L1742: ---------------------------------------------------------------
L10: RAW_L1743: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1840: Property calculations            ...        0.282 sec (=   0.005 min)   0.0 %
L108: RAW_L1841: MP2 module                       ...     2236.665 sec (=  37.278 min)  79.9 %
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71, 992.02, 1326.22, 1479.2
...CONTENT_TRUNCATED...
1367   0.247934  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1741:14 ::
L8: RAW_L1741:                        IRC PATH SUMMARY              
L9: RAW_L1742: ---------------------------------------------------------------
L10: RAW_L1743: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1840: Property calculations            ...        0.282 sec (=   0.005 min)   0.0 %
L108: RAW_L1841: MP2 module                       ...     2236.665 sec (=  37.278 min)  79.9 %
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71, 992.02, 1326.22, 1479.2
...CONTENT_TRUNCATED...
1367   0.247934  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.68, 69.72, 113.17, 673.97, 991.71,
...CONTENT_TRUNCATED...
250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4847:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.9
...CONTENT_TRUNCATED...
000   0.000000   0.000000
L98: RAW_L4937: 
L99: RAW_L4938: 
L100: RAW_L4939: -----------
L101: RAW_L4940: IR SPECTRUM
L102: RAW_L4941: -----------
L103: RAW_L4942: 

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751a; norma
...CONTENT_TRUNCATED...
250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4847:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_ts_opt/sn2_ts_opt.out
L3: Job: sn2_ts_opt; record: common_c65cd9197f; normal termination: Tru
...CONTENT_TRUNCATED...
000   0.000000   0.000000
L98: RAW_L4937: 
L99: RAW_L4938: 
L100: RAW_L4939: -----------
L101: RAW_L4940: IR SPECTRUM
L102: RAW_L4941: -----------
L103: RAW_L4942: 

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751a; normal termination: True
...CONTENT_TRUNCATED...
7   0.247934  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:100 ::
L95: | **ΔH‡** | **+12.87** | kcal/mol |
L96: | **ΔS‡** | **-5.97** | cal/(mol·K) |
L97: | ΔE‡ (electronic) | +13.79 | kcal/mol |
L98: | ΔZPE | -0.40 | kcal/mol |
L99: 
L100: ### 4.2 C
...CONTENT_TRUNCATED...
: ### 4.3 Energy Profile
L110: 
L111: ```
L112: Energy (kcal/mol)
L113:     ^
L114:     |                [TS]
L115:     |                 ||
L116:     |           +12.87 kcal/mol (ΔH‡)

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751a; normal terminati
...CONTENT_TRUNCATED...
934  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:120 ::
L115:     |                 ||
L116:     |           +12.87 kcal/mol (ΔH‡)
L117:     |                 ||
L118:     |    Cl⁻...CH₃Cl ====> ClCH₃...Cl⁻
L119:     |    (Reactant
...CONTENT_TRUNCATED...
C Validation:** The intrinsic reaction coordinate confirms the TS connects to reactant and product ion-dipole complexes, with a central barrier of ~13.7 kcal/mol (electronic).

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1741:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_42e374db31; normal termination: True
L4: RAW_L1737:                       ***********************************
...CONTENT_TRUNCATED...
: Property calculations            ...        0.282 sec (=   0.005 min)   0.0 %
L108: RAW_L1841: MP2 module                       ...     2236.665 sec (=  37.278 min)  79.9 %
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:119 ::
L114:     |                [TS]
L115:     |                 ||
L116:     |           +12.87 kcal/mol (ΔH‡)
L117:     |                 ||
L118:     |    Cl⁻...CH₃Cl ====> ClC
...CONTENT_TRUNCATED...
ied:** MP2/cc-pVTZ OptTS optimization yielded a symmetric D₃ₕ transition state with C-Cl distances of 2.28 Å, confirmed by exactly one imaginary frequency (-474 cm⁻¹).
L135: 

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1741:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_42e374db31; normal termination: True
L4: RAW_L1737:                       ************************************
...CONTENT_TRUNCATED...
0: Property calculations            ...        0.282 sec (=   0.005 min)   0.0 %
L108: RAW_L1841: MP2 module                       ...     2236.665 sec (=  37.278 min)  79.9 %
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:119 ::
L114:     |                [TS]
L115:     |                 ||
L116:     |           +12.87 kcal/mol (ΔH‡)
L117:     |                 ||
L118:     |    Cl⁻...CH₃Cl ====> ClCH
...CONTENT_TRUNCATED...
fied:** MP2/cc-pVTZ OptTS optimization yielded a symmetric D₃ₕ transition state with C-Cl distances of 2.28 Å, confirmed by exactly one imaginary frequency (-474 cm⁻¹).
L135: 

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751a; normal termi
...CONTENT_TRUNCATED...
-0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:119 ::
L114:     |                [TS]
L115:     |                 ||
L116:     |           +12.87 kcal/mol (ΔH‡)
L117:     |                 ||
L118:     |    Cl⁻...CH₃Cl ====>
...CONTENT_TRUNCATED...
:** MP2/cc-pVTZ OptTS optimization yielded a symmetric D₃ₕ transition state with C-Cl distances of 2.28 Å, confirmed by exactly one imaginary frequency (-474 cm⁻¹).
L135: 

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751a; normal termination: Tr
...CONTENT_TRUNCATED...
0.247934  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:119 ::
L114:     |                [TS]
L115:     |                 ||
L116:     |           +12.87 kcal/mol (ΔH‡)
L117:     |                 ||
L118:     |    Cl⁻...CH₃Cl ====> ClCH₃...Cl
...CONTENT_TRUNCATED...
e Verified:** MP2/cc-pVTZ OptTS optimization yielded a symmetric D₃ₕ transition state with C-Cl distances of 2.28 Å, confirmed by exactly one imaginary frequency (-474 cm⁻¹).
L135: 

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751a; normal termination: Tru
...CONTENT_TRUNCATED...
0.247934  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:119 ::
L114:     |                [TS]
L115:     |                 ||
L116:     |           +12.87 kcal/mol (ΔH‡)
L117:     |                 ||
L118:     |    Cl⁻...CH₃Cl ====> ClCH₃...Cl⁻
...CONTENT_TRUNCATED...
te Verified:** MP2/cc-pVTZ OptTS optimization yielded a symmetric D₃ₕ transition state with C-Cl distances of 2.28 Å, confirmed by exactly one imaginary frequency (-474 cm⁻¹).
L135: 

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751a; normal terminati
...CONTENT_TRUNCATED...
934  -0.164250   0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:102 ::
L97: | ΔE‡ (electronic) | +13.79 | kcal/mol |
L98: | ΔZPE | -0.40 | kcal/mol |
L99: 
L100: ### 4.2 Comparison with Literature
L101: 
L102: | Parameter | This Work (MP2/cc-pVTZ
...CONTENT_TRUNCATED...
|                [TS]
L115:     |                 ||
L116:     |           +12.87 kcal/mol (ΔH‡)
L117:     |                 ||
L118:     |    Cl⁻...CH₃Cl ====> ClCH₃...Cl⁻

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751a;
...CONTENT_TRUNCATED...
0.123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:126 ::
L121: ```
L122: 
L123: ### 4.4 Interpretation of ΔS‡
L124: 
L125: The **negative activation entropy** (ΔS‡ = -5.97 cal/(mol·K)) is physically meaningful:
L126:
...CONTENT_TRUNCATED...
. **Activation Parameters:**
L139:    - **ΔG‡ = +14.65 kcal/mol** (298.15 K)
L140:    - **ΔH‡ = +12.87 kcal/mol**
L141:    - **ΔS‡ = -5.97 cal/(mol·K)**
L142: 

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5315:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_ada49c751
...CONTENT_TRUNCATED...
123163   0.212491
L98: RAW_L5405: 
L99: RAW_L5406: 
L100: RAW_L5407: -----------
L101: RAW_L5408: IR SPECTRUM
L102: RAW_L5409: -----------
L103: RAW_L5410: 
- [derived] job= sn2_final_report/SN2_Reaction_Report.md:123 ::
L118:     |    Cl⁻...CH₃Cl ====> ClCH₃...Cl⁻
L119:     |    (Reactant)        (Product)
L120:     |____________________________________> Reaction Coordinate
...CONTENT_TRUNCATED...
complexes, with a central barrier of ~13.7 kcal/mol (electronic).
L137: 
L138: 3. **Activation Parameters:**
L139:    - **ΔG‡ = +14.65 kcal/mol** (298.15 K)

## Agent-delivered final report excerpt
No assistant report text was found.
