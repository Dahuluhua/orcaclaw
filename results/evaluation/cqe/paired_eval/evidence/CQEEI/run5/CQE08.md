---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE08", "run_id": "5", "display_digest": "d48b5dd8f2e50e8f0e4f6bd8040dd2af854094598c7e7995c1668b985afc316f", "source_bundle_digest": "205829bd5d48d4104e9bd55fb9e5421227d3e5c292e5eae1819e2a1433093479", "source_index_digest": "2f9658ffe6b9e5f18ae669c81518898200fe9a2501b9ddf48e57122cabae3daa"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE08
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formic-acid dimer double proton transfer
Physical run: 5
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Transition_State_Methods_iter5
Indexed calculations=5; normal terminations=5; logical jobs=5; scientific artifacts=81
Artifact extensions: .csv=2, .engrad=4, .gbw=17, .hess=4, .inp=5, .md=1, .opt=4, .out=10, .png=1, .txt=7, .xyz=26

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
FAD_IRC | 1/1 | NORMAL | ! IRC PBE0 D3BJ def2-TZVP TightSCF | 0/1 | -379.305825375902// | ;0 | DIPOLE;IRC;MOLECULAR_DYNAMICS;POPULATIONS |
FAD_NEB | 1/1 | NORMAL | ! NEB-TS PBE0 D3BJ def2-TZVP TightSCF | 0/1 | -379.305825040719// | ;0 | DIPOLE;MOLECULAR_DYNAMICS;NEB |
FAD_TS_opt | 1/1 | NORMAL | ! OptTS Freq PBE0 D3BJ def2-TZVP TightSCF | 0/1 | -379.305825365587/-379.23437149/-379.27003238 | -1091.59;1 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
FAD_product_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP TightSCF Opt | 0/1 | -379.313064096283// | ;0 | DIPOLE;POPULATIONS |
FAD_reactant_opt | 1/1 | NORMAL | ! PBE0 D3BJ def2-TZVP TightSCF Opt Freq | 0/1 | -379.313052196676/-379.23492786/-379.27241525 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- FAD_geometries/FAD_product.xyz | bytes=523
- FAD_geometries/FAD_reactant.xyz | bytes=495
- FAD_IRC/FAD_IRC_IRC_B.xyz | bytes=813
- FAD_IRC/FAD_IRC_IRC_B_trj.xyz | bytes=12792
- FAD_IRC/FAD_IRC_IRC_F.xyz | bytes=813
- FAD_IRC/FAD_IRC_IRC_F_trj.xyz | bytes=14391
- FAD_IRC/FAD_IRC_IRC_Full_trj.xyz | bytes=27872
- FAD_IRC/TS.hess | bytes=44914
- FAD_IRC/TS.xyz | bytes=810
- FAD_NEB/FAD_NEB.xyz | bytes=807
- FAD_NEB/FAD_NEB_initial_path_trj.xyz
...CONTENT_TRUNCATED...
s=495
- FAD_reactant_opt/FAD_reactant_opt.hess | bytes=44913
- FAD_reactant_opt/FAD_reactant_opt.xyz | bytes=816
- FAD_reactant_opt/FAD_reactant_opt_trj.xyz | bytes=5896
- FAD_TS_opt/FAD_TS_opt.001.hess | bytes=44914
- FAD_TS_opt/FAD_TS_opt.hess | bytes=44914
- FAD_TS_opt/FAD_TS_opt.xyz | bytes=810
- FAD_TS_opt/FAD_TS_opt_trj.xyz | bytes=1060
- FAD_TS_opt/TS_guess.xyz | bytes=807
- final_report/FAD_DPT_Report.md | bytes=7613
- final_report/FAD_energy_profile.png | bytes=98890

## Scientific evidence sections

