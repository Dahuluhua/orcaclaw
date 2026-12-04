---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE08", "run_id": "3", "display_digest": "cac226a04dd987eff6508a5b3d7218bd373d6df22680afef28830717b8298e14", "source_bundle_digest": "e7b55bf5f6ac60fba4ab107b4b58d3993420a7194e103c9fd1557ed213de3531", "source_index_digest": "9e8e16d3b7756c8ae5706b64a9cd62ec49111ff0fd8b93d4d05c473ba1977214"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE08
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formic-acid dimer double proton transfer
Physical run: 3
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Transition_State_Methods_iter3
Indexed calculations=5; normal terminations=5; logical jobs=5; scientific artifacts=87
Artifact extensions: .engrad=4, .gbw=16, .hess=5, .inp=5, .md=1, .opt=3, .out=11, .txt=17, .xyz=25

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
FAD_IRC | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP TightSCF IRC | 0/1 | -379.305819642182// | ;0 | DIPOLE;IRC;MOLECULAR_DYNAMICS;POPULATIONS |
FAD_NEB | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP TightSCF NEB-CI | 0/1 | // | ;0 | MOLECULAR_DYNAMICS;NEB |
FAD_TS_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP TightSCF OptTS Freq | 0/1 | -379.305819657870/-379.23437192/-379.27003578 | -1091.13;1 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
FAD_product_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP TightSCF Opt Freq | 0/1 | -379.313061157128/-379.23492472/-379.27239783 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
FAD_reactant_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP TightSCF Opt Freq | 0/1 | -379.313048452905/-379.23491292/-379.27239793 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- FAD_IRC/FAD_IRC_IRC_B.xyz | bytes=813
- FAD_IRC/FAD_IRC_IRC_B_trj.xyz | bytes=18122
- FAD_IRC/FAD_IRC_IRC_F.xyz | bytes=813
- FAD_IRC/FAD_IRC_IRC_F_trj.xyz | bytes=17589
- FAD_IRC/FAD_IRC_IRC_Full_trj.xyz | bytes=36448
- FAD_IRC/FAD_TS.hess | bytes=44914
- FAD_IRC/FAD_TS.xyz | bytes=810
- FAD_NEB/FAD_NEB_initial_path_trj.xyz | bytes=5390
- FAD_NEB/FAD_NEB_MEP_ALL_trj.xyz | bytes=85600
- FAD_NEB/FAD_NEB_MEP_trj.xyz | bytes=5310
- FAD_NEB/FAD
...CONTENT_TRUNCATED...
ytes=4824
- FAD_TS_opt/FAD_TS_guess.xyz | bytes=824
- FAD_TS_opt/FAD_TS_opt.001.hess | bytes=44914
- FAD_TS_opt/FAD_TS_opt.hess | bytes=44914
- FAD_TS_opt/FAD_TS_opt.xyz | bytes=810
- FAD_TS_opt/FAD_TS_opt_trj.xyz | bytes=1590
- initial_geometries/FAD_product.xyz | bytes=852
- initial_geometries/FAD_product_initial.xyz | bytes=469
- initial_geometries/FAD_reactant.xyz | bytes=852
- initial_geometries/FAD_reactant_initial.xyz | bytes=470
- report/FAD_DPT_Report.md | bytes=5250

## Scientific evidence sections

### E001 — Formic acid dimer transition-state workflow
- [derived] job= report/FAD_DPT_Report.md:104 ::
L99: | **Experimental** | ~7-8 | Spectroscopy-derived |
L100: | DFT (various) | 5-6.5 | Method-dependent |
L101: | **This work (PBE0-D3BJ)** | **4.54** | Slight und
...CONTENT_TRUNCATED...
8 kcal/mol) suggests rapid interconversion at room temperature, consistent with experimental observations of facile proton exchange in the formic acid dimer.
L120: 
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L446:8 ::
L2: Source: FAD_NEB/FAD_NEB.out
L3: Job: FAD_NEB; record: common_f7028c9667; normal termination: True
L4: RAW_L442: ------------------------------------------------
...CONTENT_TRUNCATED...
o any citation statistics
L87: RAW_L525: But we need these citations in order to attract the funding resources that allow us to do what we are doing
L88: RAW_L526: 

