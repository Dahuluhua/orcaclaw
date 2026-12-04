# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 2
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Reaction_Mechanisms_iter2
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=46
Artifact extensions: .engrad=3, .gbw=5, .hess=4, .inp=3, .md=1, .opt=2, .out=9, .png=1, .txt=4, .xyz=14

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
sn2_irc | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C IRC TightSCF | -1/1 | -959.279236058519// | ;0 | DIPOLE;IRC;MOLECULAR_DYNAMICS;POPULATIONS |
sn2_reactant_opt | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C Opt NumFreq TightSCF | -1/1 | -959.301181147808/-959.25634879/-959.29070029 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
sn2_ts_opt | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C OptTS NumFreq TightSCF | -1/1 | -959.279235984679/-959.23587017/-959.26738317 | -507.02;1 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- report/sn2_irc_profile.png | bytes=103947
- report/SN2_Reaction_Study_Report.md | bytes=6512
- sn2_irc/sn2_irc_IRC_B.xyz | bytes=512
- sn2_irc/sn2_irc_IRC_B_trj.xyz | bytes=4816
- sn2_irc/sn2_irc_IRC_F.xyz | bytes=512
- sn2_irc/sn2_irc_IRC_F_trj.xyz | bytes=4816
- sn2_irc/sn2_irc_IRC_Full_trj.xyz | bytes=10063
- sn2_irc/sn2_ts_opt.hess | bytes=18291
- sn2_irc/sn2_ts_opt.xyz | bytes=509
- sn2_reactant_complex_initial.xyz | bytes=310
- sn2_reactant_opt/sn2_reactant_complex_initial.xyz | bytes=310
- sn2_reactant_opt/sn2_reactant_opt.hess | bytes=18291
- sn2_reactant_opt/sn2_reactant_opt.xyz | bytes=515
- sn2_reactant_opt/sn2_reactant_opt_trj.xyz | bytes=2429
- sn2_ts_guess_initial.xyz | bytes=312
- sn2_ts_opt/sn2_ts_guess_initial.xyz | bytes=312
- sn2_ts_opt/sn2_ts_opt.001.hess | bytes=18291
- sn2_ts_opt/sn2_ts_opt.hess | bytes=18291
- sn2_ts_opt/sn2_ts_opt.xyz | bytes=509
- sn2_ts_opt/sn2_ts_opt_trj.xyz | bytes=1705

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [derived] job= report/SN2_Reaction_Study_Report.md:138 ::
L133: | `sn2_reactant_opt/sn2_reactant_opt.out` | Reactant optimization output |
L134: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized transition state geome
...CONTENT_TRUNCATED...
- ΔS‡ = **-5.97 cal/(mol·K)**
L152: 
L153: 4. **Literature Agreement**: Results are consistent with published high-level ab initio calculations.
L154: 
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0
...CONTENT_TRUNCATED...
1   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [derived] job= report/SN2_Reaction_Study_Report.md:144 ::
L139: 
L140: ---
L141: 
L142: ## 7. Conclusions
L143: 
L144: 1. **TS Successfully Located**: The D₃ₕ symmetric SN2 transition state [Cl---CH₃---Cl]⁻ was optimized at RI
...CONTENT_TRUNCATED...
h-level ab initio calculations.
L154: 
L155: ---
L156: 
L157: ## 8. References
L158: 
L159: See `references.bib` for complete citations. Key software references:
L160: 
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1831:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_ff6421e849; normal termination: True
L4: RAW_L1827:                       *****************************
...CONTENT_TRUNCATED...
tup calculation              ...      120.220 sec (=   2.004 min)   8.6 %
L108: RAW_L1931: SCF iterations                   ...      284.929 sec (=   4.749 min)  20.4 %

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [derived] job= report/SN2_Reaction_Study_Report.md:137 ::
L132: | `sn2_reactant_opt/sn2_reactant_opt.xyz` | Optimized reactant complex geometry |
L133: | `sn2_reactant_opt/sn2_reactant_opt.out` | Reactant optimization output |
L134
...CONTENT_TRUNCATED...
*14.63 kcal/mol**  
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**
L152: 
L153: 4. **Literature Agreement**: Results are consistent with published high-level ab initio calculations.
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1831:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_ff6421e849; normal termination: True
L4: RAW_L1827:                       **********************************
...CONTENT_TRUNCATED...
Startup calculation              ...      120.220 sec (=   2.004 min)   8.6 %
L108: RAW_L1931: SCF iterations                   ...      284.929 sec (=   4.749 min)  20.4 %

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [derived] job= report/SN2_Reaction_Study_Report.md:138 ::
L133: | `sn2_reactant_opt/sn2_reactant_opt.out` | Reactant optimization output |
L134: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized transition state geometry |
L135:
...CONTENT_TRUNCATED...
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**
L152: 
L153: 4. **Literature Agreement**: Results are consistent with published high-level ab initio calculations.
L154: 
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99bc; nor
...CONTENT_TRUNCATED...
8  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=sn2_ts_guess_initial sn2_ts_guess_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_guess_initial.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b993d61ccc
...CONTENT_TRUNCATED...
.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=sn2_ts_opt sn2_irc/sn2_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_irc/sn2_ts_opt.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=56f5c1d24e9236c947e7bbd3fb7086ef3dee21f0fe1d955727b62e3
...CONTENT_TRUNCATED...
77324
L10: Cl 0.00000003 -0.00000007 -2.27777286
L11: H 1.06814198 0.00000003 -0.00000008
L12: H -0.53407103 0.92503804 -0.00000009
L13: H -0.53407104 -0.92503798 -0.00000010

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=sn2_ts_guess_initial sn2_ts_guess_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_guess_initial.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66
...CONTENT_TRUNCATED...
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=sn2_ts_opt sn2_irc/sn2_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_irc/sn2_ts_opt.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=56f5c1d24e9236c947e7bbd3fb7086ef3dee21f0fe1d9
...CONTENT_TRUNCATED...
Cl 0.00000003 -0.00000007 -2.27777286
L11: H 1.06814198 0.00000003 -0.00000008
L12: H -0.53407103 0.92503804 -0.00000009
L13: H -0.53407104 -0.92503798 -0.00000010

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=sn2_ts_guess_initial sn2_ts_guess_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_guess_initial.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b993d
...CONTENT_TRUNCATED...
0000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=sn2_ts_opt sn2_irc/sn2_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_irc/sn2_ts_opt.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=56f5c1d24e9236c947e7bbd3fb7086ef3dee21f0fe1d955727
...CONTENT_TRUNCATED...
L10: Cl 0.00000003 -0.00000007 -2.27777286
L11: H 1.06814198 0.00000003 -0.00000008
L12: H -0.53407103 0.92503804 -0.00000009
L13: H -0.53407104 -0.92503798 -0.00000010

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=sn2_ts_guess_initial sn2_ts_guess_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts_guess_initial.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=350cec59721dcbdbc3957dc602900253422af544d66b993d61cccf2
...CONTENT_TRUNCATED...
2.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530700 0.00000000
L13: H -0.54000000 -0.93530700 0.00000000
- [geometry] job=sn2_ts_opt sn2_irc/sn2_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_irc/sn2_ts_opt.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=56f5c1d24e9236c947e7bbd3fb7086ef3dee21f0fe1d955727b62e356
...CONTENT_TRUNCATED...
7777324
L10: Cl 0.00000003 -0.00000007 -2.27777286
L11: H 1.06814198 0.00000003 -0.00000008
L12: H -0.53407103 0.92503804 -0.00000009
L13: H -0.53407104 -0.92503798 -0.00000010

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66, 991.96
...CONTENT_TRUNCATED...
-0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5312:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 974
...CONTENT_TRUNCATED...
-0.000000   0.000000   0.000000
L98: RAW_L5402: 
L99: RAW_L5403: 
L100: RAW_L5404: -----------
L101: RAW_L5405: IR SPECTRUM
L102: RAW_L5406: -----------
L103: RAW_L5407: 

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66, 991.96, 1326
...CONTENT_TRUNCATED...
7892  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5312:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 974.83, 1
...CONTENT_TRUNCATED...
0000  -0.000000   0.000000   0.000000
L98: RAW_L5402: 
L99: RAW_L5403: 
L100: RAW_L5404: -----------
L101: RAW_L5405: IR SPECTRUM
L102: RAW_L5406: -----------
L103: RAW_L5407: 

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66, 991.
...CONTENT_TRUNCATED...
.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5312:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 9
...CONTENT_TRUNCATED...
.000000   0.000000   0.000000
L98: RAW_L5402: 
L99: RAW_L5403: 
L100: RAW_L5404: -----------
L101: RAW_L5405: IR SPECTRUM
L102: RAW_L5406: -----------
L103: RAW_L5407: 

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66, 991.9
...CONTENT_TRUNCATED...
0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5312:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 97
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
L98: RAW_L5402: 
L99: RAW_L5403: 
L100: RAW_L5404: -----------
L101: RAW_L5405: IR SPECTRUM
L102: RAW_L5406: -----------
L103: RAW_L5407: 

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66, 991.96, 1326.10, 14
...CONTENT_TRUNCATED...
0.247892  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5312:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 974.83, 1057.47,
...CONTENT_TRUNCATED...
0.000000  -0.000000   0.000000   0.000000
L98: RAW_L5402: 
L99: RAW_L5403: 
L100: RAW_L5404: -----------
L101: RAW_L5405: IR SPECTRUM
L102: RAW_L5406: -----------
L103: RAW_L5407: 

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66, 9
...CONTENT_TRUNCATED...
4228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5312:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83
...CONTENT_TRUNCATED...
0000   0.000000   0.000000
L98: RAW_L5402: 
L99: RAW_L5403: 
L100: RAW_L5404: -----------
L101: RAW_L5405: IR SPECTRUM
L102: RAW_L5406: -----------
L103: RAW_L5407: 

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66, 991.96, 1
...CONTENT_TRUNCATED...
2  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5312:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 974.83
...CONTENT_TRUNCATED...
0  -0.000000   0.000000   0.000000
L98: RAW_L5402: 
L99: RAW_L5403: 
L100: RAW_L5404: -----------
L101: RAW_L5405: IR SPECTRUM
L102: RAW_L5406: -----------
L103: RAW_L5407: 

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=sn2_irc normal=True sn2_irc/sn2_irc.inp:4 ::
L2: # SN2 IRC (Intrinsic Reaction Coordinate) Calculation
L3: # System: [Cl---CH3---Cl]- transition state
L4: # Method: RI-MP2/cc-pVTZ
L5: # Direction: Both forward and backward from TS
L6: #
L7: 
L8: ! RI-MP2 cc-pVTZ cc-pVTZ/C IRC TightSCF
L9: 
L10: %pal
L11:   nprocs 8
L12: end
L13: 
- [orca_input] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.inp:4 ::
L2: # SN2 Reactant Complex Optimization + Frequency
L3: # System: Ion-dipole complex Cl-...H3C-Cl
L4: # Method: RI-MP2/cc-pVTZ
L5: #
L6: 
L7: ! RI-MP2 cc-pVTZ cc-pVTZ/C Opt NumFreq TightSCF
L8: 
L9: %pal
L10:   nprocs 8
L11: end
L12: 
L13: %maxcore 4000

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1831:14 ::
L8: RAW_L1831:                        IRC PATH SUMMARY              
L9: RAW_L1832: ---------------------------------------------------------------
L10: RAW_L1833: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1930: Startup calculation              ...      120.220 sec (=   2.004 min)   8.6 %
L108: RAW_L1931: SCF iterations                   ...      284.929 sec (=   4.749 min)  20.4 %
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66, 991.96, 1326.10, 1479.2
...CONTENT_TRUNCATED...
1326   0.247892  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1831:14 ::
L8: RAW_L1831:                        IRC PATH SUMMARY              
L9: RAW_L1832: ---------------------------------------------------------------
L10: RAW_L1833: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1930: Startup calculation              ...      120.220 sec (=   2.004 min)   8.6 %
L108: RAW_L1931: SCF iterations                   ...      284.929 sec (=   4.749 min)  20.4 %
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66, 991.96, 1326.10, 1479.2
...CONTENT_TRUNCATED...
1326   0.247892  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 69.74, 69.78, 113.20, 673.83, 991.66,
...CONTENT_TRUNCATED...
228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5312:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.8
...CONTENT_TRUNCATED...
000   0.000000   0.000000
L98: RAW_L5402: 
L99: RAW_L5403: 
L100: RAW_L5404: -----------
L101: RAW_L5405: IR SPECTRUM
L102: RAW_L5406: -----------
L103: RAW_L5407: 

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99bc; norma
...CONTENT_TRUNCATED...
228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5312:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_ts_opt/sn2_ts_opt.out
L3: Job: sn2_ts_opt; record: common_3ca1a34352; normal termination: Tru
...CONTENT_TRUNCATED...
000   0.000000   0.000000
L98: RAW_L5402: 
L99: RAW_L5403: 
L100: RAW_L5404: -----------
L101: RAW_L5405: IR SPECTRUM
L102: RAW_L5406: -----------
L103: RAW_L5407: 

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99bc; normal termination: True
...CONTENT_TRUNCATED...
6   0.247892  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [derived] job= report/SN2_Reaction_Study_Report.md:144 ::
L139: 
L140: ---
L141: 
L142: ## 7. Conclusions
L143: 
L144: 1. **TS Successfully Located**: The D₃ₕ symmetric SN2 transition state [Cl---CH₃---Cl]⁻ was optimized at RI-MP2/cc-pVTZ wit
...CONTENT_TRUNCATED...
th published high-level ab initio calculations.
L154: 
L155: ---
L156: 
L157: ## 8. References
L158: 
L159: See `references.bib` for complete citations. Key software references:
L160: 

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99bc; normal terminati
...CONTENT_TRUNCATED...
892  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [derived] job= report/SN2_Reaction_Study_Report.md:144 ::
L139: 
L140: ---
L141: 
L142: ## 7. Conclusions
L143: 
L144: 1. **TS Successfully Located**: The D₃ₕ symmetric SN2 transition state [Cl---CH₃---Cl]⁻ was optimized at RI-MP2/cc
...CONTENT_TRUNCATED...
hed high-level ab initio calculations.
L154: 
L155: ---
L156: 
L157: ## 8. References
L158: 
L159: See `references.bib` for complete citations. Key software references:
L160: 

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1831:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_ff6421e849; normal termination: True
L4: RAW_L1827:                       ***********************************
...CONTENT_TRUNCATED...
: Startup calculation              ...      120.220 sec (=   2.004 min)   8.6 %
L108: RAW_L1931: SCF iterations                   ...      284.929 sec (=   4.749 min)  20.4 %
- [derived] job= report/SN2_Reaction_Study_Report.md:138 ::
L133: | `sn2_reactant_opt/sn2_reactant_opt.out` | Reactant optimization output |
L134: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized transition state geometry |
L135: | `sn2_ts_o
...CONTENT_TRUNCATED...
kcal/mol**  
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**
L152: 
L153: 4. **Literature Agreement**: Results are consistent with published high-level ab initio calculations.
L154: 

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1831:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_ff6421e849; normal termination: True
L4: RAW_L1827:                       ************************************
...CONTENT_TRUNCATED...
0: Startup calculation              ...      120.220 sec (=   2.004 min)   8.6 %
L108: RAW_L1931: SCF iterations                   ...      284.929 sec (=   4.749 min)  20.4 %
- [derived] job= report/SN2_Reaction_Study_Report.md:137 ::
L132: | `sn2_reactant_opt/sn2_reactant_opt.xyz` | Optimized reactant complex geometry |
L133: | `sn2_reactant_opt/sn2_reactant_opt.out` | Reactant optimization output |
L134:
...CONTENT_TRUNCATED...
**14.63 kcal/mol**  
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**
L152: 
L153: 4. **Literature Agreement**: Results are consistent with published high-level ab initio calculations.

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99bc; normal termi
...CONTENT_TRUNCATED...
-0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [derived] job= report/SN2_Reaction_Study_Report.md:138 ::
L133: | `sn2_reactant_opt/sn2_reactant_opt.out` | Reactant optimization output |
L134: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized transition state geometry |
L135: | `sn2_t
...CONTENT_TRUNCATED...
al/mol**  
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**
L152: 
L153: 4. **Literature Agreement**: Results are consistent with published high-level ab initio calculations.
L154: 

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99bc; normal termination: Tr
...CONTENT_TRUNCATED...
0.247892  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [derived] job= report/SN2_Reaction_Study_Report.md:138 ::
L133: | `sn2_reactant_opt/sn2_reactant_opt.out` | Reactant optimization output |
L134: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized transition state geometry |
L135: | `sn2_ts_opt/sn2_
...CONTENT_TRUNCATED...
**14.63 kcal/mol**  
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**
L152: 
L153: 4. **Literature Agreement**: Results are consistent with published high-level ab initio calculations.
L154: 

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99bc; normal termination: Tru
...CONTENT_TRUNCATED...
0.247892  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [derived] job= report/SN2_Reaction_Study_Report.md:138 ::
L133: | `sn2_reactant_opt/sn2_reactant_opt.out` | Reactant optimization output |
L134: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized transition state geometry |
L135: | `sn2_ts_opt/sn2_t
...CONTENT_TRUNCATED...
**14.63 kcal/mol**  
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**
L152: 
L153: 4. **Literature Agreement**: Results are consistent with published high-level ab initio calculations.
L154: 

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99bc; normal terminati
...CONTENT_TRUNCATED...
892  -0.164228  -0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [derived] job= report/SN2_Reaction_Study_Report.md:138 ::
L133: | `sn2_reactant_opt/sn2_reactant_opt.out` | Reactant optimization output |
L134: | `sn2_ts_opt/sn2_ts_opt.xyz` | Optimized transition state geometry |
L135: | `sn2_ts_op
...CONTENT_TRUNCATED...
3 kcal/mol**  
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**
L152: 
L153: 4. **Literature Agreement**: Results are consistent with published high-level ab initio calculations.
L154: 

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99bc;
...CONTENT_TRUNCATED...
-0.123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [derived] job= report/SN2_Reaction_Study_Report.md:135 ::
L130: | File | Description |
L131: |------|-------------|
L132: | `sn2_reactant_opt/sn2_reactant_opt.xyz` | Optimized reactant complex geometry |
L133: | `sn2_
...CONTENT_TRUNCATED...
⁻).
L147: 
L148: 3. **Activation Parameters**:
L149:    - ΔH‡ = **12.85 kcal/mol**
L150:    - ΔG‡ = **14.63 kcal/mol**  
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=sn2_reactant_opt normal=True sn2_reactant_opt/sn2_reactant_opt.out#vibrational_frequencies@L5952:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_reactant_opt/sn2_reactant_opt.out
L3: Job: sn2_reactant_opt; record: common_0eb0af99b
...CONTENT_TRUNCATED...
123151   0.212470
L98: RAW_L6042: 
L99: RAW_L6043: 
L100: RAW_L6044: -----------
L101: RAW_L6045: IR SPECTRUM
L102: RAW_L6046: -----------
L103: RAW_L6047: 
- [derived] job= report/SN2_Reaction_Study_Report.md:135 ::
L130: | File | Description |
L131: |------|-------------|
L132: | `sn2_reactant_opt/sn2_reactant_opt.xyz` | Optimized reactant complex geometry |
L133: | `s
...CONTENT_TRUNCATED...
L147: 
L148: 3. **Activation Parameters**:
L149:    - ΔH‡ = **12.85 kcal/mol**
L150:    - ΔG‡ = **14.63 kcal/mol**  
L151:    - ΔS‡ = **-5.97 cal/(mol·K)**

## Agent-delivered final report excerpt
No assistant report text was found.
