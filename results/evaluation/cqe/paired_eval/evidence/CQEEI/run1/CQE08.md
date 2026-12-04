---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE08", "run_id": "1", "display_digest": "58f7fe638bd8d7783a39c44d244eddbed4e4e47ef05205ecd662d19c7a1397ca", "source_bundle_digest": "f687ec710f2568adb5e39fc02b6a3b1ae49e672805f8513628cf4721b2178d27", "source_index_digest": "bf243e194c02162361a8598da414271abbae1c91e7ca240a4eb72be3a79b80a0"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE08
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formic-acid dimer double proton transfer
Physical run: 1
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Transition_State_Methods_iter1
Indexed calculations=5; normal terminations=5; logical jobs=5; scientific artifacts=77
Artifact extensions: .engrad=4, .gbw=16, .hess=5, .inp=5, .md=1, .opt=3, .out=10, .sh=2, .txt=7, .xyz=24

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
FAD_IRC | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP IRC ; ! TightSCF | 0/1 | -379.305833044397// | ;0 | DIPOLE;IRC;MOLECULAR_DYNAMICS;POPULATIONS |
FAD_NEB | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP NEB-CI ; ! TightSCF | 0/1 | // | ;0 | MOLECULAR_DYNAMICS;NEB |
FAD_OPTTS | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP OptTS TightOpt Freq ; ! TightSCF | 0/1 | -379.305833053928/-379.23436911/-379.26999909 | -1090.7;1 | DIPOLE;NEB;POPULATIONS;THERMOCHEMISTRY |
FAD_product_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP ; ! TightSCF TightOpt ; ! Opt Freq | 0/1 | -379.313049079337/-379.23491377/-379.27242337 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
FAD_reactant_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP ; ! TightSCF TightOpt ; ! Opt Freq | 0/1 | -379.313064856491/-379.23491774/-379.27237957 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- FAD_IRC/FAD_IRC_IRC_B.xyz | bytes=813
- FAD_IRC/FAD_IRC_IRC_B_trj.xyz | bytes=13325
- FAD_IRC/FAD_IRC_IRC_F.xyz | bytes=813
- FAD_IRC/FAD_IRC_IRC_F_trj.xyz | bytes=13325
- FAD_IRC/FAD_IRC_IRC_Full_trj.xyz | bytes=27336
- FAD_IRC/TS.hess | bytes=44914
- FAD_IRC/TS.xyz | bytes=809
- FAD_NEB/FAD_NEB_initial_path_trj.xyz | bytes=5390
- FAD_NEB/FAD_NEB_MEP_ALL_trj.xyz | bytes=90950
- FAD_NEB/FAD_NEB_MEP_trj.xyz | bytes=5310
- FAD_NEB/FAD_NEB_NEB
...CONTENT_TRUNCATED...
product.xyz | bytes=537
- FAD_reactant_opt/FAD_reactant_opt.hess | bytes=44913
- FAD_reactant_opt/FAD_reactant_opt.xyz | bytes=816
- FAD_reactant_opt/FAD_reactant_opt_trj.xyz | bytes=12328
- FAD_reactant_opt/formic_acid_dimer_reactant.xyz | bytes=526
- initial_structures/formic_acid_dimer_initial.xyz | bytes=494
- initial_structures/formic_acid_dimer_product.xyz | bytes=537
- initial_structures/formic_acid_dimer_reactant.xyz | bytes=526
- report/FAD_DPT_Report.md | bytes=2579

## Scientific evidence sections

### E001 — Formic acid dimer transition-state workflow
- [derived] job= report/file_log.txt:114 ::
L109: 
L110: 
L111: 
L112: ## FAD IRC Calculation Complete
L113: 
L114: **Job**: FAD_IRC | **Status**: ✅ Converged (both directions)
L115: 
L116: **Method**: PBE0-D
...CONTENT_TRUNCATED...
)
L127: 
L128: **Key Output Files**:
L129: - Full IRC path: `FAD_IRC/FAD_IRC_IRC_Full_trj.xyz` (51 structures)
L130: - Forward endpoint: `FAD_IRC/FAD_IRC_IRC_F.xyz`
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#neb_path@L203:30 ::
L24: RAW_L219: ================================================================================
L25: RAW_L220: 
L26: RAW_L221:                        **************
...CONTENT_TRUNCATED...
87: RAW_L282:      22. L(O   0,H   6,O   5,C   4, 1) 181.9066         0.000000   
L88: RAW_L283:      23. L(O   2,H   8,O   3,C   1, 2) 179.9999         0.000000   