### E002 — Bidirectional IRC pathway connectivity validation
- [derived] job= report/FAD_DPT_Report.md:60 ::
L55: ### 3.3 Transition State Characterization
L56: 
L57: - **Imaginary frequency:** -1091.13 cm⁻¹
L58: - **Mode:** Concerted symmetric double proton transfer
L59: - **Symmetry:** Ap
...CONTENT_TRUNCATED...
kcal/mol |
L68: | Status | **Symmetric (degenerate) reaction** |
L69: 
L70: ---
L71: 
L72: ## 4. Energy Profile
L73: 
L74: ```
L75: Energy (kcal/mol relative to reactant)
L76:     ^
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1461:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_d7c8263932; normal termination: True
L4: RAW_L1457:                       ***
...CONTENT_TRUNCATED...
ftware update: the ORCA program system, version 5.0
L106: RAW_L1559:      WIRES Comput. Molec. Sci., 2022 12(1)e1606
L107: RAW_L1560:      doi.org/10.1002/wcms.1606
L108: RAW_L1561: 

### E003 — PBE0-D3(BJ) def2-TZVP reaction-path method consistency
- [derived] job= report/FAD_DPT_Report.md:60 ::
L55: ### 3.3 Transition State Characterization
L56: 
L57: - **Imaginary frequency:** -1091.13 cm⁻¹
L58: - **Mode:** Concerted symmetric double proton transfer
L59: - **Symmetry:*
...CONTENT_TRUNCATED...
l/mol |
L68: | Status | **Symmetric (degenerate) reaction** |
L69: 
L70: ---
L71: 
L72: ## 4. Energy Profile
L73: 
L74: ```
L75: Energy (kcal/mol relative to reactant)
L76:     ^
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1461:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_d7c8263932; normal termination: True
L4: RAW_L1457:
...CONTENT_TRUNCATED...
re update: the ORCA program system, version 5.0
L106: RAW_L1559:      WIRES Comput. Molec. Sci., 2022 12(1)e1606
L107: RAW_L1560:      doi.org/10.1002/wcms.1606
L108: RAW_L1561: 

### E004 — Activation free energy enthalpy entropy framework
- [derived] job= report/FAD_DPT_Report.md:75 ::
L70: ---
L71: 
L72: ## 4. Energy Profile
L73: 
L74: ```
L75: Energy (kcal/mol relative to reactant)
L76:     ^
L77:   5 |
L78:     |         ●──TS──●
L79:   4 |        /
...CONTENT_TRUNCATED...
\
L86:     | /                      \
L87:   0 |●────────────────────────●
L88:     R                         P
L89:          Reaction Coordinate
L90: ```
L91: 
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_product_opt/FAD_product_opt.out
L3: Job: FAD_product_opt; record: common_6a5795cacd; normal termin
...CONTENT_TRUNCATED...
17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111

### E005 — Formic-acid dimer reactant configuration for double transfer
- [geometry] job=FAD_TS_guess FAD_TS_opt/FAD_TS_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_TS_opt/FAD_TS_guess.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=dd535a2327e3c27ca33d33fc577a3328e2ddb4c03d95856f
...CONTENT_TRUNCATED...
00002
L14: O -1.19480854 1.12994970 -0.00000242
L15: O -1.21299422 -1.11293991 0.00000135
L16: H -2.86077909 0.02260832 0.00000143
L17: H -0.00852364 -1.10149199 -0.00000026
- [geometry] job=FAD_product FAD_product_opt/FAD_product.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_product_opt/FAD_product.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=16cdd4f018733ee00609c0b581e0a6380efea2b3a815
...CONTENT_TRUNCATED...
005
L14: O -1.43194048 1.18754206 -0.00000001
L15: O -1.23000531 -1.03936523 -0.00000000
L16: H -2.98599070 -0.04469223 -0.00000005
L17: H 0.42289746 -1.22325279 -0.00000000

