# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 5
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Reaction_Mechanisms_iter5
Indexed calculations=4; normal terminations=1; logical jobs=4; scientific artifacts=73
Artifact extensions: .csv=3, .engrad=4, .gbw=6, .hess=4, .inp=10, .md=1, .opt=2, .out=17, .txt=5, .xyz=21

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
SN2_IRC | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF IRC | -1/1 | -959.279236058494// | ;0 | DIPOLE;IRC;MOLECULAR_DYNAMICS;POPULATIONS |
CH3Cl_opt | 1/0 | FAILED(exit=) | ! RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF Opt NumFreq | 0/1 | -499.520198818645/-499.47792903/-499.50449259 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
Cl_anion_sp | 1/0 | FAILED(exit=) | ! RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF NumFreq | -1/1 | -459.761619614912/-459.75925913/-459.77666176 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
SN2_TS_opt | 1/0 | FAILED(exit=) | ! RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF OptTS NumFreq | -1/1 | -959.279235914440/-959.23587026/-959.26738321 | -507.02;1 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- CH3Cl/CH3Cl.xyz | bytes=203
- CH3Cl/CH3Cl_xtb.xyz | bytes=460
- CH3Cl_initial.xyz | bytes=203
- CH3Cl_opt/CH3Cl_opt_Compound_1.hess | bytes=13290
- CH3Cl_opt/CH3Cl_opt_Compound_1.xyz | bytes=444
- CH3Cl_opt/CH3Cl_opt_Compound_1_trj.xyz | bytes=1216
- CH3Cl_opt/CH3Cl_thermo.csv | bytes=0
- CH3Cl_opt/CH3Cl_xtb.xyz | bytes=460
- Cl_anion/Cl_anion.xyz | bytes=52
- Cl_anion_initial.xyz | bytes=52
- Cl_anion_sp/Cl_anion.xyz | bytes=52
- Cl_anion_
...CONTENT_TRUNCATED...
C/SN2_TS_optimized.hess | bytes=18291
- SN2_IRC/SN2_TS_optimized.xyz | bytes=520
- SN2_Reaction_Report.md | bytes=6045
- SN2_TS/SN2_TS.xyz | bytes=267
- SN2_TS_initial.xyz | bytes=267
- SN2_TS_opt/SN2_TS.xyz | bytes=267
- SN2_TS_opt/SN2_TS_opt_Compound_1.hess | bytes=18291
- SN2_TS_opt/SN2_TS_opt_Compound_1.xtbhess.xyz | bytes=492
- SN2_TS_opt/SN2_TS_opt_Compound_1.xyz | bytes=520
- SN2_TS_opt/SN2_TS_opt_Compound_1_trj.xyz | bytes=1760
- SN2_TS_opt/SN2_TS_thermo.csv | bytes=0

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [derived] job= SN2_Reaction_Report.md:154 ::
L149: |-------------|-----------|------------|
L150: | CH₃Cl optimization | CH3Cl_opt/ | CH3Cl_opt_Compound_1.xyz, .hess, .out |
L151: | TS optimizatio
...CONTENT_TRUNCATED...
_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termin
...CONTENT_TRUNCATED...
000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [derived] job= SN2_Reaction_Report.md:154 ::
L149: |-------------|-----------|------------|
L150: | CH₃Cl optimization | CH3Cl_opt/ | CH3Cl_opt_Compound_1.xyz, .hess, .out |
L151: | TS optimization | SN2_TS_opt/ |
...CONTENT_TRUNCATED...
| SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*
- [structured] job=SN2_IRC normal=True SN2_IRC/SN2_IRC.out#irc_path@L1840:8 ::
L2: Source: SN2_IRC/SN2_IRC.out
L3: Job: SN2_IRC; record: common_08cf1fc6fa; normal termination: True
L4: RAW_L1836:                       *****************************
...CONTENT_TRUNCATED...
erty calculations            ...        0.261 sec (=   0.004 min)   0.0 %
L108: RAW_L1940: MP2 module                       ...      923.981 sec (=  15.400 min)  71.3 %

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [derived] job= SN2_Reaction_Report.md:153 ::
L148: | Calculation | Directory | Key Output |
L149: |-------------|-----------|------------|
L150: | CH₃Cl optimization | CH3Cl_opt/ | CH3Cl_opt_Compound_1.xyz, .hess, .out
...CONTENT_TRUNCATED...
| IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*
- [structured] job=SN2_IRC normal=True SN2_IRC/SN2_IRC.out#irc_path@L1840:8 ::
L2: Source: SN2_IRC/SN2_IRC.out
L3: Job: SN2_IRC; record: common_08cf1fc6fa; normal termination: True
L4: RAW_L1836:                       **********************************
...CONTENT_TRUNCATED...
Property calculations            ...        0.261 sec (=   0.004 min)   0.0 %
L108: RAW_L1940: MP2 module                       ...      923.981 sec (=  15.400 min)  71.3 %

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [derived] job= SN2_Reaction_Report.md:154 ::
L149: |-------------|-----------|------------|
L150: | CH₃Cl optimization | CH3Cl_opt/ | CH3Cl_opt_Compound_1.xyz, .hess, .out |
L151: | TS optimization | SN2_TS_
...CONTENT_TRUNCATED...
_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination: Fals
...CONTENT_TRUNCATED...
224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=SN2_TS SN2_TS/SN2_TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: SN2_TS/SN2_TS.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=2d422b9d6ee8612bbe4b0cc84a492aa09c2de331d3ccb769adb00ff76503
...CONTENT_TRUNCATED...
.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530000 0.00000000
L13: H -0.54000000 -0.93530000 0.00000000
- [geometry] job=CH3Cl_xtb CH3Cl/CH3Cl_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CH3Cl/CH3Cl_xtb.xyz
L3: atom_count=5; formula=CClH3; coordinate_sha256=b41ee097590553c84ac20abfa8f78e2f858382a13450b3b4068c93e1cd5
...CONTENT_TRUNCATED...
013497
L9: Cl 1.62332821 0.06746370 -0.00145336
L10: H -0.46979897 -0.54609524 -0.88599737
L11: H -0.46909605 -0.52454901 0.89928841
L12: H -0.53366284 1.00944716 -0.01197266

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=SN2_TS SN2_TS/SN2_TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: SN2_TS/SN2_TS.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=2d422b9d6ee8612bbe4b0cc84a492aa09c2de331d3ccb769ad
...CONTENT_TRUNCATED...
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530000 0.00000000
L13: H -0.54000000 -0.93530000 0.00000000
- [geometry] job=CH3Cl_xtb CH3Cl/CH3Cl_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CH3Cl/CH3Cl_xtb.xyz
L3: atom_count=5; formula=CClH3; coordinate_sha256=b41ee097590553c84ac20abfa8f78e2f858382a13450b3b40
...CONTENT_TRUNCATED...
Cl 1.62332821 0.06746370 -0.00145336
L10: H -0.46979897 -0.54609524 -0.88599737
L11: H -0.46909605 -0.52454901 0.89928841
L12: H -0.53366284 1.00944716 -0.01197266

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=SN2_TS SN2_TS/SN2_TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: SN2_TS/SN2_TS.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=2d422b9d6ee8612bbe4b0cc84a492aa09c2de331d3ccb769adb00ff
...CONTENT_TRUNCATED...
0000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530000 0.00000000
L13: H -0.54000000 -0.93530000 0.00000000
- [geometry] job=CH3Cl_xtb CH3Cl/CH3Cl_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CH3Cl/CH3Cl_xtb.xyz
L3: atom_count=5; formula=CClH3; coordinate_sha256=b41ee097590553c84ac20abfa8f78e2f858382a13450b3b4068c93
...CONTENT_TRUNCATED...
7
L9: Cl 1.62332821 0.06746370 -0.00145336
L10: H -0.46979897 -0.54609524 -0.88599737
L11: H -0.46909605 -0.52454901 0.89928841
L12: H -0.53366284 1.00944716 -0.01197266

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=SN2_TS SN2_TS/SN2_TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: SN2_TS/SN2_TS.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=2d422b9d6ee8612bbe4b0cc84a492aa09c2de331d3ccb769adb00ff765039e
...CONTENT_TRUNCATED...
2.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530000 0.00000000
L13: H -0.54000000 -0.93530000 0.00000000
- [geometry] job=CH3Cl_xtb CH3Cl/CH3Cl_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: CH3Cl/CH3Cl_xtb.xyz
L3: atom_count=5; formula=CClH3; coordinate_sha256=b41ee097590553c84ac20abfa8f78e2f858382a13450b3b4068c93e1cd537
...CONTENT_TRUNCATED...
00013497
L9: Cl 1.62332821 0.06746370 -0.00145336
L10: H -0.46979897 -0.54609524 -0.88599737
L11: H -0.46909605 -0.52454901 0.89928841
L12: H -0.53366284 1.00944716 -0.01197266

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
RAW_L1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 767.55, 1042.71, 1043.11, 1395.28, 1504.28,
...CONTENT_TRUNCATED...
13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
l
L97: RAW_L1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 767.55, 1042.71, 1043.11, 1395.28, 1504.28, 1504.3
...CONTENT_TRUNCATED...
4052:  13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (already a
...CONTENT_TRUNCATED...
AW_L1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 767.55, 1042.71, 1043.11, 1395.28, 1504.28
...CONTENT_TRUNCATED...
3:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
RAW_L1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 767.55, 1042.71, 1043.11, 1395.28, 1504.28,
...CONTENT_TRUNCATED...
13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: R
...CONTENT_TRUNCATED...
kcal/mol
L97: RAW_L1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 767.55, 1042.71, 1043.11, 1395.28, 1504.28, 1504.39, 3114
...CONTENT_TRUNCATED...
: RAW_L4052:  13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
L1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 767.55, 1042.71, 1043.11, 1395.28, 1504
...CONTENT_TRUNCATED...
3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
97: RAW_L1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 767.55, 1042.71, 1043.11, 1395.28, 1504.28, 150
...CONTENT_TRUNCATED...
2:  13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=SN2_IRC normal=True SN2_IRC/SN2_IRC.inp:25 ::
L23:   Scale_Init_Displ 0.1
L24:   
L25:   # IRC path step control
L26:   Scale_Displ_SD   0.15
L27:   Adapt_Scale_Displ true
L28:   
L29:   # Print trajectory for visualization
L30:   PrintLevel       1
L31: end
L32: 
L33: * xyzfile -1 1 SN2_TS_optimized.xyz
- [orca_input] job=SN2_TS_opt normal=False SN2_TS_opt/SN2_TS_opt.inp:63 ::
L61:   print("\n=== SN2 TS Thermochemistry Summary ===\n");
L62:   print("SCF Energy:        %18.12lf Eh\n", scf_e);
L63:   print("MP2 Total Energy:  %18.12lf Eh\n", mp2_e);
L64:
...CONTENT_TRUNCATED...
t("======================================\n");
L70: 
L71:   If (nimag < 1 or nimag > 1) Then
L72:     print("WARNING: Expected 1 imaginary frequency for TS, found %d!\n", nimag);

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=SN2_IRC normal=True SN2_IRC/SN2_IRC.out#irc_path@L1840:14 ::
L8: RAW_L1840:                        IRC PATH SUMMARY              
L9: RAW_L1841: ---------------------------------------------------------------
L10: RAW_L1842: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1939: Property calculations            ...        0.261 sec (=   0.004 min)   0.0 %
L108: RAW_L1940: MP2 module                       ...      923.981 sec (=  15.400 min)  71.3 %
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
.89 kcal/mol
L97: RAW_L1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=SN2_IRC normal=True SN2_IRC/SN2_IRC.out#irc_path@L1840:14 ::
L8: RAW_L1840:                        IRC PATH SUMMARY              
L9: RAW_L1841: ---------------------------------------------------------------
L10: RAW_L1842: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1939: Property calculations            ...        0.261 sec (=   0.004 min)   0.0 %
L108: RAW_L1940: MP2 module                       ...      923.981 sec (=  15.400 min)  71.3 %
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
.89 kcal/mol
L97: RAW_L1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:14 ::
L8: RAW_L1604: VIBRATIONAL FREQUENCIES
L9: RAW_L1605: -----------------------
L10: RAW_L1606: 
L11: RAW_L1607: Scaling factor for frequencies =  1.000000000  (alrea
...CONTENT_TRUNCATED...
1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 767.55, 1042.71, 1043.11, 1395.28, 150
...CONTENT_TRUNCATED...
3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination: False
...CONTENT_TRUNCATED...
3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)
- [structured] job=Cl_anion_sp normal=False Cl_anion_sp/Cl_anion_sp.out#vibrational_frequencies@L1604:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: Cl_anion_sp/Cl_anion_sp.out
L3: Job: Cl_anion_sp; record: common_d3b55e30cb; normal termination:
...CONTENT_TRUNCATED...
1693: 
L98: RAW_L1694: 
L99: RAW_L1695: --------
L100: RAW_L1696: ENTHALPY
L101: RAW_L1697: --------
L102: RAW_L1698: 
L103: RAW_L1699: The enthalpy is H = U + kB*T

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination: False
L4: Machine-extracte
...CONTENT_TRUNCATED...
2: RAW_L4052:  13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination: False
L4: Machine
...CONTENT_TRUNCATED...
052:  13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=SN2_IRC normal=True SN2_IRC/SN2_IRC.out#irc_path@L1840:8 ::
L2: Source: SN2_IRC/SN2_IRC.out
L3: Job: SN2_IRC; record: common_08cf1fc6fa; normal termination: True
L4: RAW_L1836:                       ***********************************
...CONTENT_TRUNCATED...
: Property calculations            ...        0.261 sec (=   0.004 min)   0.0 %
L108: RAW_L1940: MP2 module                       ...      923.981 sec (=  15.400 min)  71.3 %
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=SN2_IRC normal=True SN2_IRC/SN2_IRC.out#irc_path@L1840:8 ::
L2: Source: SN2_IRC/SN2_IRC.out
L3: Job: SN2_IRC; record: common_08cf1fc6fa; normal termination: True
L4: RAW_L1836:                       ************************************
...CONTENT_TRUNCATED...
9: Property calculations            ...        0.261 sec (=   0.004 min)   0.0 %
L108: RAW_L1940: MP2 module                       ...      923.981 sec (=  15.400 min)  71.3 %
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination: False
L4: Mac
...CONTENT_TRUNCATED...
13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination: False
L4: Machine-extra
...CONTENT_TRUNCATED...
RAW_L4052:  13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination: False
L4: Machine-extrac
...CONTENT_TRUNCATED...
RAW_L4052:  13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination: False
L4: Machine
...CONTENT_TRUNCATED...
052:  13:   3224.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination: F
...CONTENT_TRUNCATED...
.89   0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=CH3Cl_opt normal=False CH3Cl_opt/CH3Cl_opt.out#vibrational_frequencies@L3958:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: CH3Cl_opt/CH3Cl_opt.out
L3: Job: CH3Cl_opt; record: common_c30b273572; normal termination
...CONTENT_TRUNCATED...
0.000747    3.77  0.000072  ( 0.000158 -0.008497  0.000156)
L103: RAW_L4053:  14:   3226.00   0.000750    3.79  0.000073  (-0.000006 -0.000159 -0.008519)
- [derived] job= SN2_Reaction_Report.md:158 ::
L153: | IRC | SN2_IRC/ | SN2_IRC_IRC_Full_trj.xyz |
L154: | References | ./ | final_references.bibtex |
L155: 
L156: ---
L157: 
L158: *Report generated from ORCA 6.0 calculations*

## Agent-delivered final report excerpt
No assistant report text was found.