### E002 — Bidirectional IRC pathway connectivity validation
- [derived] job= report/file_log.txt:118 ::
L116: **Method**: PBE0-D3(BJ)/def2-TZVP, IRC both directions
L117: 
L118: **IRC Path Summary**:
L119: | Direction | Steps | Energy (Eh) | ΔE from TS (kcal/mol) |
L120: |-----------|-
...CONTENT_TRUNCATED...
Full IRC path: `FAD_IRC/FAD_IRC_IRC_Full_trj.xyz` (51 structures)
L130: - Forward endpoint: `FAD_IRC/FAD_IRC_IRC_F.xyz`
L131: - Backward endpoint: `FAD_IRC/FAD_IRC_IRC_B.xyz`
L132: 
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1447:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_878a41bb05; normal termination: True
L4: RAW_L1443:                       ***
...CONTENT_TRUNCATED...
3. Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L107: RAW_L1546:      An improved chain of spheres for exchange algorithm
L108: RAW_L1547:      J. Chem. Phys., 2021 155 104109

### E003 — PBE0-D3(BJ) def2-TZVP reaction-path method consistency
- [derived] job= report/file_log.txt:118 ::
L116: **Method**: PBE0-D3(BJ)/def2-TZVP, IRC both directions
L117: 
L118: **IRC Path Summary**:
L119: | Direction | Steps | Energy (Eh) | ΔE from TS (kcal/mol) |
L120: |---------
...CONTENT_TRUNCATED...
l IRC path: `FAD_IRC/FAD_IRC_IRC_Full_trj.xyz` (51 structures)
L130: - Forward endpoint: `FAD_IRC/FAD_IRC_IRC_F.xyz`
L131: - Backward endpoint: `FAD_IRC/FAD_IRC_IRC_B.xyz`
L132: 
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1447:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_878a41bb05; normal termination: True
L4: RAW_L1443:
...CONTENT_TRUNCATED...
Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L107: RAW_L1546:      An improved chain of spheres for exchange algorithm
L108: RAW_L1547:      J. Chem. Phys., 2021 155 104109

### E004 — Activation free energy enthalpy entropy framework
- [derived] job= report/file_log.txt:114 ::
L109: 
L110: 
L111: 
L112: ## FAD IRC Calculation Complete
L113: 
L114: **Job**: FAD_IRC | **Status**: ✅ Converged (both directions)
L115: 
L116: **Method**: PBE0-D3(BJ)
...CONTENT_TRUNCATED...
o ZPE)
L127: 
L128: **Key Output Files**:
L129: - Full IRC path: `FAD_IRC/FAD_IRC_IRC_Full_trj.xyz` (51 structures)
L130: - Forward endpoint: `FAD_IRC/FAD_IRC_IRC_F.xyz`
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_OPTTS/FAD_OPTTS.out
L3: Job: FAD_OPTTS; record: common_08c60c6316; normal termination: True
L4: Ma
...CONTENT_TRUNCATED...
17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397

### E005 — Formic-acid dimer reactant configuration for double transfer
- [geometry] job=TS_guess FAD_OPTTS/TS_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_OPTTS/TS_guess.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=39c5d5716938c3612a008cefcb2b6ebf05884018f834244dd2377
...CONTENT_TRUNCATED...
00000044
L14: H -0.14250333 -1.09211445 0.00000033
L15: H -2.83679549 0.37088318 -0.00000014
L16: H 0.14250284 1.09211366 0.00000036
L17: H 2.83679625 -0.37088247 0.00000005
- [geometry] job=TS FAD_IRC/TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_IRC/TS.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=25554b65082bcd1bc78f681ba830d2c8dd3c5d1214950b54a1583504954eb
...CONTENT_TRUNCATED...
0000321
L14: H -0.14208461 -1.09087047 -0.00000384
L15: H -2.83800966 0.37159932 0.00000555
L16: H 0.14208520 1.09087127 -0.00000465
L17: H 2.83800973 -0.37159976 0.00000545

