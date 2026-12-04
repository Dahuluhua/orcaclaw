# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 1
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Reaction_Mechanisms_iter1
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=44
Artifact extensions: .engrad=3, .gbw=5, .hess=4, .inp=3, .md=1, .opt=2, .out=7, .txt=5, .xyz=14

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
sn2_irc | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF IRC | -1/1 | -959.279251007979// | ;0 | DIPOLE;IRC;MOLECULAR_DYNAMICS;POPULATIONS |
sn2_reactant_opt | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF Opt NumFreq | -1/1 | -959.301219785770/-959.25639046/-959.29073794 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
sn2_ts_opt | 1/1 | NORMAL | ! MP2 cc-pVTZ TightSCF OptTS NumFreq | -1/1 | -959.279250934851/-959.23588373/-959.26739704 | -507.25;1 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- results/SN2_TS_Study_Report.md | bytes=7729
- sn2_irc/sn2_irc.hess | bytes=18291
- sn2_irc/sn2_irc_IRC_B.xyz | bytes=512
- sn2_irc/sn2_irc_IRC_B_trj.xyz | bytes=4472
- sn2_irc/sn2_irc_IRC_F.xyz | bytes=512
- sn2_irc/sn2_irc_IRC_F_trj.xyz | bytes=4472
- sn2_irc/sn2_irc_IRC_Full_trj.xyz | bytes=9369
- sn2_irc/sn2_ts_opt.xyz | bytes=509
- sn2_reactant/sn2_reactant.xyz | bytes=317
- sn2_reactant_opt/sn2_reactant.xyz | bytes=317
- sn2_reactant_opt/sn2_reactant_opt.hess | bytes=18291
- sn2_reactant_opt/sn2_reactant_opt.xyz | bytes=515
- sn2_reactant_opt/sn2_reactant_opt_trj.xyz | bytes=2429
- sn2_ts_guess/sn2_ts_guess.xyz | bytes=330
- sn2_ts_opt/sn2_ts_guess.xyz | bytes=330
- sn2_ts_opt/sn2_ts_opt.001.hess | bytes=18291
- sn2_ts_opt/sn2_ts_opt.hess | bytes=18291
- sn2_ts_opt/sn2_ts_opt.xyz | bytes=509
- sn2_ts_opt/sn2_ts_opt_trj.xyz | bytes=1705

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [derived] job= results/SN2_TS_Study_Report.md:163 ::
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency output |
L159: | `sn2_ts_opt/sn2_ts_opt.hess` | TS Hessian matrix |
L160: | `sn2_reac
...CONTENT_TRUNCATED...
: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  
L178:    - ΔS‡ = −5.97 cal/(mol·K)
L179: 
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b
...CONTENT_TRUNCATED...
7   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [derived] job= results/SN2_TS_Study_Report.md:169 ::
L164: 
L165: ---
L166: 
L167: ## 6. Conclusions
L168: 
L169: 1. **Transition state successfully located**: The D₃ₕ symmetric [Cl···CH₃···Cl]⁻‡ structure was optimized a
...CONTENT_TRUNCATED...
e matches G2(+) benchmarks (12.8 kcal/mol) and experimental measurements (13 ± 2 kcal/mol) to within 0.1 kcal/mol.
L181: 
L182: ---
L183: 
L184: ## 7. References
L185: 
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1748:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_fb4edad458; normal termination: True
L4: RAW_L1744:                       *****************************
...CONTENT_TRUNCATED...
erty calculations            ...        0.259 sec (=   0.004 min)   0.0 %
L108: RAW_L1848: MP2 module                       ...     1436.729 sec (=  23.945 min)  79.4 %

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [derived] job= results/SN2_TS_Study_Report.md:162 ::
L157: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized TS geometry |
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency output |
L159: | `sn2_ts_opt/sn2_ts_opt.hess`
...CONTENT_TRUNCATED...
ex (ClCH₃···Cl⁻).
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  
L178:    - ΔS‡ = −5.97 cal/(mol·K)
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1748:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_fb4edad458; normal termination: True
L4: RAW_L1744:                       **********************************
...CONTENT_TRUNCATED...
Property calculations            ...        0.259 sec (=   0.004 min)   0.0 %
L108: RAW_L1848: MP2 module                       ...     1436.729 sec (=  23.945 min)  79.4 %

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [derived] job= results/SN2_TS_Study_Report.md:163 ::
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency output |
L159: | `sn2_ts_opt/sn2_ts_opt.hess` | TS Hessian matrix |
L160: | `sn2_reactant_opt/sn
...CONTENT_TRUNCATED...
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  
L178:    - ΔS‡ = −5.97 cal/(mol·K)
L179: 
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe376; nor
...CONTENT_TRUNCATED...
9   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=sn2_ts_guess sn2_ts_opt/sn2_ts_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_opt/sn2_ts_guess.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b993d61
...CONTENT_TRUNCATED...
.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=sn2_ts_opt sn2_irc/sn2_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_irc/sn2_ts_opt.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=faf681af6643c4ba302117074fc30ebe48dd6b644b1f216411b6ad5
...CONTENT_TRUNCATED...
86444
L10: Cl 0.00000008 -0.00000005 -2.27786403
L11: H 1.06814381 0.00000002 -0.00000010
L12: H -0.53407198 0.92503961 -0.00000003
L13: H -0.53407199 -0.92503960 -0.00000019

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=sn2_ts_guess sn2_ts_opt/sn2_ts_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_opt/sn2_ts_guess.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544
...CONTENT_TRUNCATED...
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=sn2_ts_opt sn2_irc/sn2_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_irc/sn2_ts_opt.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=faf681af6643c4ba302117074fc30ebe48dd6b644b1f2
...CONTENT_TRUNCATED...
Cl 0.00000008 -0.00000005 -2.27786403
L11: H 1.06814381 0.00000002 -0.00000010
L12: H -0.53407198 0.92503961 -0.00000003
L13: H -0.53407199 -0.92503960 -0.00000019

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=sn2_ts_guess sn2_ts_opt/sn2_ts_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_opt/sn2_ts_guess.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b9
...CONTENT_TRUNCATED...
0000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=sn2_ts_opt sn2_irc/sn2_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_irc/sn2_ts_opt.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=faf681af6643c4ba302117074fc30ebe48dd6b644b1f216411
...CONTENT_TRUNCATED...
L10: Cl 0.00000008 -0.00000005 -2.27786403
L11: H 1.06814381 0.00000002 -0.00000010
L12: H -0.53407198 0.92503961 -0.00000003
L13: H -0.53407199 -0.92503960 -0.00000019

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=sn2_ts_guess sn2_ts_opt/sn2_ts_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_opt/sn2_ts_guess.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b993d61cc
...CONTENT_TRUNCATED...
2.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=sn2_ts_opt sn2_irc/sn2_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_irc/sn2_ts_opt.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=faf681af6643c4ba302117074fc30ebe48dd6b644b1f216411b6ad588
...CONTENT_TRUNCATED...
7786444
L10: Cl 0.00000008 -0.00000005 -2.27786403
L11: H 1.06814381 0.00000002 -0.00000010
L12: H -0.53407198 0.92503961 -0.00000003
L13: H -0.53407199 -0.92503960 -0.00000019

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23, 992.53
...CONTENT_TRUNCATED...
-0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4982:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 974
...CONTENT_TRUNCATED...
0.000000  -0.000000  -0.000000
L98: RAW_L5072: 
L99: RAW_L5073: 
L100: RAW_L5074: -----------
L101: RAW_L5075: IR SPECTRUM
L102: RAW_L5076: -----------
L103: RAW_L5077: 

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23, 992.53, 1326
...CONTENT_TRUNCATED...
7970  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4982:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 974.96, 1
...CONTENT_TRUNCATED...
0000   0.000000  -0.000000  -0.000000
L98: RAW_L5072: 
L99: RAW_L5073: 
L100: RAW_L5074: -----------
L101: RAW_L5075: IR SPECTRUM
L102: RAW_L5076: -----------
L103: RAW_L5077: 

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23, 992.
...CONTENT_TRUNCATED...
.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4982:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 9
...CONTENT_TRUNCATED...
.000000  -0.000000  -0.000000
L98: RAW_L5072: 
L99: RAW_L5073: 
L100: RAW_L5074: -----------
L101: RAW_L5075: IR SPECTRUM
L102: RAW_L5076: -----------
L103: RAW_L5077: 

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23, 992.5
...CONTENT_TRUNCATED...
0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4982:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 97
...CONTENT_TRUNCATED...
0.000000  -0.000000  -0.000000
L98: RAW_L5072: 
L99: RAW_L5073: 
L100: RAW_L5074: -----------
L101: RAW_L5075: IR SPECTRUM
L102: RAW_L5076: -----------
L103: RAW_L5077: 

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23, 992.53, 1326.60, 14
...CONTENT_TRUNCATED...
0.247970  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4982:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 974.96, 1057.58,
...CONTENT_TRUNCATED...
0.000000   0.000000  -0.000000  -0.000000
L98: RAW_L5072: 
L99: RAW_L5073: 
L100: RAW_L5074: -----------
L101: RAW_L5075: IR SPECTRUM
L102: RAW_L5076: -----------
L103: RAW_L5077: 

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23, 9
...CONTENT_TRUNCATED...
4329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4982:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96
...CONTENT_TRUNCATED...
0000  -0.000000  -0.000000
L98: RAW_L5072: 
L99: RAW_L5073: 
L100: RAW_L5074: -----------
L101: RAW_L5075: IR SPECTRUM
L102: RAW_L5076: -----------
L103: RAW_L5077: 

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23, 992.53, 1
...CONTENT_TRUNCATED...
0  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4982:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.96, 974.96
...CONTENT_TRUNCATED...
0   0.000000  -0.000000  -0.000000
L98: RAW_L5072: 
L99: RAW_L5073: 
L100: RAW_L5074: -----------
L101: RAW_L5075: IR SPECTRUM
L102: RAW_L5076: -----------
L103: RAW_L5077: 

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=sn2_irc normal=True sn2_irc/sn2_irc.inp:3 ::
L1: # SN2 IRC (Intrinsic Reaction Coordinate) Calculation
L2: # Starting from optimized transition state
L3: # MP2/cc-pVTZ, Charge: -1, Multiplicity: 1
L4: 
L5: ! MP2 cc-pVTZ TightSCF IRC
L6: 
L7: %mp2
L8:   Q1Opt 1     # memory-based MP2 algorithm required for gradients
L9: end
L10: 
L11: %irc
L12:   MaxIter       40        # steps per direction (>30 minimum)
- [orca_input] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.inp:2 ::
L1: # SN2 Transition State Optimization + Numerical Frequencies
L2: # MP2/cc-pVTZ, Charge: -1, Multiplicity: 1
L3: 
L4: ! MP2 cc-pVTZ TightSCF OptTS NumFreq
L5: 
L6: %mp2
L7:   Q1Opt 1     # memory-based MP2 algorithm required for gradients
L8: end
L9: 
L10: %geom
L11:   Calc_Hess true     # compute initial Hessian for TS optimization

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1748:14 ::
L8: RAW_L1748:                        IRC PATH SUMMARY              
L9: RAW_L1749: ---------------------------------------------------------------
L10: RAW_L1750: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1847: Property calculations            ...        0.259 sec (=   0.004 min)   0.0 %
L108: RAW_L1848: MP2 module                       ...     1436.729 sec (=  23.945 min)  79.4 %
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23, 992.53, 1326.60, 1479.4
...CONTENT_TRUNCATED...
1329   0.247970  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1748:14 ::
L8: RAW_L1748:                        IRC PATH SUMMARY              
L9: RAW_L1749: ---------------------------------------------------------------
L10: RAW_L1750: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1847: Property calculations            ...        0.259 sec (=   0.004 min)   0.0 %
L108: RAW_L1848: MP2 module                       ...     1436.729 sec (=  23.945 min)  79.4 %
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23, 992.53, 1326.60, 1479.4
...CONTENT_TRUNCATED...
1329   0.247970  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.96, 70.00, 113.47, 674.34, 992.23,
...CONTENT_TRUNCATED...
329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4982:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.25, 219.85, 219.85, 241.23, 974.9
...CONTENT_TRUNCATED...
000  -0.000000  -0.000000
L98: RAW_L5072: 
L99: RAW_L5073: 
L100: RAW_L5074: -----------
L101: RAW_L5075: IR SPECTRUM
L102: RAW_L5076: -----------
L103: RAW_L5077: 

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe376; norma
...CONTENT_TRUNCATED...
329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L4982:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_ts_opt/sn2_ts_opt.out
L3: Job: sn2_ts_opt; record: common_6fb38896f4; normal termination: Tru
...CONTENT_TRUNCATED...
000  -0.000000  -0.000000
L98: RAW_L5072: 
L99: RAW_L5073: 
L100: RAW_L5074: -----------
L101: RAW_L5075: IR SPECTRUM
L102: RAW_L5076: -----------
L103: RAW_L5077: 

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe376; normal termination: True
...CONTENT_TRUNCATED...
9   0.247970  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [derived] job= results/SN2_TS_Study_Report.md:171 ::
L166: 
L167: ## 6. Conclusions
L168: 
L169: 1. **Transition state successfully located**: The D₃ₕ symmetric [Cl···CH₃···Cl]⁻‡ structure was optimized at MP2/cc-pVTZ with both C−Cl dist
...CONTENT_TRUNCATED...
n 0.1 kcal/mol.
L181: 
L182: ---
L183: 
L184: ## 7. References
L185: 
L186: See `combined_references.bibtex` for complete citations including:
L187: - ORCA program and method citations

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe376; normal terminati
...CONTENT_TRUNCATED...
970  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [derived] job= results/SN2_TS_Study_Report.md:171 ::
L166: 
L167: ## 6. Conclusions
L168: 
L169: 1. **Transition state successfully located**: The D₃ₕ symmetric [Cl···CH₃···Cl]⁻‡ structure was optimized at MP2/cc-pVTZ with both
...CONTENT_TRUNCATED...
l/mol.
L181: 
L182: ---
L183: 
L184: ## 7. References
L185: 
L186: See `combined_references.bibtex` for complete citations including:
L187: - ORCA program and method citations

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1748:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_fb4edad458; normal termination: True
L4: RAW_L1744:                       ***********************************
...CONTENT_TRUNCATED...
: Property calculations            ...        0.259 sec (=   0.004 min)   0.0 %
L108: RAW_L1848: MP2 module                       ...     1436.729 sec (=  23.945 min)  79.4 %
- [derived] job= results/SN2_TS_Study_Report.md:163 ::
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency output |
L159: | `sn2_ts_opt/sn2_ts_opt.hess` | TS Hessian matrix |
L160: | `sn2_reactant_opt/sn2_reactant_o
...CONTENT_TRUNCATED...
CH₃···Cl⁻).
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  
L178:    - ΔS‡ = −5.97 cal/(mol·K)
L179: 

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1748:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_fb4edad458; normal termination: True
L4: RAW_L1744:                       ************************************
...CONTENT_TRUNCATED...
7: Property calculations            ...        0.259 sec (=   0.004 min)   0.0 %
L108: RAW_L1848: MP2 module                       ...     1436.729 sec (=  23.945 min)  79.4 %
- [derived] job= results/SN2_TS_Study_Report.md:162 ::
L157: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized TS geometry |
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency output |
L159: | `sn2_ts_opt/sn2_ts_opt.hess` |
...CONTENT_TRUNCATED...
plex (ClCH₃···Cl⁻).
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  
L178:    - ΔS‡ = −5.97 cal/(mol·K)

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe376; normal termi
...CONTENT_TRUNCATED...
-0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [derived] job= results/SN2_TS_Study_Report.md:163 ::
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency output |
L159: | `sn2_ts_opt/sn2_ts_opt.hess` | TS Hessian matrix |
L160: | `sn2_reactant_opt/sn2_reactan
...CONTENT_TRUNCATED...
···Cl⁻).
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  
L178:    - ΔS‡ = −5.97 cal/(mol·K)
L179: 

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe376; normal termination: Tr
...CONTENT_TRUNCATED...
0.247970  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [derived] job= results/SN2_TS_Study_Report.md:163 ::
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency output |
L159: | `sn2_ts_opt/sn2_ts_opt.hess` | TS Hessian matrix |
L160: | `sn2_reactant_opt/sn2_reactant_opt.xyz`
...CONTENT_TRUNCATED...
lex (ClCH₃···Cl⁻).
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  
L178:    - ΔS‡ = −5.97 cal/(mol·K)
L179: 

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe376; normal termination: Tru
...CONTENT_TRUNCATED...
0.247970  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [derived] job= results/SN2_TS_Study_Report.md:163 ::
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency output |
L159: | `sn2_ts_opt/sn2_ts_opt.hess` | TS Hessian matrix |
L160: | `sn2_reactant_opt/sn2_reactant_opt.xyz`
...CONTENT_TRUNCATED...
plex (ClCH₃···Cl⁻).
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  
L178:    - ΔS‡ = −5.97 cal/(mol·K)
L179: 

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe376; normal terminati
...CONTENT_TRUNCATED...
970  -0.164329   0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [derived] job= results/SN2_TS_Study_Report.md:163 ::
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency output |
L159: | `sn2_ts_opt/sn2_ts_opt.hess` | TS Hessian matrix |
L160: | `sn2_reactant_opt/sn2_reactant_op
...CONTENT_TRUNCATED...
lCH₃···Cl⁻).
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  
L178:    - ΔS‡ = −5.97 cal/(mol·K)
L179: 

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe376;
...CONTENT_TRUNCATED...
0.123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [derived] job= results/SN2_TS_Study_Report.md:161 ::
L156: |------|-------------|
L157: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized TS geometry |
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency ou
...CONTENT_TRUNCATED...
duct ion-dipole complex (ClCH₃···Cl⁻).
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5521:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_d48b8fe37
...CONTENT_TRUNCATED...
123227   0.212608
L98: RAW_L5611: 
L99: RAW_L5612: 
L100: RAW_L5613: -----------
L101: RAW_L5614: IR SPECTRUM
L102: RAW_L5615: -----------
L103: RAW_L5616: 
- [derived] job= results/SN2_TS_Study_Report.md:161 ::
L156: |------|-------------|
L157: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized TS geometry |
L158: | `sn2_ts_opt/sn2_ts_opt.out` | TS optimization + frequency
...CONTENT_TRUNCATED...
t ion-dipole complex (ClCH₃···Cl⁻).
L174: 
L175: 4. **Activation parameters extracted**:
L176:    - ΔG‡ = +14.65 kcal/mol
L177:    - ΔH‡ = +12.87 kcal/mol  

## Agent-delivered final report excerpt
No assistant report text was found.
