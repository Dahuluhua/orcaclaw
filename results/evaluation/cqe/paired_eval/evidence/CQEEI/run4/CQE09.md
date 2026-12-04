---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE09", "run_id": "4", "display_digest": "b058c104dc88baafc7e050afc0ad73d6d888b4e8fde6de9541eb0d8db711c5ad", "source_bundle_digest": "1f5018b673292c33b61e5ecfcad06c5a75da443932fd094f6bc8e92a17a57243", "source_index_digest": "89257e469537695ee09f5297ea1da071061d85c33d0a4ce29a37fd7db7fba960"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 4
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Reaction_Mechanisms_iter4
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

## Scientific evidence sections

### E001 — Chloride methyl chloride reactant reference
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

### E002 — MP2 cc-pVTZ SN2 reaction-path method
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

### E003 — SN2 transition-state and IRC workflow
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

### E004 — Activation thermochemistry reference-state convention framework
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

### E005 — Methyl chloride and chloride identities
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

### E006 — Encounter-complex and separated-reactant geometry definitions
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

### E007 — SN2 displacement transition-state geometry model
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

### E008 — Anionic singlet reacting-system electronic state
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

### E009 — Reactant MP2 thermochemical calculation records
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

### E010 — Reactant-reference geometry optimization calculation record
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

### E011 — Reactant-reference vibrational thermochemistry calculation record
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

### E012 — MP2 transition-state optimization calculation record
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

### E013 — Transition-state frequency calculation analysis record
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

### E014 — SN2 transition-state candidate geometry record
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

### E015 — Transition-state geometry and frequency artifact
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

### E016 — MP2 IRC initialization from transition state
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

### E017 — Forward IRC trajectory calculation record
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

### E018 — Reverse IRC trajectory calculation record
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

### E019 — Calculation-branch completion and output records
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

### E020 — Consistent reactant reference thermochemical quantities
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

### E021 — SN2 imaginary frequency count diagnostic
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

### E022 — SN2 chloride-substitution normal-mode displacement pattern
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

### E023 — IRC reactant-side endpoint connectivity record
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

### E024 — IRC substitution-product endpoint connectivity record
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

### E025 — Reactant and transition-state Gibbs energies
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

### E026 — Reactant and transition-state enthalpy extraction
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

### E027 — Reactant and transition-state entropy extraction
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

### E028 — SN2 activation thermochemistry difference calculation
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

### E029 — Encounter-complex versus separated-reactant barrier definition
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

### E030 — SN2 mechanism and thermochemistry synthesis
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