### E006 — Fully transferred formic-acid dimer product configuration
- [geometry] job=TS_guess FAD_OPTTS/TS_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_OPTTS/TS_guess.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=39c5d5716938c3612a008cefcb2b6ebf05884018f834244dd23773bd
...CONTENT_TRUNCATED...
0.00000044
L14: H -0.14250333 -1.09211445 0.00000033
L15: H -2.83679549 0.37088318 -0.00000014
L16: H 0.14250284 1.09211366 0.00000036
L17: H 2.83679625 -0.37088247 0.00000005
- [geometry] job=TS FAD_IRC/TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_IRC/TS.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=25554b65082bcd1bc78f681ba830d2c8dd3c5d1214950b54a1583504954ebf9c
...CONTENT_TRUNCATED...
0.00000321
L14: H -0.14208461 -1.09087047 -0.00000384
L15: H -2.83800966 0.37159932 0.00000555
L16: H 0.14208520 1.09087127 -0.00000465
L17: H 2.83800973 -0.37159976 0.00000545

### E007 — Endpoint atom mapping for NEB
- [geometry] job=TS_guess FAD_OPTTS/TS_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_OPTTS/TS_guess.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=39c5d5716938c3612a008cefcb2b6ebf05884018f834244
...CONTENT_TRUNCATED...
44
L14: H -0.14250333 -1.09211445 0.00000033
L15: H -2.83679549 0.37088318 -0.00000014
L16: H 0.14250284 1.09211366 0.00000036
L17: H 2.83679625 -0.37088247 0.00000005
- [geometry] job=TS FAD_IRC/TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_IRC/TS.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=25554b65082bcd1bc78f681ba830d2c8dd3c5d1214950b54a158350
...CONTENT_TRUNCATED...
1
L14: H -0.14208461 -1.09087047 -0.00000384
L15: H -2.83800966 0.37159932 0.00000555
L16: H 0.14208520 1.09087127 -0.00000465
L17: H 2.83800973 -0.37159976 0.00000545

### E008 — Endpoint charge spin and geometry
- [geometry] job=TS_guess FAD_OPTTS/TS_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_OPTTS/TS_guess.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=39c5d5716938c3612a008cefcb2b6ebf05884018f834244dd237
...CONTENT_TRUNCATED...
0000044
L14: H -0.14250333 -1.09211445 0.00000033
L15: H -2.83679549 0.37088318 -0.00000014
L16: H 0.14250284 1.09211366 0.00000036
L17: H 2.83679625 -0.37088247 0.00000005
- [geometry] job=TS FAD_IRC/TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_IRC/TS.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=25554b65082bcd1bc78f681ba830d2c8dd3c5d1214950b54a1583504954e
...CONTENT_TRUNCATED...
000321
L14: H -0.14208461 -1.09087047 -0.00000384
L15: H -2.83800966 0.37159932 0.00000555
L16: H 0.14208520 1.09087127 -0.00000465
L17: H 2.83800973 -0.37159976 0.00000545

### E009 — Reactant PBE0-D3(BJ) geometry optimization record
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.70, 86.99, 232.46, 232.97, 309.17, 517.75, 585.84,
...CONTENT_TRUNCATED...
RAW_L3985:      17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L16238:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 72.18, 177.01, 188.54, 221.82, 271.02, 303.92, 700.92, 74
...CONTENT_TRUNCATED...
W_L16332:      17       0.437720  -0.000049  -0.093236  -0.000007   0.112930   0.000009
L103: RAW_L16333:      18      -0.000003  -0.378018   0.000051  -0.233790   0.000011  -0.272619

### E010 — Product PBE0-D3(BJ) geometry optimization record
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.70, 86.99, 232.46, 232.97, 309.17, 517.75, 585.
...CONTENT_TRUNCATED...
L3985:      17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L16238:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 72.18, 177.01, 188.54, 221.82, 271.02, 303.92, 700.92
...CONTENT_TRUNCATED...
6332:      17       0.437720  -0.000049  -0.093236  -0.000007   0.112930   0.000009
L103: RAW_L16333:      18      -0.000003  -0.378018   0.000051  -0.233790   0.000011  -0.272619

