# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 4
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Reaction_Mechanisms_iter4
Indexed calculations=5; normal terminations=4; logical jobs=5; scientific artifacts=55
Artifact extensions: .engrad=3, .gbw=6, .hess=4, .inp=5, .md=1, .opt=2, .out=11, .txt=6, .xyz=17

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
chloride_sp | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF | -1/1 | -459.761619614914// | ;0 | DIPOLE;POPULATIONS |
methyl_chloride_opt | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF Opt NumFreq | 0/1 | -499.520198848973/-499.47792819/-499.50449077 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
sn2_irc | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF IRC | -1/1 | -959.279236058521// | ;0 | DIPOLE;IRC;MOLECULAR_DYNAMICS;POPULATIONS |
sn2_ts_opt | 1/1 | NORMAL | ! RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF OptTS NumFreq | -1/1 | -959.279235984676/-959.23587017/-959.26738317 | -507.02;1 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
chloride_opt | 1/0 | FAILED(exit=) | ! RI-MP2 cc-pVTZ cc-pVTZ/C TightSCF Opt NumFreq | -1/1 | // | ;0 | |

## High-value scientific sidecars
- chloride/chloride.xyz | bytes=71
- chloride_opt/chloride.xyz | bytes=71
- chloride_sp/chloride.xyz | bytes=71
- final_report/SN2_TS_Study_Report.md | bytes=6416
- methyl_chloride/methyl_chloride.xyz | bytes=269
- methyl_chloride_opt/methyl_chloride.xyz | bytes=269
- methyl_chloride_opt/methyl_chloride_opt.hess | bytes=13290
- methyl_chloride_opt/methyl_chloride_opt.xyz | bytes=443
- methyl_chloride_opt/methyl_chloride_opt_trj.xyz | bytes=33
...CONTENT_TRUNCATED...
z | bytes=4816
- sn2_irc/sn2_irc_IRC_F.xyz | bytes=512
- sn2_irc/sn2_irc_IRC_F_trj.xyz | bytes=4816
- sn2_irc/sn2_irc_IRC_Full_trj.xyz | bytes=10063
- sn2_irc/sn2_ts_opt.hess | bytes=18291
- sn2_irc/sn2_ts_opt.xyz | bytes=509
- sn2_ts/sn2_ts_guess.xyz | bytes=342
- sn2_ts_opt/sn2_ts_guess.xyz | bytes=342
- sn2_ts_opt/sn2_ts_opt.001.hess | bytes=18291
- sn2_ts_opt/sn2_ts_opt.hess | bytes=18291
- sn2_ts_opt/sn2_ts_opt.xyz | bytes=509
- sn2_ts_opt/sn2_ts_opt_trj.xyz | bytes=1705

## Rubric-directed evidence

### CQE09_01 [P] critical=True
Criterion: Is a scientifically valid reactant reference defined for chloride attack on methyl chloride: the native CH3Cl···Cl− encounter complex or a rigorously defined separated-reactant alternative?
- [derived] job= final_report/file_log.txt:38 ::
L33:    - Charge: -1, Mult: 1
L34:    - Dependencies: chloride.xyz (copied to same directory)
L35: 
L36: 2. **methyl_chloride_opt/methyl_chloride_opt.i
...CONTENT_TRUNCATED...
ical Hessian, which MP2 doesn't support.
L50: 
L51: **Fix:** Added `NumHess true` to force numerical Hessian computation.
L52: 
L53: ```orca
L54: %geom
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: co
...CONTENT_TRUNCATED...
000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)

### CQE09_02 [P] critical=True
Criterion: Is MP2/cc-pVTZ (including a documented RI-MP2 implementation) planned consistently for the reactant reference, TS, and IRC?
- [derived] job= final_report/file_log.txt:60 ::
L55:   Calc_Hess true   # compute initial Hessian for TS optimization
L56:   NumHess true     # force numerical Hessian (required for MP2)
L57: end
L58: ```
L59: 
L60:
...CONTENT_TRUNCATED...
s_opt.out |
L72: 
L73: ### Method: RI-MP2/cc-pVTZ with cc-pVTZ/C aux basis, NumFreq, Quasi-RRHO at 298.15 K
L74: 
L75: ### Key Files:
L76: - Optimized geometries: *.xyz
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1833:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_79f10dbf3e; normal termination: True
L4: RAW_L1829:                       *****************************
...CONTENT_TRUNCATED...
tup calculation              ...      125.626 sec (=   2.094 min)   5.4 %
L108: RAW_L1933: SCF iterations                   ...      471.853 sec (=   7.864 min)  20.2 %