### E006 — Fully transferred formic-acid dimer product configuration
- [geometry] job=FAD_TS_guess FAD_TS_opt/FAD_TS_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_TS_opt/FAD_TS_guess.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=dd535a2327e3c27ca33d33fc577a3328e2ddb4c03d95856f98b
...CONTENT_TRUNCATED...
00000002
L14: O -1.19480854 1.12994970 -0.00000242
L15: O -1.21299422 -1.11293991 0.00000135
L16: H -2.86077909 0.02260832 0.00000143
L17: H -0.00852364 -1.10149199 -0.00000026
- [geometry] job=FAD_product FAD_product_opt/FAD_product.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_product_opt/FAD_product.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=16cdd4f018733ee00609c0b581e0a6380efea2b3a81512d
...CONTENT_TRUNCATED...
000005
L14: O -1.43194048 1.18754206 -0.00000001
L15: O -1.23000531 -1.03936523 -0.00000000
L16: H -2.98599070 -0.04469223 -0.00000005
L17: H 0.42289746 -1.22325279 -0.00000000

### E007 — Endpoint atom mapping for NEB
- [geometry] job=FAD_TS_guess FAD_TS_opt/FAD_TS_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_TS_opt/FAD_TS_guess.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=dd535a2327e3c27ca33d33fc577a3328e2ddb4c03d
...CONTENT_TRUNCATED...
L14: O -1.19480854 1.12994970 -0.00000242
L15: O -1.21299422 -1.11293991 0.00000135
L16: H -2.86077909 0.02260832 0.00000143
L17: H -0.00852364 -1.10149199 -0.00000026
- [geometry] job=FAD_product FAD_product_opt/FAD_product.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_product_opt/FAD_product.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=16cdd4f018733ee00609c0b581e0a6380efea2
...CONTENT_TRUNCATED...
4: O -1.43194048 1.18754206 -0.00000001
L15: O -1.23000531 -1.03936523 -0.00000000
L16: H -2.98599070 -0.04469223 -0.00000005
L17: H 0.42289746 -1.22325279 -0.00000000

### E008 — Endpoint charge spin and geometry
- [geometry] job=FAD_TS_guess FAD_TS_opt/FAD_TS_guess.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_TS_opt/FAD_TS_guess.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=dd535a2327e3c27ca33d33fc577a3328e2ddb4c03d95856
...CONTENT_TRUNCATED...
0002
L14: O -1.19480854 1.12994970 -0.00000242
L15: O -1.21299422 -1.11293991 0.00000135
L16: H -2.86077909 0.02260832 0.00000143
L17: H -0.00852364 -1.10149199 -0.00000026
- [geometry] job=FAD_product FAD_product_opt/FAD_product.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_product_opt/FAD_product.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=16cdd4f018733ee00609c0b581e0a6380efea2b3a81
...CONTENT_TRUNCATED...
05
L14: O -1.43194048 1.18754206 -0.00000001
L15: O -1.23000531 -1.03936523 -0.00000000
L16: H -2.98599070 -0.04469223 -0.00000005
L17: H 0.42289746 -1.22325279 -0.00000000

### E009 — Reactant PBE0-D3(BJ) geometry optimization record
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 75.48, 177.85, 190.30, 222.19, 273.09, 305.16, 701.24, 74
...CONTENT_TRUNCATED...
RAW_L6745:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      1
...CONTENT_TRUNCATED...
.163785   0.000006  -0.288111
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L6652:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 74.16, 177.85, 189.50, 222.05, 272.52, 304.79, 701.19, 74
...CONTENT_TRUNCATED...
RAW_L6746:      17      -0.035168   0.000042  -0.169358   0.000017  -0.151438  -0.000006
L103: RAW_L6747:      18      -0.000005   0.138194  -0.000002  -0.426011  -0.000001   0.293057