### E011 — Reactant vibrational thermochemistry and frequency record
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.70, 86.99, 232.46, 232.97, 309.17,
...CONTENT_TRUNCATED...
17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L16238:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 72.18, 177.01, 188.54, 221.82, 271.02, 30
...CONTENT_TRUNCATED...
7       0.437720  -0.000049  -0.093236  -0.000007   0.112930   0.000009
L103: RAW_L16333:      18      -0.000003  -0.378018   0.000051  -0.233790   0.000011  -0.272619

### E012 — NEB double-proton-transfer path calculation method
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#neb_path@L203:43 ::
L37: RAW_L232: Energy Change            TolE     ....  1.0000e-06 Eh
L38: RAW_L233: Max. Gradient            TolMAXG  ....  1.0000e-04 Eh/bohr
L39: RAW_L234: RMS Gradient
...CONTENT_TRUNCATED...
0.000000   
L87: RAW_L282:      22. L(O   0,H   6,O   5,C   4, 1) 181.9066         0.000000   
L88: RAW_L283:      23. L(O   2,H   8,O   3,C   1, 2) 179.9999         0.000000   
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L470:15 ::
L9: RAW_L471: Energy                                    ....  -379.30583137 Eh
L10: RAW_L472: Max. abs. force                           ....  2.4804e-04 Eh/Bohr
L11: RAW_L473: 
L12:
...CONTENT_TRUNCATED...
ill not count into any citation statistics
L87: RAW_L549: But we need these citations in order to attract the funding resources that allow us to do what we are doing
L88: RAW_L550: 

### E013 — NEB image count and convergence settings
- [orca_input] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.inp:6 ::
L4: # Purpose: Refine to true TS and verify single imaginary frequency
L5: 
L6: ! PBE0 D3BJ def2-TZVP OptTS TightOpt Freq
L7: ! TightSCF
L8: 
L9: %pal nprocs 8 end
L10: %maxcore 4000
L11: 
L12: %geom
L13:   Calc_Hess true
L14: end
L15: 
- [orca_input] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.inp:2 ::
L1: # Formic Acid Dimer - Product Geometry Optimization + Frequency
L2: # PBE0-D3(BJ)/def2-TZVP - TightOpt for NEB endpoint
L3: 
L4: ! PBE0 D3BJ def2-TZVP
L5: ! TightSCF TightOpt
L6: ! Opt Freq
L7: 
L8: %pal nprocs 8 end
L9: %maxcore 4000
L10: 
L11: * xyzfile 0 1 formic_acid_dimer_product.xyz

### E014 — NEB path and climbing-image artifacts
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#neb_path@L203:43 ::
L37: RAW_L232: Energy Change            TolE     ....  1.0000e-06 Eh
L38: RAW_L233: Max. Gradient            TolMAXG  ....  1.0000e-04 Eh/bohr
L39: RAW_L234: RMS Gradi
...CONTENT_TRUNCATED...
L87: RAW_L282:      22. L(O   0,H   6,O   5,C   4, 1) 181.9066         0.000000   
L88: RAW_L283:      23. L(O   2,H   8,O   3,C   1, 2) 179.9999         0.000000   
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L470:15 ::
L9: RAW_L471: Energy                                    ....  -379.30583137 Eh
L10: RAW_L472: Max. abs. force                           ....  2.4804e-04 Eh/Bohr
L11: R
...CONTENT_TRUNCATED...
into any citation statistics
L87: RAW_L549: But we need these citations in order to attract the funding resources that allow us to do what we are doing
L88: RAW_L550: 

### E015 — NEB highest-energy image transition-state guess
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#neb_path@L203:43 ::
L37: RAW_L232: Energy Change            TolE     ....  1.0000e-06 Eh
L38: RAW_L233: Max. Gradient            TolMAXG  ....  1.0000e-04 Eh/bohr
L39: RAW_L234: RMS Gradient
...CONTENT_TRUNCATED...
000000   
L87: RAW_L282:      22. L(O   0,H   6,O   5,C   4, 1) 181.9066         0.000000   
L88: RAW_L283:      23. L(O   2,H   8,O   3,C   1, 2) 179.9999         0.000000   
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L470:15 ::
L9: RAW_L471: Energy                                    ....  -379.30583137 Eh
L10: RAW_L472: Max. abs. force                           ....  2.4804e-04 Eh/Bohr
L11: RAW_L473:
...CONTENT_TRUNCATED...
t count into any citation statistics
L87: RAW_L549: But we need these citations in order to attract the funding resources that allow us to do what we are doing
L88: RAW_L550: 