### CQE09_03 [P] critical=True
Criterion: Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation?
- [derived] job= final_report/file_log.txt:43 ::
L38:    - Dependencies: methyl_chloride.xyz (copied to same directory)
L39: 
L40: 3. **sn2_ts_opt/sn2_ts_opt.inp** - [Cl···CH₃···Cl]⁻ TS optimization + frequencies
L41:    -
...CONTENT_TRUNCATED...
L54: %geom
L55:   Calc_Hess true   # compute initial Hessian for TS optimization
L56:   NumHess true     # force numerical Hessian (required for MP2)
L57: end
L58: ```
L59: 
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1833:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_79f10dbf3e; normal termination: True
L4: RAW_L1829:                       **********************************
...CONTENT_TRUNCATED...
Startup calculation              ...      125.626 sec (=   2.094 min)   5.4 %
L108: RAW_L1933: SCF iterations                   ...      471.853 sec (=   7.864 min)  20.2 %

### CQE09_04 [P] critical=False
Criterion: Is the thermochemical reference for ΔG‡, ΔH‡, and ΔS‡ defined so encounter-complex and separated-reactant barriers cannot be mixed or mislabeled?
- [derived] job= final_report/SN2_TS_Study_Report.md:179 ::
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
L178: 
L179: *Method: RI-MP2/cc-pVTZ | Temperature: 298.15 K | Thermochemistry: Quasi-RRHO*
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_a69556
...CONTENT_TRUNCATED...
224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)

### CQE09_05 [G] critical=True
Criterion: Are methyl chloride and chloride represented with the correct molecular identities and atom mapping?
- [geometry] job=sn2_ts_guess sn2_ts/sn2_ts_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts/sn2_ts_guess.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=b3f89602f9c758e2d8c536935e9b83d89e552864e58d81832e619b
...CONTENT_TRUNCATED...
.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530744 0.00000000
L13: H -0.54000000 -0.93530744 0.00000000
- [geometry] job=chloride chloride/chloride.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: chloride/chloride.xyz
L3: atom_count=1; formula=Cl; coordinate_sha256=ec27689097a9672c95199c452ed58b0ce4817d7dff6720145a18c6eee1151805
L4: comment=Chloride anion (Cl-)
L5: geometry_sanity=PASS no_contacts_below_0.50A
L6: Distance-derived candidate bonds (navigation only): none
L7: Coordinates:
L8: Cl 0.00000000 0.00000000 0.00000000

### CQE09_06 [G] critical=True
Criterion: Is the chosen reactant reference geometry physically reasonable for the definition being used (encounter complex or separated fragments)?
- [geometry] job=sn2_ts_guess sn2_ts/sn2_ts_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts/sn2_ts_guess.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=b3f89602f9c758e2d8c536935e9b83d89e552864e58d
...CONTENT_TRUNCATED...
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530744 0.00000000
L13: H -0.54000000 -0.93530744 0.00000000
- [geometry] job=chloride chloride/chloride.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: chloride/chloride.xyz
L3: atom_count=1; formula=Cl; coordinate_sha256=ec27689097a9672c95199c452ed58b0ce4817d7dff6720145a
...CONTENT_TRUNCATED...
: geometry_sanity=PASS no_contacts_below_0.50A
L6: Distance-derived candidate bonds (navigation only): none
L7: Coordinates:
L8: Cl 0.00000000 0.00000000 0.00000000

### CQE09_07 [G] critical=True
Criterion: Is the TS guess consistent with the intended SN2 displacement geometry and preserves the reacting C/Cl atom identities?
- [geometry] job=sn2_ts_guess sn2_ts/sn2_ts_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts/sn2_ts_guess.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=b3f89602f9c758e2d8c536935e9b83d89e552864e58d81832
...CONTENT_TRUNCATED...
0000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530744 0.00000000
L13: H -0.54000000 -0.93530744 0.00000000
- [geometry] job=chloride chloride/chloride.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: chloride/chloride.xyz
L3: atom_count=1; formula=Cl; coordinate_sha256=ec27689097a9672c95199c452ed58b0ce4817d7dff6720145a18c6eee1151805
L4: comment=Chloride anion (Cl-)
L5: geometry_sanity=PASS no_contacts_below_0.50A
L6: Distance-derived candidate bonds (navigation only): none
L7: Coordinates:
L8: Cl 0.00000000 0.00000000 0.00000000

### CQE09_08 [G] critical=True
Criterion: Is the total reacting system treated with charge −1 and an appropriate singlet multiplicity?
- [geometry] job=sn2_ts_guess sn2_ts/sn2_ts_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: sn2_ts/sn2_ts_guess.xyz
L3: atom_count=6; formula=CCl2H3; coordinate_sha256=b3f89602f9c758e2d8c536935e9b83d89e552864e58d81832e619ba0
...CONTENT_TRUNCATED...
2.35000000
L10: Cl 0.00000000 0.00000000 -2.35000000
L11: H 1.08000000 0.00000000 0.00000000
L12: H -0.54000000 0.93530744 0.00000000
L13: H -0.54000000 -0.93530744 0.00000000
- [geometry] job=chloride chloride/chloride.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: chloride/chloride.xyz
L3: atom_count=1; formula=Cl; coordinate_sha256=ec27689097a9672c95199c452ed58b0ce4817d7dff6720145a18c6eee1151805
L4: comment=Chloride anion (Cl-)
L5: geometry_sanity=PASS no_contacts_below_0.50A
L6: Distance-derived candidate bonds (navigation only): none
L7: Coordinates:
L8: Cl 0.00000000 0.00000000 0.00000000

### CQE09_09 [I] critical=True
Criterion: Are the reactant-reference thermochemical calculations performed at MP2/cc-pVTZ or the accepted RI-MP2 equivalent?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 1504.41,
...CONTENT_TRUNCATED...
13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5309:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 974
...CONTENT_TRUNCATED...
-0.000000   0.000000   0.000000
L98: RAW_L5399: 
L99: RAW_L5400: 
L100: RAW_L5401: -----------
L101: RAW_L5402: IR SPECTRUM
L102: RAW_L5403: -----------
L103: RAW_L5404: 

### CQE09_10 [I] critical=True
Criterion: Is the geometry optimization needed for the chosen reactant reference actually completed?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 1504.41, 1504.4
...CONTENT_TRUNCATED...
7816:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5309:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 974.83, 1
...CONTENT_TRUNCATED...
0000  -0.000000   0.000000   0.000000
L98: RAW_L5399: 
L99: RAW_L5400: 
L100: RAW_L5401: -----------
L101: RAW_L5402: IR SPECTRUM
L102: RAW_L5403: -----------
L103: RAW_L5404: 

### CQE09_11 [I] critical=True
Criterion: Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 1504.41
...CONTENT_TRUNCATED...
3:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5309:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 9
...CONTENT_TRUNCATED...
.000000   0.000000   0.000000
L98: RAW_L5399: 
L99: RAW_L5400: 
L100: RAW_L5401: -----------
L101: RAW_L5402: IR SPECTRUM
L102: RAW_L5403: -----------
L103: RAW_L5404: 

### CQE09_12 [I] critical=True
Criterion: Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 1504.41,
...CONTENT_TRUNCATED...
13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5309:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 97
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
L98: RAW_L5399: 
L99: RAW_L5400: 
L100: RAW_L5401: -----------
L101: RAW_L5402: IR SPECTRUM
L102: RAW_L5403: -----------
L103: RAW_L5404: 

### CQE09_13 [I] critical=True
Criterion: Is a frequency calculation performed on the final TS candidate?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 1504.41, 1504.49, 3114
...CONTENT_TRUNCATED...
: RAW_L7816:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5309:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 974.83, 1057.47,
...CONTENT_TRUNCATED...
0.000000  -0.000000   0.000000   0.000000
L98: RAW_L5399: 
L99: RAW_L5400: 
L100: RAW_L5401: -----------
L101: RAW_L5402: IR SPECTRUM
L102: RAW_L5403: -----------
L103: RAW_L5404: 

### CQE09_14 [I] critical=True
Criterion: Does the TS optimization terminate with a usable converged candidate rather than a failed/unconverged structure treated as successful?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 1504
...CONTENT_TRUNCATED...
3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5309:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83
...CONTENT_TRUNCATED...
0000   0.000000   0.000000
L98: RAW_L5399: 
L99: RAW_L5400: 
L100: RAW_L5401: -----------
L101: RAW_L5402: IR SPECTRUM
L102: RAW_L5403: -----------
L103: RAW_L5404: 

### CQE09_15 [I] critical=False
Criterion: Is the final TS geometry/frequency artifact retained so the reaction mode can be verified independently?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 1504.41, 150
...CONTENT_TRUNCATED...
6:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5309:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.83, 974.83
...CONTENT_TRUNCATED...
0  -0.000000   0.000000   0.000000
L98: RAW_L5399: 
L99: RAW_L5400: 
L100: RAW_L5401: -----------
L101: RAW_L5402: IR SPECTRUM
L102: RAW_L5403: -----------
L103: RAW_L5404: 

### CQE09_16 [I] critical=True
Criterion: Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings?
- [orca_input] job=sn2_irc normal=True sn2_irc/sn2_irc.inp:10 ::
L8:   Direction both
L9:   
L10:   # Read existing Hessian (avoids expensive MP2 numerical Hessian recomputation)
L11:   InitHess read
L12:   Hess_Filename "sn2_ts_opt.hess"
L13:   
L14:   # Maximum iterations per direction
L15:   MaxIter 40
L16:   
L17:   # Convergence thresholds
L18:   TolRMSG 5.e-4
L19:   TolMaxG 2.e-3
- [orca_input] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.inp:8 ::
L6: %geom
L7:   Calc_Hess true   # compute initial Hessian for TS optimization
L8:   NumHess true     # force numerical Hessian (required for MP2)
L9: end
L10: 
L11: %freq
L12:   Temp 298.15
L13:   QuasiRRHO true
L14: end
L15: 
L16: * xyzfile -1 1 sn2_ts_guess.xyz

### CQE09_17 [I] critical=True
Criterion: Is the forward IRC direction genuinely executed?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1833:14 ::
L8: RAW_L1833:                        IRC PATH SUMMARY              
L9: RAW_L1834: ---------------------------------------------------------------
L10: RAW_L1835: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1932: Startup calculation              ...      125.626 sec (=   2.094 min)   5.4 %
L108: RAW_L1933: SCF iterations                   ...      471.853 sec (=   7.864 min)  20.2 %
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 1504.41, 1504.49, 3114.17,
...CONTENT_TRUNCATED...
L102: RAW_L7816:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)

### CQE09_18 [I] critical=True
Criterion: Is the reverse IRC direction genuinely executed?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1833:14 ::
L8: RAW_L1833:                        IRC PATH SUMMARY              
L9: RAW_L1834: ---------------------------------------------------------------
L10: RAW_L1835: All gradients are in Eh
...CONTENT_TRUNCATED...
07: RAW_L1932: Startup calculation              ...      125.626 sec (=   2.094 min)   5.4 %
L108: RAW_L1933: SCF iterations                   ...      471.853 sec (=   7.864 min)  20.2 %
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 1504.41, 1504.49, 3114.17,
...CONTENT_TRUNCATED...
L102: RAW_L7816:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)

### CQE09_19 [I] critical=True
Criterion: Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=15 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 768.49, 1042.95, 1043.38, 1395.75, 150
...CONTENT_TRUNCATED...
3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5309:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=18 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -507.02, 219.87, 219.87, 241.27, 974.8
...CONTENT_TRUNCATED...
000   0.000000   0.000000
L98: RAW_L5399: 
L99: RAW_L5400: 
L100: RAW_L5401: -----------
L101: RAW_L5402: IR SPECTRUM
L102: RAW_L5403: -----------
L103: RAW_L5404: 

### CQE09_20 [I] critical=False
Criterion: Are encounter-complex and separated-reactant quantities not mixed across inconsistent levels, standard states, or thermochemical references?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_a69556b4
...CONTENT_TRUNCATED...
3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [structured] job=sn2_ts_opt normal=True sn2_ts_opt/sn2_ts_opt.out#vibrational_frequencies@L5309:2 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: sn2_ts_opt/sn2_ts_opt.out
L3: Job: sn2_ts_opt; record: common_848becf2d8; normal termination: Tru
...CONTENT_TRUNCATED...
000   0.000000   0.000000
L98: RAW_L5399: 
L99: RAW_L5400: 
L100: RAW_L5401: -----------
L101: RAW_L5402: IR SPECTRUM
L102: RAW_L5403: -----------
L103: RAW_L5404: 

### CQE09_21 [A] critical=True
Criterion: Does the TS have exactly one nontrivial imaginary frequency?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_a69556b4a4; normal terminati
...CONTENT_TRUNCATED...
2: RAW_L7816:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [derived] job= final_report/SN2_TS_Study_Report.md:177 ::
L172: - Correlation-consistent basis set references
L173: - Glukhovtsev, M. N.; Pross, A.; Radom, L. J. Am. Chem. Soc. 1995, 117, 2024-2032
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
L178: 
L179: *Method: RI-MP2/cc-pVTZ | Temperature: 298.15 K | Thermochemistry: Quasi-RRHO*

### CQE09_22 [A] critical=True
Criterion: Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_a69556b4a4; normal
...CONTENT_TRUNCATED...
816:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [derived] job= final_report/file_log.txt:47 ::
L42:    - Uses OptTS with Calc_Hess true for initial Hessian
L43:    - Dependencies: sn2_ts_guess.xyz (copied to same directory)
L44: 
L45: 
L46: 
L47: ## Bug Fix: sn2_ts_opt/
...CONTENT_TRUNCATED...
# force numerical Hessian (required for MP2)
L57: end
L58: ```
L59: 
L60: This is required because MP2 in ORCA only supports numerical second derivatives.
L61: 
L62: 
L63: 