### E010 — Product PBE0-D3(BJ) geometry optimization record
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 75.48, 177.85, 190.30, 222.19, 273.09, 305.16, 701.24
...CONTENT_TRUNCATED...
L6745:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L674
...CONTENT_TRUNCATED...
0036   0.163785   0.000006  -0.288111
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L6652:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 74.16, 177.85, 189.50, 222.05, 272.52, 304.79, 701.19
...CONTENT_TRUNCATED...
L6746:      17      -0.035168   0.000042  -0.169358   0.000017  -0.151438  -0.000006
L103: RAW_L6747:      18      -0.000005   0.138194  -0.000002  -0.426011  -0.000001   0.293057

### E011 — Reactant vibrational thermochemistry and frequency record
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 75.48, 177.85, 190.30, 222.19, 273.09, 30
...CONTENT_TRUNCATED...
17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -
...CONTENT_TRUNCATED...
000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L6652:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 74.16, 177.85, 189.50, 222.05, 272.52, 30
...CONTENT_TRUNCATED...
17      -0.035168   0.000042  -0.169358   0.000017  -0.151438  -0.000006
L103: RAW_L6747:      18      -0.000005   0.138194  -0.000002  -0.426011  -0.000001   0.293057

### E012 — NEB double-proton-transfer path calculation method
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L446:15 ::
L9: RAW_L447: Energy                                    ....  -379.30581723 Eh
L10: RAW_L448: Max. abs. force                           ....  4.6645e-04 Eh/Bohr
L11: RAW_L449: 
L12:
...CONTENT_TRUNCATED...
ill not count into any citation statistics
L87: RAW_L525: But we need these citations in order to attract the funding resources that allow us to do what we are doing
L88: RAW_L526: 
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 75.48, 177.85, 190.30, 222.19, 273.09, 305.16, 701.24,
...CONTENT_TRUNCATED...
W_L6745:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111

### E013 — NEB image count and convergence settings
- [orca_input] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.inp:15 ::
L13:   DE_Init_Displ    2.0
L14:   
L15:   # IRC path following settings
L16:   Scale_Displ_SD   0.12
L17:   Adapt_Scale_Displ true
L18:   MaxIter          80
L19:   
L20:   # Convergence thresholds
L21:   TolRMSG          3e-4
L22:   TolMaxG          1e-3
L23:   
L24:   PrintLevel       1
L25: end
L26: 
L27: * xyzfile 0 1 FAD_TS.xyz
- [orca_input] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.inp:9 ::
L7: %neb
L8:   Product "FAD_product.xyz"
L9:   NImages 8
L10:   Interpolation IDPP
L11:   PrintLevel 2
L12: end
L13: 
L14: * xyzfile 0 1 FAD_reactant.xyz

### E014 — NEB path and climbing-image artifacts
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L446:15 ::
L9: RAW_L447: Energy                                    ....  -379.30581723 Eh
L10: RAW_L448: Max. abs. force                           ....  4.6645e-04 Eh/Bohr
L11: R
...CONTENT_TRUNCATED...
into any citation statistics
L87: RAW_L525: But we need these citations in order to attract the funding resources that allow us to do what we are doing
L88: RAW_L526: 
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 75.48, 177.85, 190.30, 222.19, 273.09, 30
...CONTENT_TRUNCATED...
17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111

### E015 — NEB highest-energy image transition-state guess
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L446:15 ::
L9: RAW_L447: Energy                                    ....  -379.30581723 Eh
L10: RAW_L448: Max. abs. force                           ....  4.6645e-04 Eh/Bohr
L11: RAW_L449:
...CONTENT_TRUNCATED...
t count into any citation statistics
L87: RAW_L525: But we need these citations in order to attract the funding resources that allow us to do what we are doing
L88: RAW_L526: 
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 75.48, 177.85, 190.30, 222.19, 273.09, 305.16, 70
...CONTENT_TRUNCATED...
5:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111