### E016 — OptTS PBE0-D3(BJ) transition-state calculation record
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.70, 86.99, 232.46, 232.97, 309.17, 517.75, 585.84, 759.15
...CONTENT_TRUNCATED...
L102: RAW_L3985:      17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L16238:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 72.18, 177.01, 188.54, 221.82, 271.02, 303.92, 700.92, 740.08,
...CONTENT_TRUNCATED...
02: RAW_L16332:      17       0.437720  -0.000049  -0.093236  -0.000007   0.112930   0.000009
L103: RAW_L16333:      18      -0.000003  -0.378018   0.000051  -0.233790   0.000011  -0.272619

### E017 — Transition-state Hessian construction and update strategy
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.70, 86.99, 232.46, 232.97, 309.17,
...CONTENT_TRUNCATED...
17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L16238:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 72.18, 177.01, 188.54, 221.82, 271.02, 30
...CONTENT_TRUNCATED...
7       0.437720  -0.000049  -0.093236  -0.000007   0.112930   0.000009
L103: RAW_L16333:      18      -0.000003  -0.378018   0.000051  -0.233790   0.000011  -0.272619

### E018 — Optimized transition-state geometry candidate record
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1090.70, 86.99, 232.46, 232.97, 309.17, 517.75, 585.84, 7
...CONTENT_TRUNCATED...
RAW_L3985:      17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L16238:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 72.18, 177.01, 188.54, 221.82, 271.02, 303.92, 700.92, 740
...CONTENT_TRUNCATED...
AW_L16332:      17       0.437720  -0.000049  -0.093236  -0.000007   0.112930   0.000009
L103: RAW_L16333:      18      -0.000003  -0.378018   0.000051  -0.233790   0.000011  -0.272619

### E019 — Bidirectional IRC trajectory calculation setup
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1447:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_878a41bb05; normal termination: True
L4: RAW_L1443:
...CONTENT_TRUNCATED...
s,B.; de Souza,B.; Neese,F.; Izsák,R.
L107: RAW_L1546:      An improved chain of spheres for exchange algorithm
L108: RAW_L1547:      J. Chem. Phys., 2021 155 104109
- [structured] job=reactant/TS/IRC normal=True generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1:6 ::
L3: Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
L4: role | job |
...CONTENT_TRUNCATED...
L15: Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8555 cal/(mol*K)
L16: reactant_output_sha256=e40ff216a87db731; ts_output_sha256=08c60c6316e7ee3d

### E020 — IRC trajectory endpoint coverage records
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1447:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_878a41bb05; normal termination: True
L4: RAW_L1443:
...CONTENT_TRUNCATED...
Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L107: RAW_L1546:      An improved chain of spheres for exchange algorithm
L108: RAW_L1547:      J. Chem. Phys., 2021 155 104109
- [structured] job=reactant/TS/IRC normal=True generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1:6 ::
L3: Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
L4: role | job | normal | E_E
...CONTENT_TRUNCATED...
938 kcal/mol
L15: Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8555 cal/(mol*K)
L16: reactant_output_sha256=e40ff216a87db731; ts_output_sha256=08c60c6316e7ee3d

### E021 — Transition-state imaginary vibrational mode analysis
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:8 ::
L2: Source: FAD_OPTTS/FAD_OPTTS.out
L3: Job: FAD_OPTTS; record: common_08c60c6316; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_section_count
...CONTENT_TRUNCATED...
5:      17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [derived] job= report/file_log.txt:112 ::
L107: 
L108: **Ready for**: IRC calculation in both directions
L109: 
L110: 
L111: 
L112: ## FAD IRC Calculation Complete
L113: 
L114: **Job**: FAD_IRC | **Status**: ✅ Converg
...CONTENT_TRUNCATED...
n confirmed - both endpoints have identical energies (Δ < 0.001 kcal/mol)
L126: **Energy Barrier**: ΔE‡ ≈ 4.34 kcal/mol (electronic, no ZPE)
L127: 
L128: **Key Output Files**:

### E022 — Double-proton-transfer normal-mode displacement character analysis
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_OPTTS/FAD_OPTTS.out
L3: Job: FAD_OPTTS; record: common_08c60c6316; normal termination: True
L4:
...CONTENT_TRUNCATED...
17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [derived] job= report/file_log.txt:112 ::
L107: 
L108: **Ready for**: IRC calculation in both directions
L109: 
L110: 
L111: 
L112: ## FAD IRC Calculation Complete
L113: 
L114: **Job**: FAD_IRC | **Status**: ✅
...CONTENT_TRUNCATED...
med - both endpoints have identical energies (Δ < 0.001 kcal/mol)
L126: **Energy Barrier**: ΔE‡ ≈ 4.34 kcal/mol (electronic, no ZPE)
L127: 
L128: **Key Output Files**:

### E023 — IRC reactant-side endpoint connectivity record
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1447:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_878a41bb05; normal termination: True
L4: RAW_L1443:                       ***
...CONTENT_TRUNCATED...
3. Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L107: RAW_L1546:      An improved chain of spheres for exchange algorithm
L108: RAW_L1547:      J. Chem. Phys., 2021 155 104109
- [derived] job= report/file_log.txt:119 ::
L114: **Job**: FAD_IRC | **Status**: ✅ Converged (both directions)
L115: 
L116: **Method**: PBE0-D3(BJ)/def2-TZVP, IRC both directions
L117: 
L118: **IRC Path Summary**:
L119: | Dire
...CONTENT_TRUNCATED...
FAD_IRC_IRC_F.xyz`
L131: - Backward endpoint: `FAD_IRC/FAD_IRC_IRC_B.xyz`
L132: 
L133: **Complete Reaction Path Verified**: TS correctly connects equivalent R and P structures
L134: 

### E024 — IRC product-side endpoint connectivity record
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1447:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_878a41bb05; normal termination: True
L4: RAW_L1443:
...CONTENT_TRUNCATED...
lmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L107: RAW_L1546:      An improved chain of spheres for exchange algorithm
L108: RAW_L1547:      J. Chem. Phys., 2021 155 104109
- [derived] job= report/file_log.txt:119 ::
L114: **Job**: FAD_IRC | **Status**: ✅ Converged (both directions)
L115: 
L116: **Method**: PBE0-D3(BJ)/def2-TZVP, IRC both directions
L117: 
L118: **IRC Path Summary**:
L119:
...CONTENT_TRUNCATED...
_IRC_F.xyz`
L131: - Backward endpoint: `FAD_IRC/FAD_IRC_IRC_B.xyz`
L132: 
L133: **Complete Reaction Path Verified**: TS correctly connects equivalent R and P structures
L134: 