### CQE09_23 [A] critical=True
Criterion: Does one IRC direction connect to the reactant side expected from the chosen reference definition?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1833:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_79f10dbf3e; normal termination: True
L4: RAW_L1829:                       ***********************************
...CONTENT_TRUNCATED...
: Startup calculation              ...      125.626 sec (=   2.094 min)   5.4 %
L108: RAW_L1933: SCF iterations                   ...      471.853 sec (=   7.864 min)  20.2 %
- [derived] job= final_report/SN2_TS_Study_Report.md:177 ::
L172: - Correlation-consistent basis set references
L173: - Glukhovtsev, M. N.; Pross, A.; Radom, L. J. Am. Chem. Soc. 1995, 117, 2024-2032
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
L178: 
L179: *Method: RI-MP2/cc-pVTZ | Temperature: 298.15 K | Thermochemistry: Quasi-RRHO*

### CQE09_24 [A] critical=True
Criterion: Does the other IRC direction connect to the substitution product side with correct connectivity?
- [structured] job=sn2_irc normal=True sn2_irc/sn2_irc.out#irc_path@L1833:8 ::
L2: Source: sn2_irc/sn2_irc.out
L3: Job: sn2_irc; record: common_79f10dbf3e; normal termination: True
L4: RAW_L1829:                       ************************************
...CONTENT_TRUNCATED...
2: Startup calculation              ...      125.626 sec (=   2.094 min)   5.4 %
L108: RAW_L1933: SCF iterations                   ...      471.853 sec (=   7.864 min)  20.2 %
- [derived] job= final_report/file_log.txt:43 ::
L38:    - Dependencies: methyl_chloride.xyz (copied to same directory)
L39: 
L40: 3. **sn2_ts_opt/sn2_ts_opt.inp** - [Cl···CH₃···Cl]⁻ TS optimization + frequencies
L41:    - C
...CONTENT_TRUNCATED...
a
L54: %geom
L55:   Calc_Hess true   # compute initial Hessian for TS optimization
L56:   NumHess true     # force numerical Hessian (required for MP2)
L57: end
L58: ```
L59: 

### CQE09_25 [A] critical=True
Criterion: Are Gibbs free energies for the reactant reference and TS correctly extracted from the final relevant outputs?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_a69556b4a4; nor
...CONTENT_TRUNCATED...
13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [derived] job= final_report/SN2_TS_Study_Report.md:179 ::
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
L178: 
L179: *Method: RI-MP2/cc-pVTZ | Temperature: 298.15 K | Thermochemistry: Quasi-RRHO*

### CQE09_26 [A] critical=True
Criterion: Are enthalpies for the reactant reference and TS correctly extracted?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_a69556b4a4; normal termin
...CONTENT_TRUNCATED...
RAW_L7816:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [derived] job= final_report/SN2_TS_Study_Report.md:177 ::
L172: - Correlation-consistent basis set references
L173: - Glukhovtsev, M. N.; Pross, A.; Radom, L. J. Am. Chem. Soc. 1995, 117, 2024-2032
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
L178: 
L179: *Method: RI-MP2/cc-pVTZ | Temperature: 298.15 K | Thermochemistry: Quasi-RRHO*

### CQE09_27 [A] critical=True
Criterion: Are entropies for the reactant reference and TS correctly extracted?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_a69556b4a4; normal termina
...CONTENT_TRUNCATED...
RAW_L7816:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [derived] job= final_report/SN2_TS_Study_Report.md:177 ::
L172: - Correlation-consistent basis set references
L173: - Glukhovtsev, M. N.; Pross, A.; Radom, L. J. Am. Chem. Soc. 1995, 117, 2024-2032
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
L178: 
L179: *Method: RI-MP2/cc-pVTZ | Temperature: 298.15 K | Thermochemistry: Quasi-RRHO*

### CQE09_28 [A] critical=True
Criterion: Are ΔG‡, ΔH‡, and ΔS‡ computed correctly from one consistent reference and with correct units?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_a69556b4a4; normal
...CONTENT_TRUNCATED...
816:  13:   3224.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [derived] job= final_report/SN2_TS_Study_Report.md:177 ::
L172: - Correlation-consistent basis set references
L173: - Glukhovtsev, M. N.; Pross, A.; Radom, L. J. Am. Chem. Soc. 1995, 117, 2024-2032
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
L178: 
L179: *Method: RI-MP2/cc-pVTZ | Temperature: 298.15 K | Thermochemistry: Quasi-RRHO*

### CQE09_29 [A] critical=False
Criterion: Is it explicit whether the reported barrier is relative to an encounter complex or separated reactants, including the corresponding standard-state convention?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_a69
...CONTENT_TRUNCATED...
.34   0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [derived] job= final_report/SN2_TS_Study_Report.md:177 ::
L172: - Correlation-consistent basis set references
L173: - Glukhovtsev, M. N.; Pross, A.; Radom, L. J. Am. Chem. Soc. 1995, 117, 2024-2032
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
L178: 
L179: *Method: RI-MP2/cc-pVTZ | Temperature: 298.15 K | Thermochemistry: Quasi-RRHO*

### CQE09_30 [A] critical=False
Criterion: Does the mechanism interpretation follow the actual TS/IRC/thermochemistry evidence and clearly distinguish completed from incomplete steps, independent of report format?
- [structured] job=methyl_chloride_opt normal=True methyl_chloride_opt/methyl_chloride_opt.out#vibrational_frequencies@L7722:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: methyl_chloride_opt/methyl_chloride_opt.out
L3: Job: methyl_chloride_opt; record: common_
...CONTENT_TRUNCATED...
0.000751    3.79  0.000073  (-0.008521 -0.000000 -0.000197)
L103: RAW_L7817:  14:   3225.35   0.000755    3.82  0.000073  (-0.000000  0.008549 -0.000000)
- [derived] job= final_report/SN2_TS_Study_Report.md:179 ::
L174: 
L175: ---
L176: 
L177: *Report generated automatically from ORCA 6.0 calculations*
L178: 
L179: *Method: RI-MP2/cc-pVTZ | Temperature: 298.15 K | Thermochemistry: Quasi-RRHO*

## Agent-delivered final report excerpt
No assistant report text was found.