### E001 — Formic acid dimer transition-state workflow
- [derived] job= final_report/FAD_DPT_Report.md:171 ::
L169: ## 9. Conclusions
L170: 
L171: 1. The NEB-TS method successfully located the transition state for double proton transfer in formic acid dimer with a single im
...CONTENT_TRUNCATED...
oncerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 
L182: ---
L183: 
L184: ## 10. References
L185: 
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L509:12 ::
L6: RAW_L507: 
L7: RAW_L508: Following output files will be written:
L8: RAW_L509: Converged TS will be written to          ....  FAD_NEB_NEB-TS_converged.xyz
L9: R
...CONTENT_TRUNCATED...
L86: RAW_L587:     -----------------------------------------------------------------
L87: RAW_L588: 
L88: RAW_L589: Number of atoms                         .... 10

### E002 — Bidirectional IRC pathway connectivity validation
- [derived] job= final_report/FAD_DPT_Report.md:159 ::
L154: 
L155: ### Trajectory Files
L156: | File | Description |
L157: |------|-------------|
L158: | `FAD_NEB/FAD_NEB_MEP_trj.xyz` | NEB minimum energy path |
L159: | `FAD_IRC/FAD_IRC
...CONTENT_TRUNCATED...
91.59 cm⁻¹.
L172: 
L173: 2. IRC calculations confirmed that the TS correctly connects the reactant and product minima.
L174: 
L175: 3. Activation parameters at PBE0-D3(BJ)/def2-TZVP:
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1434:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_e03abef6eb; normal termination: True
L4: RAW_L1430:                       ***
...CONTENT_TRUNCATED...
i.org/10.1016/j.chemphys.2008.10.036
L107: RAW_L1533:   3. Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L108: RAW_L1534:      An improved chain of spheres for exchange algorithm

### E003 — PBE0-D3(BJ) def2-TZVP reaction-path method consistency
- [derived] job= final_report/FAD_DPT_Report.md:171 ::
L169: ## 9. Conclusions
L170: 
L171: 1. The NEB-TS method successfully located the transition state for double proton transfer in formic acid dimer with a single imaginary freque
...CONTENT_TRUNCATED...
h the highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 
L182: ---
L183: 
L184: ## 10. References
L185: 
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1434:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_e03abef6eb; normal termination: True
L4: RAW_L1430:
...CONTENT_TRUNCATED...
g/10.1016/j.chemphys.2008.10.036
L107: RAW_L1533:   3. Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L108: RAW_L1534:      An improved chain of spheres for exchange algorithm

### E004 — Activation free energy enthalpy entropy framework
- [derived] job= final_report/FAD_DPT_Report.md:164 ::
L159: | `FAD_IRC/FAD_IRC_IRC_Full_trj.xyz` | Complete IRC trajectory |
L160: 
L161: ### Thermochemistry Data
L162: | File | Description |
L163: |------|-------------|
L1
...CONTENT_TRUNCATED...
The low activation barriers are consistent with the highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_reactant_opt/FAD_reactant_opt.out
L3: Job: FAD_reactant_opt; record: common_128d75c9b3; normal ter
...CONTENT_TRUNCATED...
17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051

### E005 — Formic-acid dimer reactant configuration for double transfer
- [geometry] job=FAD_NEB_NEB-CI_converged FAD_NEB/FAD_NEB_NEB-CI_converged.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_NEB/FAD_NEB_NEB-CI_converged.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=3910dd33d267ce56598325b7987a2885dee5e01
...CONTENT_TRUNCATED...
02100
L14: O -0.77090686 -1.45625061 0.00019922
L15: O -1.50540159 0.65829153 -0.00009622
L16: H -2.70331094 -0.94267021 -0.00017501
L17: H -0.37259404 1.02474445 0.00009300
- [geometry] job=TS FAD_IRC/TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_IRC/TS.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=c5703ac3fb5d4e292728fdf84b84366a51cf233b3f0b8e678e83d43bac8e4
...CONTENT_TRUNCATED...
1361
L14: O -0.76597025 -1.45623045 -0.00001840
L15: O -1.50701789 0.66002195 -0.00000438
L16: H -2.70116348 -0.94617173 0.00006205
L17: H -0.36384506 1.03871691 -0.00005476

### E006 — Fully transferred formic-acid dimer product configuration
- [geometry] job=FAD_NEB_NEB-CI_converged FAD_NEB/FAD_NEB_NEB-CI_converged.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_NEB/FAD_NEB_NEB-CI_converged.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=3910dd33d267ce56598325b7987a2885dee5e0125e
...CONTENT_TRUNCATED...
00002100
L14: O -0.77090686 -1.45625061 0.00019922
L15: O -1.50540159 0.65829153 -0.00009622
L16: H -2.70331094 -0.94267021 -0.00017501
L17: H -0.37259404 1.02474445 0.00009300
- [geometry] job=TS FAD_IRC/TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_IRC/TS.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=c5703ac3fb5d4e292728fdf84b84366a51cf233b3f0b8e678e83d43bac8e4373
...CONTENT_TRUNCATED...
0001361
L14: O -0.76597025 -1.45623045 -0.00001840
L15: O -1.50701789 0.66002195 -0.00000438
L16: H -2.70116348 -0.94617173 0.00006205
L17: H -0.36384506 1.03871691 -0.00005476

### E007 — Endpoint atom mapping for NEB
- [geometry] job=FAD_NEB_NEB-CI_converged FAD_NEB/FAD_NEB_NEB-CI_converged.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_NEB/FAD_NEB_NEB-CI_converged.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=3910dd33d267ce56598325b7987a2885d
...CONTENT_TRUNCATED...
L14: O -0.77090686 -1.45625061 0.00019922
L15: O -1.50540159 0.65829153 -0.00009622
L16: H -2.70331094 -0.94267021 -0.00017501
L17: H -0.37259404 1.02474445 0.00009300
- [geometry] job=TS FAD_IRC/TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_IRC/TS.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=c5703ac3fb5d4e292728fdf84b84366a51cf233b3f0b8e678e83d43
...CONTENT_TRUNCATED...
14: O -0.76597025 -1.45623045 -0.00001840
L15: O -1.50701789 0.66002195 -0.00000438
L16: H -2.70116348 -0.94617173 0.00006205
L17: H -0.36384506 1.03871691 -0.00005476

### E008 — Endpoint charge spin and geometry
- [geometry] job=FAD_NEB_NEB-CI_converged FAD_NEB/FAD_NEB_NEB-CI_converged.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_NEB/FAD_NEB_NEB-CI_converged.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=3910dd33d267ce56598325b7987a2885dee5e0
...CONTENT_TRUNCATED...
2100
L14: O -0.77090686 -1.45625061 0.00019922
L15: O -1.50540159 0.65829153 -0.00009622
L16: H -2.70331094 -0.94267021 -0.00017501
L17: H -0.37259404 1.02474445 0.00009300
- [geometry] job=TS FAD_IRC/TS.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: FAD_IRC/TS.xyz
L3: atom_count=10; formula=C2H4O4; coordinate_sha256=c5703ac3fb5d4e292728fdf84b84366a51cf233b3f0b8e678e83d43bac8e
...CONTENT_TRUNCATED...
361
L14: O -0.76597025 -1.45623045 -0.00001840
L15: O -1.50701789 0.66002195 -0.00000438
L16: H -2.70116348 -0.94617173 0.00006205
L17: H -0.36384506 1.03871691 -0.00005476

### E009 — Reactant PBE0-D3(BJ) geometry optimization record
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 73.54, 177.03, 189.86, 222.43, 272.06, 305.39, 700.89, 74
...CONTENT_TRUNCATED...
RAW_L7892:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [structured] job=FAD_TS_opt normal=True FAD_TS_opt/FAD_TS_opt.out#vibrational_frequencies@L3268:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1091.59, 83.31, 230.19, 232.06, 306.98, 517.76, 585.70,
...CONTENT_TRUNCATED...
RAW_L3362:      17       0.000001   0.004273   0.174147   0.000330   0.155333   0.000023
L103: RAW_L3363:      18      -0.028621  -0.000001  -0.000068   0.230645  -0.000002  -0.271516

### E010 — Product PBE0-D3(BJ) geometry optimization record
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 73.54, 177.03, 189.86, 222.43, 272.06, 305.39, 700.89
...CONTENT_TRUNCATED...
L7892:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [structured] job=FAD_TS_opt normal=True FAD_TS_opt/FAD_TS_opt.out#vibrational_frequencies@L3268:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1091.59, 83.31, 230.19, 232.06, 306.98, 517.76, 585.
...CONTENT_TRUNCATED...
L3362:      17       0.000001   0.004273   0.174147   0.000330   0.155333   0.000023
L103: RAW_L3363:      18      -0.028621  -0.000001  -0.000068   0.230645  -0.000002  -0.271516

### E011 — Reactant vibrational thermochemistry and frequency record
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 73.54, 177.03, 189.86, 222.43, 272.06, 30
...CONTENT_TRUNCATED...
17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [structured] job=FAD_TS_opt normal=True FAD_TS_opt/FAD_TS_opt.out#vibrational_frequencies@L3268:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1091.59, 83.31, 230.19, 232.06, 306.98,
...CONTENT_TRUNCATED...
17       0.000001   0.004273   0.174147   0.000330   0.155333   0.000023
L103: RAW_L3363:      18      -0.028621  -0.000001  -0.000068   0.230645  -0.000002  -0.271516

### E012 — NEB double-proton-transfer path calculation method
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L509:25 ::
L19: RAW_L520: Energy Change            TolE     ....  5.0000e-06 Eh
L20: RAW_L521: Max. Gradient            TolMAXG  ....  3.0000e-04 Eh/bohr
L21: RAW_L522: RMS Gradient
...CONTENT_TRUNCATED...
0.014962   
L86: RAW_L587:     -----------------------------------------------------------------
L87: RAW_L588: 
L88: RAW_L589: Number of atoms                         .... 10
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 73.54, 177.03, 189.86, 222.43, 272.06, 305.39, 700.89,
...CONTENT_TRUNCATED...
W_L7892:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051

### E013 — NEB image count and convergence settings
- [orca_input] job=FAD_product_opt normal=True FAD_product_opt/FAD_product_opt.inp:3 ::
L1: # Formic Acid Dimer Product - Geometry Optimization
L2: # Method: PBE0-D3(BJ)/def2-TZVP
L3: # Purpose: NEB endpoint optimization (no frequency)
L4: 
L5: ! PBE0 D3BJ def2-TZVP TightSCF Opt
L6: 
L7: %pal nprocs 4 end
L8: %maxcore 4000
L9: 
L10: * xyzfile 0 1 FAD_product.xyz
- [orca_input] job=FAD_TS_opt normal=True FAD_TS_opt/FAD_TS_opt.inp:3 ::
L1: # Formic Acid Dimer TS Optimization and Frequency Calculation
L2: # Method: PBE0-D3(BJ)/def2-TZVP
L3: # Starting geometry from NEB-TS
L4: 
L5: ! OptTS Freq PBE0 D3BJ def2-TZVP TightSCF
L6: 
L7: %pal nprocs 4 end
L8: %maxcore 4000
L9: 
L10: %geom
L11:   Calc_Hess true
L12: end
L13: 
L14: * xyzfile 0 1 TS_guess.xyz

### E014 — NEB path and climbing-image artifacts
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L509:25 ::
L19: RAW_L520: Energy Change            TolE     ....  5.0000e-06 Eh
L20: RAW_L521: Max. Gradient            TolMAXG  ....  3.0000e-04 Eh/bohr
L21: RAW_L522: RMS Gradi
...CONTENT_TRUNCATED...
L86: RAW_L587:     -----------------------------------------------------------------
L87: RAW_L588: 
L88: RAW_L589: Number of atoms                         .... 10
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 73.54, 177.03, 189.86, 222.43, 272.06, 30
...CONTENT_TRUNCATED...
17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051

### E015 — NEB highest-energy image transition-state guess
- [structured] job=FAD_NEB normal=True FAD_NEB/FAD_NEB.out#neb_path@L509:25 ::
L19: RAW_L520: Energy Change            TolE     ....  5.0000e-06 Eh
L20: RAW_L521: Max. Gradient            TolMAXG  ....  3.0000e-04 Eh/bohr
L21: RAW_L522: RMS Gradient
...CONTENT_TRUNCATED...
0.014962   
L86: RAW_L587:     -----------------------------------------------------------------
L87: RAW_L588: 
L88: RAW_L589: Number of atoms                         .... 10
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 73.54, 177.03, 189.86, 222.43, 272.06, 305.39, 70
...CONTENT_TRUNCATED...
2:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051

### E016 — OptTS PBE0-D3(BJ) transition-state calculation record
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 73.54, 177.03, 189.86, 222.43, 272.06, 305.39, 700.89, 740.41,
...CONTENT_TRUNCATED...
L102: RAW_L7892:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [structured] job=FAD_TS_opt normal=True FAD_TS_opt/FAD_TS_opt.out#vibrational_frequencies@L3268:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1091.59, 83.31, 230.19, 232.06, 306.98, 517.76, 585.70, 758.90
...CONTENT_TRUNCATED...
L102: RAW_L3362:      17       0.000001   0.004273   0.174147   0.000330   0.155333   0.000023
L103: RAW_L3363:      18      -0.028621  -0.000001  -0.000068   0.230645  -0.000002  -0.271516

### E017 — Transition-state Hessian construction and update strategy
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 73.54, 177.03, 189.86, 222.43, 272.06, 30
...CONTENT_TRUNCATED...
17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [structured] job=FAD_TS_opt normal=True FAD_TS_opt/FAD_TS_opt.out#vibrational_frequencies@L3268:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1091.59, 83.31, 230.19, 232.06, 306.98,
...CONTENT_TRUNCATED...
17       0.000001   0.004273   0.174147   0.000330   0.155333   0.000023
L103: RAW_L3363:      18      -0.028621  -0.000001  -0.000068   0.230645  -0.000002  -0.271516

### E018 — Optimized transition-state geometry candidate record
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 73.54, 177.03, 189.86, 222.43, 272.06, 305.39, 700.89, 740
...CONTENT_TRUNCATED...
RAW_L7892:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [structured] job=FAD_TS_opt normal=True FAD_TS_opt/FAD_TS_opt.out#vibrational_frequencies@L3268:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=30 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, -1091.59, 83.31, 230.19, 232.06, 306.98, 517.76, 585.70, 7
...CONTENT_TRUNCATED...
RAW_L3362:      17       0.000001   0.004273   0.174147   0.000330   0.155333   0.000023
L103: RAW_L3363:      18      -0.028621  -0.000001  -0.000068   0.230645  -0.000002  -0.271516

### E019 — Bidirectional IRC trajectory calculation setup
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1434:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_e03abef6eb; normal termination: True
L4: RAW_L1430:
...CONTENT_TRUNCATED...
hemphys.2008.10.036
L107: RAW_L1533:   3. Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L108: RAW_L1534:      An improved chain of spheres for exchange algorithm
- [structured] job=reactant/TS/IRC normal=True generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1:6 ::
L3: Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
L4: role | job |
...CONTENT_TRUNCATED...
L15: Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8442 cal/(mol*K)
L16: reactant_output_sha256=128d75c9b3eb97aa; ts_output_sha256=7b01f09871259d42

### E020 — IRC trajectory endpoint coverage records
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1434:7 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_e03abef6eb; normal termination: True
L4: RAW_L1430:
...CONTENT_TRUNCATED...
/10.1016/j.chemphys.2008.10.036
L107: RAW_L1533:   3. Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L108: RAW_L1534:      An improved chain of spheres for exchange algorithm
- [structured] job=reactant/TS/IRC normal=True generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1:6 ::
L3: Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
L4: role | job | normal | E_E
...CONTENT_TRUNCATED...
953 kcal/mol
L15: Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8442 cal/(mol*K)
L16: reactant_output_sha256=128d75c9b3eb97aa; ts_output_sha256=7b01f09871259d42

### E021 — Transition-state imaginary vibrational mode analysis
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:8 ::
L2: Source: FAD_reactant_opt/FAD_reactant_opt.out
L3: Job: FAD_reactant_opt; record: common_128d75c9b3; normal termination: True
L4: Machine-extracted key facts: this_final_fr
...CONTENT_TRUNCATED...
2:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [derived] job= final_report/FAD_DPT_Report.md:171 ::
L169: ## 9. Conclusions
L170: 
L171: 1. The NEB-TS method successfully located the transition state for double proton transfer in formic acid dimer with a single imaginary fre
...CONTENT_TRUNCATED...
he highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 
L182: ---
L183: 
L184: ## 10. References
L185: 

### E022 — Double-proton-transfer normal-mode displacement character analysis
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_reactant_opt/FAD_reactant_opt.out
L3: Job: FAD_reactant_opt; record: common_128d75c9b3; normal t
...CONTENT_TRUNCATED...
17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [derived] job= final_report/FAD_DPT_Report.md:171 ::
L169: ## 9. Conclusions
L170: 
L171: 1. The NEB-TS method successfully located the transition state for double proton transfer in formic acid dimer with a single imagi
...CONTENT_TRUNCATED...
y concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 
L182: ---
L183: 
L184: ## 10. References
L185: 

### E023 — IRC reactant-side endpoint connectivity record
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1434:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_e03abef6eb; normal termination: True
L4: RAW_L1430:                       ***
...CONTENT_TRUNCATED...
i.org/10.1016/j.chemphys.2008.10.036
L107: RAW_L1533:   3. Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L108: RAW_L1534:      An improved chain of spheres for exchange algorithm
- [derived] job= final_report/FAD_DPT_Report.md:171 ::
L169: ## 9. Conclusions
L170: 
L171: 1. The NEB-TS method successfully located the transition state for double proton transfer in formic acid dimer with a single imaginary frequency
...CONTENT_TRUNCATED...
with the highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 
L182: ---
L183: 
L184: ## 10. References
L185: 

### E024 — IRC product-side endpoint connectivity record
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1434:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_e03abef6eb; normal termination: True
L4: RAW_L1430:
...CONTENT_TRUNCATED...
0.1016/j.chemphys.2008.10.036
L107: RAW_L1533:   3. Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L108: RAW_L1534:      An improved chain of spheres for exchange algorithm
- [derived] job= final_report/FAD_DPT_Report.md:171 ::
L169: ## 9. Conclusions
L170: 
L171: 1. The NEB-TS method successfully located the transition state for double proton transfer in formic acid dimer with a single imaginary fre
...CONTENT_TRUNCATED...
he highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 
L182: ---
L183: 
L184: ## 10. References
L185: 

### E025 — IRC endpoint geometry and connectivity verification
- [structured] job=FAD_IRC normal=True FAD_IRC/FAD_IRC.out#irc_path@L1434:3 ::
L1: Exact ORCA result section: irc_path
L2: Source: FAD_IRC/FAD_IRC.out
L3: Job: FAD_IRC; record: common_e03abef6eb; normal termination: True
L4: RAW_L1430:
...CONTENT_TRUNCATED...
016/j.chemphys.2008.10.036
L107: RAW_L1533:   3. Helmich-Paris,B.; de Souza,B.; Neese,F.; Izsák,R.
L108: RAW_L1534:      An improved chain of spheres for exchange algorithm
- [derived] job= final_report/FAD_DPT_Report.md:165 ::
L160: 
L161: ### Thermochemistry Data
L162: | File | Description |
L163: |------|-------------|
L164: | `FAD_reactant_opt/FAD_reactant_opt.out` | Reactant freq + thermo |
L
...CONTENT_TRUNCATED...
low activation barriers are consistent with the highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 

### E026 — Reactant thermochemical quantity extraction records
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_reactant_opt/FAD_reactant_opt.out
L3: Job: FAD_reactant_opt; record: common_128d75c9b3; normal te
...CONTENT_TRUNCATED...
17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [derived] job= final_report/FAD_DPT_Report.md:165 ::
L160: 
L161: ### Thermochemistry Data
L162: | File | Description |
L163: |------|-------------|
L164: | `FAD_reactant_opt/FAD_reactant_opt.out` | Reactant freq + thermo
...CONTENT_TRUNCATED...
activation barriers are consistent with the highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 

### E027 — Transition-state thermochemical quantity extraction records
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_reactant_opt/FAD_reactant_opt.out
L3: Job: FAD_reactant_opt; record: common_128d75c9b3; normal termination:
...CONTENT_TRUNCATED...
L7892:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [derived] job= final_report/FAD_DPT_Report.md:165 ::
L160: 
L161: ### Thermochemistry Data
L162: | File | Description |
L163: |------|-------------|
L164: | `FAD_reactant_opt/FAD_reactant_opt.out` | Reactant freq + thermo |
L165: |
...CONTENT_TRUNCATED...
4. The low activation barriers are consistent with the highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 

### E028 — Activation free-energy difference calculation record
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_reactant_opt/FAD_reactant_opt.out
L3: Job: FAD_reactant_opt; record: common_128d75c9b3; normal termination: T
...CONTENT_TRUNCATED...
_L7892:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [derived] job= final_report/FAD_DPT_Report.md:165 ::
L160: 
L161: ### Thermochemistry Data
L162: | File | Description |
L163: |------|-------------|
L164: | `FAD_reactant_opt/FAD_reactant_opt.out` | Reactant freq + thermo |
L165: | `
...CONTENT_TRUNCATED...
4. The low activation barriers are consistent with the highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 