### E016 — OptTS PBE0-D3(BJ) transition-state calculation record
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 75.48, 177.85, 190.30, 222.19, 273.09, 305.16, 701.24, 740.98,
...CONTENT_TRUNCATED...
L102: RAW_L6745:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.00
...CONTENT_TRUNCATED...
.000006  -0.288111
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L6652:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 74.16, 177.85, 189.50, 222.05, 272.52, 304.79, 701.19, 741.07,
...CONTENT_TRUNCATED...
L102: RAW_L6746:      17      -0.035168   0.000042  -0.169358   0.000017  -0.151438  -0.000006
L103: RAW_L6747:      18      -0.000005   0.138194  -0.000002  -0.426011  -0.000001   0.293057

### E017 — Transition-state Hessian construction and update strategy
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 75.48, 177.85, 190.30, 222.19, 273.09, 30
...CONTENT_TRUNCATED...
17      -0.033806   0.000065  -0.169255  -0.000006  -0.15131
...CONTENT_TRUNCATED...
000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L6652:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 74.16, 177.85, 189.50, 222.05, 272.52, 30
...CONTENT_TRUNCATED...
17      -0.035168   0.000042  -0.169358   0.000017  -0.151438  -0.000006
L103: RAW_L6747:      18      -0.000005   0.138194  -0.000002  -0.426011  -0.000001   0.293057

### E018 — Optimized transition-state geometry candidate record
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 75.48, 177.85, 190.30, 222.19, 273.09, 305.16, 701.24, 740
...CONTENT_TRUNCATED...
RAW_L6745:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      1
...CONTENT_TRUNCATED...
163785   0.000006  -0.288111
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L6652:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 74.16, 177.85, 189.50, 222.05, 272.52, 304.79, 701.19, 741
...CONTENT_TRUNCATED...
RAW_L6746:      17      -0.035168   0.000042  -0.169358   0.000017  -0.151438  -0.000006
L103: RAW_L6747:      18      -0.000005   0.138194  -0.000002  -0.426011  -0.000001   0.293057

### E019 — Bidirectional IRC trajectory calculation setup
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1461:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_d7c8263932; normal termination: True
L4: RAW_L1457:
...CONTENT_TRUNCATED...
e ORCA program system, version 5.0
L106: RAW_L1559:      WIRES Comput. Molec. Sci., 2022 12(1)e1606
L107: RAW_L1560:      doi.org/10.1002/wcms.1606
L108: RAW_L1561: 
- [structured] job=reactant/TS/IRC normal=True generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1:6 ::
L3: Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
L4: role | job |
...CONTENT_TRUNCATED...
L15: Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8329 cal/(mol*K)
L16: reactant_output_sha256=ec0c11702f17812e; ts_output_sha256=fa3fb8eaea01840e

### E020 — IRC trajectory endpoint coverage records
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1461:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_d7c8263932; normal termination: True
L4: RAW_L1457:
...CONTENT_TRUNCATED...
e update: the ORCA program system, version 5.0
L106: RAW_L1559:      WIRES Comput. Molec. Sci., 2022 12(1)e1606
L107: RAW_L1560:      doi.org/10.1002/wcms.1606
L108: RAW_L1561: 
- [structured] job=reactant/TS/IRC normal=True generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1:6 ::
L3: Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
L4: role | job | normal | E_E
...CONTENT_TRUNCATED...
823 kcal/mol
L15: Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8329 cal/(mol*K)
L16: reactant_output_sha256=ec0c11702f17812e; ts_output_sha256=fa3fb8eaea01840e

### E021 — Transition-state imaginary vibrational mode analysis
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:8 ::
L2: Source: FAD_product_opt/FAD_product_opt.out
L3: Job: FAD_product_opt; record: common_6a5795cacd; normal termination: True
L4: Machine-extracted key facts: this_final_frequ
...CONTENT_TRUNCATED...
5:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Notes |
L97: |--------|-----------
...CONTENT_TRUNCATED...
the more constrained geometry at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

### E022 — Double-proton-transfer normal-mode displacement character analysis
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_product_opt/FAD_product_opt.out
L3: Job: FAD_product_opt; record: common_6a5795cacd; normal term
...CONTENT_TRUNCATED...
17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Notes |
L97: |--------|---
...CONTENT_TRUNCATED...
e constrained geometry at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