### E025 — IRC endpoint geometry and connectivity verification
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1447:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_878a41bb05; normal termination: True
L4: RAW_L1443:
...CONTENT_TRUNCATED...
ch-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L107: RAW_L1546:      An improved chain of spheres for exchange algorithm
L108: RAW_L1547:      J. Chem. Phys., 2021 155 104109
- [derived] job= report/file_log.txt:119 ::
L114: **Job**: FAD_IRC | **Status**: ✅ Converged (both directions)
L115: 
L116: **Method**: PBE0-D3(BJ)/def2-TZVP, IRC both directions
L117: 
L118: **IRC Path Summary**:
L1
...CONTENT_TRUNCATED...
C_F.xyz`
L131: - Backward endpoint: `FAD_IRC/FAD_IRC_IRC_B.xyz`
L132: 
L133: **Complete Reaction Path Verified**: TS correctly connects equivalent R and P structures
L134: 

### E026 — Reactant thermochemical quantity extraction records
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_OPTTS/FAD_OPTTS.out
L3: Job: FAD_OPTTS; record: common_08c60c6316; normal termination: True
L4: M
...CONTENT_TRUNCATED...
17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [derived] job= report/file_log.txt:112 ::
L107: 
L108: **Ready for**: IRC calculation in both directions
L109: 
L110: 
L111: 
L112: ## FAD IRC Calculation Complete
L113: 
L114: **Job**: FAD_IRC | **Status**: ✅
...CONTENT_TRUNCATED...
rmed - both endpoints have identical energies (Δ < 0.001 kcal/mol)
L126: **Energy Barrier**: ΔE‡ ≈ 4.34 kcal/mol (electronic, no ZPE)
L127: 
L128: **Key Output Files**:

### E027 — Transition-state thermochemical quantity extraction records
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_OPTTS/FAD_OPTTS.out
L3: Job: FAD_OPTTS; record: common_08c60c6316; normal termination: True
L4: Machine-extr
...CONTENT_TRUNCATED...
L3985:      17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [derived] job= report/file_log.txt:112 ::
L107: 
L108: **Ready for**: IRC calculation in both directions
L109: 
L110: 
L111: 
L112: ## FAD IRC Calculation Complete
L113: 
L114: **Job**: FAD_IRC | **Status**: ✅ Converged (
...CONTENT_TRUNCATED...
ction confirmed - both endpoints have identical energies (Δ < 0.001 kcal/mol)
L126: **Energy Barrier**: ΔE‡ ≈ 4.34 kcal/mol (electronic, no ZPE)
L127: 
L128: **Key Output Files**:

### E028 — Activation free-energy difference calculation record
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_OPTTS/FAD_OPTTS.out
L3: Job: FAD_OPTTS; record: common_08c60c6316; normal termination: True
L4: Machine-extra
...CONTENT_TRUNCATED...
_L3985:      17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [derived] job= report/file_log.txt:112 ::
L107: 
L108: **Ready for**: IRC calculation in both directions
L109: 
L110: 
L111: 
L112: ## FAD IRC Calculation Complete
L113: 
L114: **Job**: FAD_IRC | **Status**: ✅ Converged (b
...CONTENT_TRUNCATED...
action confirmed - both endpoints have identical energies (Δ < 0.001 kcal/mol)
L126: **Energy Barrier**: ΔE‡ ≈ 4.34 kcal/mol (electronic, no ZPE)
L127: 
L128: **Key Output Files**:

### E029 — Activation enthalpy and entropy calculation
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_OPTTS/FAD_OPTTS.out
L3: Job: FAD_OPTTS; record: common_08c60c6316; normal termination: True
L4: Machine-e
...CONTENT_TRUNCATED...
85:      17      -0.000000   0.497869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [derived] job= report/file_log.txt:112 ::
L107: 
L108: **Ready for**: IRC calculation in both directions
L109: 
L110: 
L111: 
L112: ## FAD IRC Calculation Complete
L113: 
L114: **Job**: FAD_IRC | **Status**: ✅ Converge
...CONTENT_TRUNCATED...
on confirmed - both endpoints have identical energies (Δ < 0.001 kcal/mol)
L126: **Energy Barrier**: ΔE‡ ≈ 4.34 kcal/mol (electronic, no ZPE)
L127: 
L128: **Key Output Files**:

### E030 — Reaction-path and activation evidence synthesis
- [structured] job=FAD_OPTTS normal=True FAD_OPTTS/FAD_OPTTS.out#vibrational_frequencies@L3891:8 ::
L2: Source: FAD_OPTTS/FAD_OPTTS.out
L3: Job: FAD_OPTTS; record: common_08c60c6316; normal termination: True
L4: Machine-extracted key facts: thi
...CONTENT_TRUNCATED...
97869  -0.000347   0.079899  -0.134872   0.000002
L103: RAW_L3986:      18       0.689890   0.000009  -0.178236  -0.000127   0.000001  -0.019397
- [derived] job= report/file_log.txt:119 ::
L114: **Job**: FAD_IRC | **Status**: ✅ Converged (both directions)
L115: 
L116: **Method**: PBE0-D3(BJ)/def2-TZVP, IRC both directions
L117: 
L1
...CONTENT_TRUNCATED...
dpoint: `FAD_IRC/FAD_IRC_IRC_B.xyz`
L132: 
L133: **Complete Reaction Path Verified**: TS correctly connects equivalent R and P structures
L134: 

## Agent-delivered final report excerpt
No assistant report text was found.