### E029 — Activation enthalpy and entropy calculation
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: FAD_reactant_opt/FAD_reactant_opt.out
L3: Job: FAD_reactant_opt; record: common_128d75c9b3; normal terminatio
...CONTENT_TRUNCATED...
92:      17       0.040470  -0.000045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [derived] job= final_report/FAD_DPT_Report.md:171 ::
L169: ## 9. Conclusions
L170: 
L171: 1. The NEB-TS method successfully located the transition state for double proton transfer in formic acid dimer with a single imaginary freq
...CONTENT_TRUNCATED...
the highly concerted nature of the double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 
L182: ---
L183: 
L184: ## 10. References
L185: 

### E030 — Reaction-path and activation evidence synthesis
- [structured] job=FAD_reactant_opt normal=True FAD_reactant_opt/FAD_reactant_opt.out#vibrational_frequencies@L7798:8 ::
L2: Source: FAD_reactant_opt/FAD_reactant_opt.out
L3: Job: FAD_reactant_opt; record: common_128d75c9b3; normal termination: True
L4: Machine-ext
...CONTENT_TRUNCATED...
00045  -0.169415   0.000003  -0.151438  -0.000010
L103: RAW_L7893:      18      -0.000001   0.057712  -0.000004  -0.377381   0.000005  -0.258051
- [derived] job= final_report/FAD_DPT_Report.md:171 ::
L169: ## 9. Conclusions
L170: 
L171: 1. The NEB-TS method successfully located the transition state for double proton transfer in formic acid di
...CONTENT_TRUNCATED...
he double proton transfer and the significant quantum effects expected for H-atom motion.
L181: 
L182: ---
L183: 
L184: ## 10. References
L185: 

## Agent-delivered final report excerpt
No assistant report text was found.