### E023 — IRC reactant-side endpoint connectivity record
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1461:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_d7c8263932; normal termination: True
L4: RAW_L1457:                       ***
...CONTENT_TRUNCATED...
ftware update: the ORCA program system, version 5.0
L106: RAW_L1559:      WIRES Comput. Molec. Sci., 2022 12(1)e1606
L107: RAW_L1560:      doi.org/10.1002/wcms.1606
L108: RAW_L1561: 
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Notes |
L97: |--------|----------------|-
...CONTENT_TRUNCATED...
lecting the more constrained geometry at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

### E024 — IRC product-side endpoint connectivity record
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1461:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_d7c8263932; normal termination: True
L4: RAW_L1457:
...CONTENT_TRUNCATED...
update: the ORCA program system, version 5.0
L106: RAW_L1559:      WIRES Comput. Molec. Sci., 2022 12(1)e1606
L107: RAW_L1560:      doi.org/10.1002/wcms.1606
L108: RAW_L1561: 
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Notes |
L97: |--------|-----------
...CONTENT_TRUNCATED...
the more constrained geometry at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

### E025 — IRC endpoint geometry and connectivity verification
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1461:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_d7c8263932; normal termination: True
L4: RAW_L1457:
...CONTENT_TRUNCATED...
ate: the ORCA program system, version 5.0
L106: RAW_L1559:      WIRES Comput. Molec. Sci., 2022 12(1)e1606
L107: RAW_L1560:      doi.org/10.1002/wcms.1606
L108: RAW_L1561: 
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Notes |
L97: |--------|--------
...CONTENT_TRUNCATED...
e more constrained geometry at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

### E026 — Reactant thermochemical quantity extraction records
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_product_opt/FAD_product_opt.out
L3: Job: FAD_product_opt; record: common_6a5795cacd; normal termi
...CONTENT_TRUNCATED...
17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Notes |
L97: |--------|----
...CONTENT_TRUNCATED...
re constrained geometry at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

### E027 — Transition-state thermochemical quantity extraction records
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_product_opt/FAD_product_opt.out
L3: Job: FAD_product_opt; record: common_6a5795cacd; normal termination: Tru
...CONTENT_TRUNCATED...
L6745:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Notes |
L97: |--------|---------------
...CONTENT_TRUNCATED...
ting the more constrained geometry at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

### E028 — Activation free-energy difference calculation record
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_product_opt/FAD_product_opt.out
L3: Job: FAD_product_opt; record: common_6a5795cacd; normal termination: True
...CONTENT_TRUNCATED...
_L6745:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Notes |
L97: |--------|----------------
...CONTENT_TRUNCATED...
cting the more constrained geometry at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

### E029 — Activation enthalpy and entropy calculation
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_product_opt/FAD_product_opt.out
L3: Job: FAD_product_opt; record: common_6a5795cacd; normal termination:
...CONTENT_TRUNCATED...
45:      17      -0.033806   0.000065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Notes |
L97: |--------|------------
...CONTENT_TRUNCATED...
g the more constrained geometry at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

### E030 — Reaction-path and activation evidence synthesis
- [structured] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.out#vibrational_frequencies@L6651:8 ::
L2: Source: FAD_product_opt/FAD_product_opt.out
L3: Job: FAD_product_opt; record: common_6a5795cacd; normal termination: True
L4: Machine-extrac
...CONTENT_TRUNCATED...
00065  -0.169255  -0.000006  -0.151318  -0.000005
L103: RAW_L6746:      18      -0.000001  -0.365527  -0.000036   0.163785   0.000006  -0.288111
- [derived] job= report/FAD_DPT_Report.md:94 ::
L89:          Reaction Coordinate
L90: ```
L91: 
L92: ---
L93: 
L94: ## 5. Comparison with Literature
L95: 
L96: | Source | ΔE‡ (kcal/mol) | Not
...CONTENT_TRUNCATED...
at the transition state where both protons must be positioned precisely between the oxygen atoms.
L107: 
L108: ---
L109: 
L110: ## 6. Conclusion

## Agent-delivered final report excerpt
No assistant report text was found.
