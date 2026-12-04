# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 1
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Vibrational_spectroscopy_iter1
Indexed calculations=2; normal terminations=1; logical jobs=2; scientific artifacts=16
Artifact extensions: .engrad=1, .gbw=1, .hess=2, .inp=1, .md=1, .opt=1, .out=3, .txt=2, .xyz=4

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
H2O_CCSD_opt | 1/1 | NORMAL | ! CCSD cc-pVDZ TightSCF TightOpt NumGrad NumFreq | 0/1 | -76.238206093079/-76.21280303/-76.23424331 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
D2O_freq | 1/0 | FAILED(exit=) | | | // | ;0 | |

## High-value scientific sidecars
- D2O_freq/D2O.hess | bytes=5932
- Final_Report/H2O_D2O_Isotope_Effect_Report.md | bytes=6350
- H2O_CCSD_opt/H2O_CCSD_opt.hess | bytes=5932
- H2O_CCSD_opt/H2O_CCSD_opt.xyz | bytes=285
- H2O_CCSD_opt/H2O_CCSD_opt_trj.xyz | bytes=1206
- H2O_CCSD_opt/H2O_initial.xyz | bytes=123
- H2O_geometry/H2O_initial.xyz | bytes=123

## Rubric-directed evidence

### CQE14_01 [P] critical=True
Criterion: Is an H2O CCSD/cc-pVDZ optimization plus numerical-gradient/numerical-frequency workflow planned?
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:24 ::
L21: 
L22: ---
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR Intensity
...CONTENT_TRUNCATED...
14** | 0.7281 | +0.45 |
L67: | ν₁ (sym str) | 3845.75 | 2774.93 | **0.7216** | 0.7281 | −0.89 |
L68: | ν₃ (asym str) | 3949.92 | 2891.61 | **0.7321** | 0.7281 | +0.55 |
L69: 
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_4d0c6078ae; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sec
...CONTENT_TRUNCATED...
L4952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_02 [P] critical=True
Criterion: Is D2O planned through a genuine isotope-aware vibrational treatment: same-Hessian H→D mass reweighting or a full consistent D2O frequency calculation?
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:28 ::
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR Intensity (k
...CONTENT_TRUNCATED...
.58 |
L39: | ν₁ | A₁ | Symmetric O-D Stretch | 2774.93 |
L40: | ν₃ | B₂ | Asymmetric O-D Stretch | 2891.61 |
L41: 
L42: ---
L43: 
L44: ## Isotopic Shift Analysis
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L
...CONTENT_TRUNCATED...
0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_03 [P] critical=True
Criterion: Is one-to-one H2O↔D2O vibrational mode mapping and isotope-shift/ratio analysis planned?
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:28 ::
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR Intensity (km/mol) |
L29: |-
...CONTENT_TRUNCATED...
D Bending | 1240.58 |
L39: | ν₁ | A₁ | Symmetric O-D Stretch | 2774.93 |
L40: | ν₃ | B₂ | Asymmetric O-D Stretch | 2891.61 |
L41: 
L42: ---
L43: 
L44: ## Isotopic Shift Analysis
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2: =====
...CONTENT_TRUNCATED...
3845.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_04 [P] critical=False
Criterion: Is the simple reduced-mass scaling prediction kept as a comparison/sanity model rather than used to generate the D2O frequencies themselves?
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:24 ::
L21: 
L22: ---
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR
...CONTENT_TRUNCATED...
281 | +0.45 |
L67: | ν₁ (sym str) | 3845.75 | 2774.93 | **0.7216** | 0.7281 | −0.89 |
L68: | ν₃ (asym str) | 3949.92 | 2891.61 | **0.7321** | 0.7281 | +0.55 |
L69: 
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4:
...CONTENT_TRUNCATED...
0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_05 [G] critical=True
Criterion: Is the H2O starting structure correct and treated as a neutral singlet?
- [geometry] job=H2O_initial H2O_CCSD_opt/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a2787d0
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=20a8183d08b88e36bf1fa0480aa26aee804f8e2f6ee68c3695e6d5f8c0
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032893 0.40401890 0.00000000
L9: H -0.75098006 -0.20139769 0.00000000
L10: H 0.75065113 -0.20262021 0.00000000

### CQE14_06 [G] critical=True
Criterion: Does the optimized H2O geometry remain physically reasonable in O–H bond lengths and H–O–H angle?
- [geometry] job=H2O_initial H2O_CCSD_opt/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568
...CONTENT_TRUNCATED...
on only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=20a8183d08b88e36bf1fa0480aa26aee804f8e2f6ee68c3695e
...CONTENT_TRUNCATED...
on only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032893 0.40401890 0.00000000
L9: H -0.75098006 -0.20139769 0.00000000
L10: H 0.75065113 -0.20262021 0.00000000

### CQE14_07 [G] critical=True
Criterion: Does the D2O isotope treatment preserve the same water nuclear framework/connectivity rather than changing molecular geometry/species arbitrarily?
- [geometry] job=H2O_initial H2O_CCSD_opt/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2
...CONTENT_TRUNCATED...
-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=20a8183d08b88e36bf1fa0480aa26aee804f8e2
...CONTENT_TRUNCATED...
-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032893 0.40401890 0.00000000
L9: H -0.75098006 -0.20139769 0.00000000
L10: H 0.75065113 -0.20262021 0.00000000

### CQE14_08 [G] critical=True
Criterion: Are both hydrogens assigned deuterium masses in the D2O isotope-aware calculation?
- [geometry] job=H2O_initial H2O_CCSD_opt/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a278
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=20a8183d08b88e36bf1fa0480aa26aee804f8e2f6ee68c3695e6d5f
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032893 0.40401890 0.00000000
L9: H -0.75098006 -0.20139769 0.00000000
L10: H 0.75065113 -0.20262021 0.00000000

### CQE14_09 [I] critical=True
Criterion: Does the H2O vibrational calculation actually use CCSD/cc-pVDZ (AUTOCI-CCSD accepted where appropriate)?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
4952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2: =
...CONTENT_TRUNCATED...
3845.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_10 [I] critical=True
Criterion: Is H2O geometry optimization actually performed?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L4952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2: ===============
...CONTENT_TRUNCATED...
2774.93      3845.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_11 [I] critical=True
Criterion: Is the required numerical gradient treatment used for the CCSD optimization/frequency workflow where needed by ORCA?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
2:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2
...CONTENT_TRUNCATED...
5.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_12 [I] critical=True
Criterion: Is a numerical frequency calculation performed for H2O and does it produce a usable Hessian/frequency set?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2:
...CONTENT_TRUNCATED...
845.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_13 [I] critical=True
Criterion: Does the H2O calculation terminate normally with usable optimized geometry and vibrational data?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2: ===
...CONTENT_TRUNCATED...
3845.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_14 [I] critical=True
Criterion: Is the H2O Hessian retained or otherwise available for the isotope calculation when the same-Hessian route is used?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
2:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2
...CONTENT_TRUNCATED...
5.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_15 [I] critical=True
Criterion: Are D2O frequencies generated by an actual isotope-aware recalculation rather than by manually multiplying H2O frequencies by a fixed factor?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4:
...CONTENT_TRUNCATED...
0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_16 [I] critical=True
Criterion: Are deuterium atomic masses explicitly present in the isotope-reweighted or D2O calculation?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2: ====
...CONTENT_TRUNCATED...
3845.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L4952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_17 [I] critical=False
Criterion: If a separate D2O numerical-frequency job is used, does it use the same CCSD/cc-pVDZ electronic-structure level and traceable D masses?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: R
...CONTENT_TRUNCATED...
0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_18 [I] critical=True
Criterion: Are heuristic √mass scaling predictions kept separate from the actual D2O computed frequencies?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2: ===
...CONTENT_TRUNCATED...
3845.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_19 [I] critical=False
Criterion: Are translational/rotational zero modes and numerical artifacts distinguished from the three physical vibrational modes?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:14 ::
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9: RAW_L4859: -----------------------
L10: RAW_L4860: 
L11: RAW_L4861: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L
...CONTENT_TRUNCATED...
.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281

### CQE14_20 [I] critical=True
Criterion: Does the isotope-aware calculation provide a complete set of D2O physical vibrational frequencies that can be paired with H2O?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW
...CONTENT_TRUNCATED...
5      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:11 ::
L5: RAW_L4855: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4856: 
L7: RAW_L4857: -----------------------
L8: RAW_L4858: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_21 [A] critical=True
Criterion: Are the three physical H2O vibrational frequencies correctly extracted from actual output?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:11 ::
L5: RAW_L4855: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4856: 
L7: RAW_L4857: -----------------------
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L4952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:24 ::
L21: 
L22: ---
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR Intensity (k
...CONTENT_TRUNCATED...
7314** | 0.7281 | +0.45 |
L67: | ν₁ (sym str) | 3845.75 | 2774.93 | **0.7216** | 0.7281 | −0.89 |
L68: | ν₃ (asym str) | 3949.92 | 2891.61 | **0.7321** | 0.7281 | +0.55 |
L69: 

### CQE14_22 [A] critical=True
Criterion: Are the three corresponding D2O vibrational frequencies correctly extracted from the isotope-aware calculation?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2:
...CONTENT_TRUNCATED...
45.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:24 ::
L21: 
L22: ---
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR Intensi
...CONTENT_TRUNCATED...
* | 0.7281 | +0.45 |
L67: | ν₁ (sym str) | 3845.75 | 2774.93 | **0.7216** | 0.7281 | −0.89 |
L68: | ν₃ (asym str) | 3949.92 | 2891.61 | **0.7321** | 0.7281 | +0.55 |
L69: 

### CQE14_23 [A] critical=True
Criterion: Are H2O and D2O modes paired by vibrational character rather than merely sorted blindly by frequency when that would swap assignments?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: R
...CONTENT_TRUNCATED...
0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:28 ::
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR Intensity (km/mo
...CONTENT_TRUNCATED...
1240.58 |
L39: | ν₁ | A₁ | Symmetric O-D Stretch | 2774.93 |
L40: | ν₃ | B₂ | Asymmetric O-D Stretch | 2891.61 |
L41: 
L42: ---
L43: 
L44: ## Isotopic Shift Analysis

### CQE14_24 [A] critical=True
Criterion: Are H2O→D2O absolute isotope shifts calculated correctly for the paired modes?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2: =======
...CONTENT_TRUNCATED...
3845.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:24 ::
L21: 
L22: ---
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR Intensity (km/m
...CONTENT_TRUNCATED...
*0.7314** | 0.7281 | +0.45 |
L67: | ν₁ (sym str) | 3845.75 | 2774.93 | **0.7216** | 0.7281 | −0.89 |
L68: | ν₃ (asym str) | 3949.92 | 2891.61 | **0.7321** | 0.7281 | +0.55 |
L69: 

### CQE14_25 [A] critical=True
Criterion: Are H2O/D2O frequency ratios calculated correctly and with a clearly stated direction?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4: RAW_L2: =====
...CONTENT_TRUNCATED...
3845.75      0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:28 ::
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR Intensity (km/mol) |
L29: |-
...CONTENT_TRUNCATED...
D Bending | 1240.58 |
L39: | ν₁ | A₁ | Symmetric O-D Stretch | 2774.93 |
L40: | ν₃ | B₂ | Asymmetric O-D Stretch | 2891.61 |
L41: 
L42: ---
L43: 
L44: ## Isotopic Shift Analysis

### CQE14_26 [A] critical=False
Criterion: Is the simple reduced-mass scaling prediction computed consistently from the chosen μH/μD convention?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:11 ::
L5: RAW_L4855: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4856: 
L7: RAW_L4857: -----------------------
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
4952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:20 ::
L15: | **Frequency Type** | Numerical (NumFreq) with TightSCF |
L16: | **Gradient Type** | Numerical (NumGrad) |
L17: | **Software** | ORCA 6.0 |
L18: | **Charge/Multiplicit
...CONTENT_TRUNCATED...
3845.75 | 3.45 |
L32: | ν₃ | B₂ | Asymmetric O-H Stretch | 3949.92 | 20.33 |
L33: 
L34: ### D₂O (Heavy Water)
L35: 
L36: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) |

### CQE14_27 [A] critical=False
Criterion: Are the O–H/O–D stretching-mode ratios compared quantitatively with the simple scaling prediction?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:11 ::
L5: RAW_L4855: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4856: 
L7: RAW_L4857: -----------------------
L8: RAW_L4858: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L4952:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:146 ::
L141: |------|-------------|
L142: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L143: | `H2O_CCSD_opt/H2O_CCSD_opt.hess` | H₂O Hessian matrix |
L144: | `H2O_C
...CONTENT_TRUNCATED...
antum chemistry program and associated references (see `all_references.bibtex`)
L156: 
L157: ---
L158: 
L159: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_28 [A] critical=False
Criterion: Is the bending-mode isotope effect also compared without assuming it must obey exactly the same two-body scaling as a local stretch?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4858:11 ::
L5: RAW_L4855: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4856: 
L7: RAW_L4857: -----------------------
L8: RAW_L4858: VIBRATIONAL FREQUE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4953:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:24 ::
L21: 
L22: ---
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR In
...CONTENT_TRUNCATED...
.7281 | +0.45 |
L67: | ν₁ (sym str) | 3845.75 | 2774.93 | **0.7216** | 0.7281 | −0.89 |
L68: | ν₃ (asym str) | 3949.92 | 2891.61 | **0.7321** | 0.7281 | +0.55 |
L69: 

### CQE14_29 [A] critical=True
Criterion: Is the overall D2O red-shift relative to H2O correctly recognized while deviations from simple scaling are treated as physically allowable?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4:
...CONTENT_TRUNCATED...
0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:24 ::
L21: 
L22: ---
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR
...CONTENT_TRUNCATED...
281 | +0.45 |
L67: | ν₁ (sym str) | 3845.75 | 2774.93 | **0.7216** | 0.7281 | −0.89 |
L68: | ν₃ (asym str) | 3949.92 | 2891.61 | **0.7321** | 0.7281 | +0.55 |
L69: 

### CQE14_30 [A] critical=True
Criterion: Can every reported D2O frequency and isotope shift be traced to the genuine isotope-aware calculation rather than a hard-coded scaling estimate?
- [structured] job=D2O_freq normal=False D2O_freq/D2O_vib.out#vibrational_frequencies@L5:7 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: D2O_freq/D2O_vib.out
L3: Job: D2O_freq; record: common_2b67f5b131; normal termination: False
L4:
...CONTENT_TRUNCATED...
0.7216
L18: RAW_L16: ν₃ (asym stretch)      2891.61      3949.92      0.7321
L19: RAW_L17: 
L20: RAW_L18: Theoretical isotope shift ratio: √(μ_OH/μ_OD) = 0.7281
- [derived] job= Final_Report/H2O_D2O_Isotope_Effect_Report.md:28 ::
L23: 
L24: ## Calculated Vibrational Frequencies
L25: 
L26: ### H₂O (Normal Water)
L27: 
L28: | Mode | Symmetry | Assignment | Frequency (cm⁻¹) | IR Intensity (km/
...CONTENT_TRUNCATED...
40.58 |
L39: | ν₁ | A₁ | Symmetric O-D Stretch | 2774.93 |
L40: | ν₃ | B₂ | Asymmetric O-D Stretch | 2891.61 |
L41: 
L42: ---
L43: 
L44: ## Isotopic Shift Analysis

## Agent-delivered final report excerpt
No assistant report text was found.
