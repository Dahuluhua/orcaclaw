---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE09", "run_id": "2", "display_digest": "7d9a0b22da421926732df872aa7ac82cca42abfed43c4aa6d1f216ff2c271942", "source_bundle_digest": "8d861179b9c9aefb34c2c8884e686fdfcc64c9e2e9d591ec3b782ded1d03ddb5", "source_index_digest": "7e3fab6d11690e00639deb499f8e4fd235159b4805b17afbc3bfdd589399e270"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE09
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: methyl-chloride SN2 mechanism
Physical run: 2
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Reaction_Mechanisms_iter2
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

## Scientific evidence sections

### E001 — Chloride methyl chloride reactant reference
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

### E002 — MP2 cc-pVTZ SN2 reaction-path method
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

### E003 — SN2 transition-state and IRC workflow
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

### E004 — Activation thermochemistry reference-state convention framework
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

### E005 — Methyl chloride and chloride identities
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

### E006 — Encounter-complex and separated-reactant geometry definitions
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

### E007 — SN2 displacement transition-state geometry model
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

### E008 — Anionic singlet reacting-system electronic state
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

### E009 — Reactant MP2 thermochemical calculation records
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

### E010 — Reactant-reference geometry optimization calculation record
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

### E011 — Reactant-reference vibrational thermochemistry calculation record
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

### E012 — MP2 transition-state optimization calculation record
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

### E013 — Transition-state frequency calculation analysis record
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

### E014 — SN2 transition-state candidate geometry record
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

### E015 — Transition-state geometry and frequency artifact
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

### E016 — MP2 IRC initialization from transition state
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

### E017 — Forward IRC trajectory calculation record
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

### E018 — Reverse IRC trajectory calculation record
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

### E019 — Calculation-branch completion and output records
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

### E020 — Consistent reactant reference thermochemical quantities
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

### E021 — SN2 imaginary frequency count diagnostic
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

### E022 — SN2 chloride-substitution normal-mode displacement pattern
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

### E023 — IRC reactant-side endpoint connectivity record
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

### E024 — IRC substitution-product endpoint connectivity record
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

### E025 — Reactant and transition-state Gibbs energies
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

### E026 — Reactant and transition-state enthalpy extraction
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

### E027 — Reactant and transition-state entropy extraction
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

### E028 — SN2 activation thermochemistry difference calculation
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

### E029 — Encounter-complex versus separated-reactant barrier definition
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

### E030 — SN2 mechanism and thermochemistry synthesis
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
