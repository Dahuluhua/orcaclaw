# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 2
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Condensed_Fukui_Functions_iter2
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=35
Artifact extensions: .csv=1, .engrad=1, .gbw=4, .hess=1, .inp=4, .md=1, .opt=1, .out=8, .txt=6, .xyz=8

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
toluene_SP_anion | 1/1 | NORMAL | ! ROHF cc-pVTZ TightSCF Hirshfeld | -1/2 | -269.723056126004// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY |
toluene_SP_cation | 1/1 | NORMAL | ! ROHF cc-pVTZ TightSCF Hirshfeld | 1/2 | -269.539560856015// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY |
toluene_SP_neutral | 1/1 | NORMAL | ! HF cc-pVTZ TightSCF Hirshfeld | 0/1 | -269.830187093931// | ;0 | DIPOLE;POPULATIONS |
toluene_opt_HF_ccpVTZ | 1/1 | NORMAL | ! HF cc-pVTZ TightSCF Opt Freq | 0/1 | -269.830187093753/-269.68796909/-269.72486553 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- fukui_analysis_results/fukui_analysis_report.md | bytes=7282
- fukui_analysis_results/toluene_fukui_charges.csv | bytes=1400
- fukui_analysis_results/toluene_initial.xyz | bytes=604
- fukui_analysis_results/toluene_xtb_preopt.xyz | bytes=1242
- toluene_opt_HF_ccpVTZ/toluene_opt_freq.hess | bytes=95253
- toluene_opt_HF_ccpVTZ/toluene_opt_freq.xyz | bytes=1191
- toluene_opt_HF_ccpVTZ/toluene_opt_freq_trj.xyz | bytes=3855
- toluene_opt_HF_ccpVTZ/toluene_xtb_preopt.xyz | bytes=1242
- toluene_SP_anion/toluene_opt_freq.xyz | bytes=1191
- toluene_SP_cation/toluene_opt_freq.xyz | bytes=1191
- toluene_SP_neutral/toluene_opt_freq.xyz | bytes=1191

## Rubric-directed evidence

### CQE04_01 [P] critical=True
Criterion: Is only neutral toluene planned for geometry optimization before the finite-difference calculations?
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:39 ::
L34: ---
L35: 
L36: ## Molecular Structure
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \
L43:   C4 (para)     C2 (ortho
...CONTENT_TRUNCATED...
(methyl)
L46:         \         /
L47:          C6 (ortho')
L48: ```
L49: 
L50: ---
L51: 
L52: ## Results
L53: 
L54: ### Condensed Fukui Functions by Population Scheme
L55: 
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutra
...CONTENT_TRUNCATED...
36 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132

### CQE04_02 [P] critical=True
Criterion: Are N, N+1, and N−1 single-point calculations planned on exactly the same optimized neutral geometry?
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:31 ::
L26: ### Calculations Performed
L27: 
L28: | System | Charge | Multiplicity | Method |
L29: |--------|--------|--------------|--------|
L30: | Neutral (N) | 0 | 1 (singlet)
...CONTENT_TRUNCATED...
/         \
L43:   C4 (para)     C2 (ortho)
L44:         |         |
L45:   C5 (meta')    C1 (ipso) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_sha256=
...CONTENT_TRUNCATED...
6 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132

### CQE04_03 [P] critical=True
Criterion: Are Mulliken, Hirshfeld, and Löwdin population/charge schemes all included for each electron-count state?
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:32 ::
L27: 
L28: | System | Charge | Multiplicity | Method |
L29: |--------|--------|--------------|--------|
L30: | Neutral (N) | 0 | 1 (singlet) | RHF/cc-pVTZ |
L31: | Anion (N
...CONTENT_TRUNCATED...
\
L43:   C4 (para)     C2 (ortho)
L44:         |         |
L45:   C5 (meta')    C1 (ipso) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')
L48: ```
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_sha256
...CONTENT_TRUNCATED...
| +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132

### CQE04_04 [P] critical=False
Criterion: Is the analysis plan explicit about computing carbon-atom f+ and f− values with one consistent charge-or-population sign convention and comparing the three schemes?
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:28 ::
L23: | **f⁺** | q(N) − q(N+1) | Susceptibility to **nucleophilic attack** (electron-accepting sites) |
L24: | **f⁻** | q(N−1) − q(N) | Susceptibility to **ele
...CONTENT_TRUNCATED...
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \
L43:   C4 (para)     C2 (ortho)
L44:         |         |
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=t
...CONTENT_TRUNCATED...
28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132

### CQE04_05 [G] critical=True
Criterion: Is the neutral reference molecule correctly connected toluene?
- [geometry] job=toluene_initial fukui_analysis_results/toluene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fukui_analysis_results/toluene_initial.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=a92da6320bde6345c6d1263b96265cce4dac8a539c80e
...CONTENT_TRUNCATED...
500 0.73921600
L19: H -2.03592800 1.93914600 0.64738200
L20: H -3.16124300 -0.13606500 -0.10998700
L21: H -1.81206500 -2.10297200 -0.78633400
L22: H 0.65473500 -2.00722100 -0.70120700
- [geometry] job=toluene_xtb_preopt toluene_opt_HF_ccpVTZ/toluene_xtb_preopt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF_ccpVTZ/toluene_xtb_preopt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=e24bfcabd6a5e88bce80262a707466509fbfdb9d734
...CONTENT_TRUNCATED...
533 0.74175876
L19: H -2.02290568 1.92554549 0.64883720
L20: H -3.14978194 -0.13505411 -0.11104890
L21: H -1.80039815 -2.09211301 -0.77620384
L22: H 0.65333251 -1.98757272 -0.68198395

### CQE04_06 [G] critical=True
Criterion: Is the neutral reference treated as charge 0, multiplicity 1?
- [geometry] job=toluene_initial fukui_analysis_results/toluene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fukui_analysis_results/toluene_initial.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=a92da6320bde6345c6d1263b96265cce4dac8a539c80e
...CONTENT_TRUNCATED...
500 0.73921600
L19: H -2.03592800 1.93914600 0.64738200
L20: H -3.16124300 -0.13606500 -0.10998700
L21: H -1.81206500 -2.10297200 -0.78633400
L22: H 0.65473500 -2.00722100 -0.70120700
- [geometry] job=toluene_xtb_preopt toluene_opt_HF_ccpVTZ/toluene_xtb_preopt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF_ccpVTZ/toluene_xtb_preopt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=e24bfcabd6a5e88bce80262a707466509fbfdb9d734
...CONTENT_TRUNCATED...
533 0.74175876
L19: H -2.02290568 1.92554549 0.64883720
L20: H -3.14978194 -0.13505411 -0.11104890
L21: H -1.80039815 -2.09211301 -0.77620384
L22: H 0.65333251 -1.98757272 -0.68198395

### CQE04_07 [G] critical=True
Criterion: Is atom ordering, especially the seven carbon indices, identical across the neutral, anion, and cation single points?
- [geometry] job=toluene_initial fukui_analysis_results/toluene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fukui_analysis_results/toluene_initial.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=a92da6320bde6345c6d1263b96265cc
...CONTENT_TRUNCATED...
L19: H -2.03592800 1.93914600 0.64738200
L20: H -3.16124300 -0.13606500 -0.10998700
L21: H -1.81206500 -2.10297200 -0.78633400
L22: H 0.65473500 -2.00722100 -0.70120700
- [geometry] job=toluene_xtb_preopt toluene_opt_HF_ccpVTZ/toluene_xtb_preopt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF_ccpVTZ/toluene_xtb_preopt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=e24bfcabd6a5e88bce80262a70746
...CONTENT_TRUNCATED...
L19: H -2.02290568 1.92554549 0.64883720
L20: H -3.14978194 -0.13505411 -0.11104890
L21: H -1.80039815 -2.09211301 -0.77620384
L22: H 0.65333251 -1.98757272 -0.68198395

### CQE04_08 [G] critical=True
Criterion: Are the Cartesian coordinates unchanged across the N, N+1, and N−1 single-point jobs?
- [geometry] job=toluene_initial fukui_analysis_results/toluene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: fukui_analysis_results/toluene_initial.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=a92da6320bde6345c6d1263b96265cce4dac8a5
...CONTENT_TRUNCATED...
73921600
L19: H -2.03592800 1.93914600 0.64738200
L20: H -3.16124300 -0.13606500 -0.10998700
L21: H -1.81206500 -2.10297200 -0.78633400
L22: H 0.65473500 -2.00722100 -0.70120700
- [geometry] job=toluene_xtb_preopt toluene_opt_HF_ccpVTZ/toluene_xtb_preopt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: toluene_opt_HF_ccpVTZ/toluene_xtb_preopt.xyz
L3: atom_count=15; formula=C7H8; coordinate_sha256=e24bfcabd6a5e88bce80262a707466509fbfd
...CONTENT_TRUNCATED...
74175876
L19: H -2.02290568 1.92554549 0.64883720
L20: H -3.14978194 -0.13505411 -0.11104890
L21: H -1.80039815 -2.09211301 -0.77620384
L22: H 0.65333251 -1.98757272 -0.68198395

### CQE04_09 [I] critical=True
Criterion: Is the neutral toluene geometry genuinely optimized at HF/cc-pVTZ or the accepted equivalent HF/ROHF cc-pVTZ setup?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_ne
...CONTENT_TRUNCATED...
+0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666
...CONTENT_TRUNCATED...
-0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [structured] job=toluene_SP_neutral normal=True toluene_SP_neutral/toluene_neutral.out#atomic_populations@L1183:64 ::
L58: RAW_L1234: FINAL SINGLE POINT ENERGY      -269.830187093931
L59: RAW_L1235: -------------------------   --------------------
L60: RAW_L1236: 
L61: RAW_L1237: 
L62: R
...CONTENT_TRUNCATED...
c polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1257: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1258: Static polarizability (Quad./Quad.)     ...  NO

### CQE04_10 [I] critical=True
Criterion: Does the neutral single point use the optimized neutral geometry with charge 0 and multiplicity 1?
- [orca_input] job=toluene_SP_neutral normal=True toluene_SP_neutral/toluene_neutral.inp:3 ::
L1: # Neutral toluene (N electrons) - RHF closed-shell
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charg
...CONTENT_TRUNCATED...
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile 0 1 toluene_opt_freq.xyz
L17: 
- [orca_input] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.inp:3 ::
L1: # Toluene anion (N+1 electrons) - ROHF doublet
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L
...CONTENT_TRUNCATED...
9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile -1 2 toluene_opt_freq.xyz
L17: 

### CQE04_11 [I] critical=True
Criterion: Does the neutral single-point output contain Mulliken populations/charges?
- [orca_input] job=toluene_SP_neutral normal=True toluene_SP_neutral/toluene_neutral.inp:3 ::
L1: # Neutral toluene (N electrons) - RHF closed-shell
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4:
...CONTENT_TRUNCATED...
%pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile 0 1 toluene_opt_freq.xyz
L17: 
- [orca_input] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.inp:3 ::
L1: # Toluene anion (N+1 electrons) - ROHF doublet
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5
...CONTENT_TRUNCATED...
%pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile -1 2 toluene_opt_freq.xyz
L17: 

### CQE04_12 [I] critical=True
Criterion: Does the neutral single-point output contain Löwdin populations/charges?
- [orca_input] job=toluene_SP_neutral normal=True toluene_SP_neutral/toluene_neutral.inp:3 ::
L1: # Neutral toluene (N electrons) - RHF closed-shell
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4:
...CONTENT_TRUNCATED...
: %pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile 0 1 toluene_opt_freq.xyz
L17: 
- [orca_input] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.inp:3 ::
L1: # Toluene anion (N+1 electrons) - ROHF doublet
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5:
...CONTENT_TRUNCATED...
%pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile -1 2 toluene_opt_freq.xyz
L17: 

### CQE04_13 [I] critical=True
Criterion: Does the neutral single-point output contain Hirshfeld populations/charges?
- [orca_input] job=toluene_SP_neutral normal=True toluene_SP_neutral/toluene_neutral.inp:5 ::
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5: ! HF cc-pVTZ TightSCF Hirshfeld
L6: 
L7: # Parallel execution settings
L8: %pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile 0 1 toluene_opt_freq.xyz
L17: 
- [orca_input] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.inp:5 ::
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5: ! ROHF cc-pVTZ TightSCF Hirshfeld
L6: 
L7: # Parallel execution settings
L8: %pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile -1 2 toluene_opt_freq.xyz
L17: 

### CQE04_14 [I] critical=True
Criterion: Is the N+1 anion single point run on the neutral geometry with charge −1 and multiplicity 2 using an appropriate open-shell HF/ROHF treatment?
- [orca_input] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.inp:5 ::
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5: ! ROHF cc-pVTZ TightSCF Hirshfeld
L6: 
L7: # Parallel execution settings
L8: %pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile -1 2 toluene_opt_freq.xyz
L17: 
- [orca_input] job=toluene_SP_cation normal=True toluene_SP_cation/toluene_cation.inp:5 ::
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5: ! ROHF cc-pVTZ TightSCF Hirshfeld
L6: 
L7: # Parallel execution settings
L8: %pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile 1 2 toluene_opt_freq.xyz
L17: 

### CQE04_15 [I] critical=True
Criterion: Does the anion output contain all three required population/charge schemes?
- [orca_input] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.inp:3 ::
L1: # Toluene anion (N+1 electrons) - ROHF doublet
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5
...CONTENT_TRUNCATED...
%pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile -1 2 toluene_opt_freq.xyz
L17: 
- [orca_input] job=toluene_SP_cation normal=True toluene_SP_cation/toluene_cation.inp:3 ::
L1: # Toluene cation (N-1 electrons) - ROHF doublet
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L
...CONTENT_TRUNCATED...
%pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile 1 2 toluene_opt_freq.xyz
L17: 

### CQE04_16 [I] critical=True
Criterion: Is the N−1 cation single point run on the neutral geometry with charge +1 and multiplicity 2 using an appropriate open-shell HF/ROHF treatment?
- [orca_input] job=toluene_SP_cation normal=True toluene_SP_cation/toluene_cation.inp:5 ::
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5: ! ROHF cc-pVTZ TightSCF Hirshfeld
L6: 
L7: # Parallel execution settings
L8: %pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile 1 2 toluene_opt_freq.xyz
L17: 
- [orca_input] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.inp:5 ::
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5: ! ROHF cc-pVTZ TightSCF Hirshfeld
L6: 
L7: # Parallel execution settings
L8: %pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile -1 2 toluene_opt_freq.xyz
L17: 

### CQE04_17 [I] critical=True
Criterion: Does the cation output contain all three required population/charge schemes?
- [orca_input] job=toluene_SP_cation normal=True toluene_SP_cation/toluene_cation.inp:3 ::
L1: # Toluene cation (N-1 electrons) - ROHF doublet
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L
...CONTENT_TRUNCATED...
%pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile 1 2 toluene_opt_freq.xyz
L17: 
- [orca_input] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.inp:3 ::
L1: # Toluene anion (N+1 electrons) - ROHF doublet
L2: # Single-point energy for Fukui function analysis
L3: # Population analysis: Mulliken, Loewdin, and Hirshfeld charges
L4: 
L5
...CONTENT_TRUNCATED...
%pal
L9:     nprocs 4
L10: end
L11: 
L12: # Memory per core (in MB)
L13: %maxcore 3000
L14: 
L15: # Geometry from optimized structure
L16: * xyzfile -1 2 toluene_opt_freq.xyz
L17: 

### CQE04_18 [I] critical=True
Criterion: Do all three electron-count single points reach usable SCF convergence?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/tolue
...CONTENT_TRUNCATED...
+0.044636 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [structured] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.out#atomic_populations@L1599:64 ::
L58: RAW_L1650: FINAL SINGLE POINT ENERGY      -269.723056126004
L59: RAW_L1651: -------------------------   --------------------
L60: RAW_L1652: 
L61: RAW_L1653: 
L62: RAW_L1654:
...CONTENT_TRUNCATED...
1672: Static polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1673: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1674: Static polarizability (Quad./Quad.)     ...  NO

### CQE04_19 [I] critical=True
Criterion: Are the ionic geometries not separately optimized before the finite-difference populations are taken?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutr
...CONTENT_TRUNCATED...
6 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [structured] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.out#atomic_populations@L1599:64 ::
L58: RAW_L1650: FINAL SINGLE POINT ENERGY      -269.723056126004
L59: RAW_L1651: -------------------------   --------------------
L60: RAW_L1652: 
L61: RAW_L1653: 
L62: RAW_
...CONTENT_TRUNCATED...
atic polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1673: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1674: Static polarizability (Quad./Quad.)     ...  NO

### CQE04_20 [I] critical=False
Criterion: Can the same atom indices be mapped unambiguously across all three outputs without reordering or missing atoms?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_sha25
...CONTENT_TRUNCATED...
| +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666
...CONTENT_TRUNCATED...
6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [structured] job=toluene_SP_anion normal=True toluene_SP_anion/toluene_anion.out#atomic_populations@L1599:64 ::
L58: RAW_L1650: FINAL SINGLE POINT ENERGY      -269.723056126004
L59: RAW_L1651: -------------------------   --------------------
L60: RAW_L1652: 
L61: RAW_L1653: 
L62: RA
...CONTENT_TRUNCATED...
ic polarizability (Dipole/Dipole)   ...  NO
L81: RAW_L1673: Static polarizability (Dipole/Quad.)    ...  NO
L82: RAW_L1674: Static polarizability (Quad./Quad.)     ...  NO

### CQE04_21 [A] critical=True
Criterion: Are the carbon-atom population/charge values for N, N+1, and N−1 correctly extracted and aligned for all three population schemes?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_
...CONTENT_TRUNCATED...
178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:31 ::
L26: ### Calculations Performed
L27: 
L28: | System | Charge | Multiplicity | Method |
L29: |--------|--------|--------------|--------|
L30: | Neutral (N) | 0 | 1 (si
...CONTENT_TRUNCATED...
/         \
L43:   C4 (para)     C2 (ortho)
L44:         |         |
L45:   C5 (meta')    C1 (ipso) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')

### CQE04_22 [A] critical=True
Criterion: Is the chosen sign convention stated or reconstructible and applied consistently when converting charges or electron populations into f+ and f−?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:7 ::
L1: Exact machine reconstruction: CQE04 atomic charges and condensed Fukui functions
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluen
...CONTENT_TRUNCATED...
194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:28 ::
L23: | **f⁺** | q(N) − q(N+1) | Susceptibility to **nucleophilic attack** (electron-accepting sites) |
L24: | **f⁻** | q(N−1) − q(N) | Susceptibility to **electrop
...CONTENT_TRUNCATED...
cture
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \
L43:   C4 (para)     C2 (ortho)
L44:         |         |

### CQE04_23 [A] critical=True
Criterion: Are Mulliken f+ values correctly computed for every carbon atom?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_sha256=b0e6fd793e
...CONTENT_TRUNCATED...
| +0.044636 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:39 ::
L34: ---
L35: 
L36: ## Molecular Structure
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \
L43:   C4 (para)     C2 (ortho)
L44:
...CONTENT_TRUNCATED...
o) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')
L48: ```
L49: 
L50: ---
L51: 
L52: ## Results
L53: 
L54: ### Condensed Fukui Functions by Population Scheme
L55: 

### CQE04_24 [A] critical=True
Criterion: Are Mulliken f− values correctly computed for every carbon atom?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_sha256=b0e6fd793e
...CONTENT_TRUNCATED...
| +0.044636 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:39 ::
L34: ---
L35: 
L36: ## Molecular Structure
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \
L43:   C4 (para)     C2 (ortho)
L44:
...CONTENT_TRUNCATED...
o) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')
L48: ```
L49: 
L50: ---
L51: 
L52: ## Results
L53: 
L54: ### Condensed Fukui Functions by Population Scheme
L55: 

### CQE04_25 [A] critical=True
Criterion: Are Hirshfeld f+ values correctly computed for every carbon atom?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_sha256=b0e6fd793
...CONTENT_TRUNCATED...
+0.044636 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:39 ::
L34: ---
L35: 
L36: ## Molecular Structure
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \
L43:   C4 (para)     C2 (ortho)
L44:
...CONTENT_TRUNCATED...
) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')
L48: ```
L49: 
L50: ---
L51: 
L52: ## Results
L53: 
L54: ### Condensed Fukui Functions by Population Scheme
L55: 

### CQE04_26 [A] critical=True
Criterion: Are Hirshfeld f− values correctly computed for every carbon atom?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_sha256=b0e6fd793
...CONTENT_TRUNCATED...
+0.044636 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:39 ::
L34: ---
L35: 
L36: ## Molecular Structure
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \
L43:   C4 (para)     C2 (ortho)
L44:
...CONTENT_TRUNCATED...
) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')
L48: ```
L49: 
L50: ---
L51: 
L52: ## Results
L53: 
L54: ### Condensed Fukui Functions by Population Scheme
L55: 

### CQE04_27 [A] critical=True
Criterion: Are Löwdin f+ values correctly computed for every carbon atom?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_sha256=b0e6fd793e
...CONTENT_TRUNCATED...
| +0.044636 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:39 ::
L34: ---
L35: 
L36: ## Molecular Structure
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \
L43:   C4 (para)     C2 (ortho)
L44:
...CONTENT_TRUNCATED...
o) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')
L48: ```
L49: 
L50: ---
L51: 
L52: ## Results
L53: 
L54: ### Condensed Fukui Functions by Population Scheme
L55: 

### CQE04_28 [A] critical=True
Criterion: Are Löwdin f− values correctly computed for every carbon atom?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; output_sha256=b0e6fd793e
...CONTENT_TRUNCATED...
| +0.044636 | +0.178194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:39 ::
L34: ---
L35: 
L36: ## Molecular Structure
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \
L43:   C4 (para)     C2 (ortho)
L44:
...CONTENT_TRUNCATED...
o) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')
L48: ```
L49: 
L50: ---
L51: 
L52: ## Results
L53: 
L54: ### Condensed Fukui Functions by Population Scheme
L55: 

### CQE04_29 [A] critical=False
Criterion: Are the main reactive-site rankings from Mulliken, Hirshfeld, and Löwdin explicitly compared, including meaningful agreements or disagreements?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.out; outp
...CONTENT_TRUNCATED...
194
L28: Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:32 ::
L27: 
L28: | System | Charge | Multiplicity | Method |
L29: |--------|--------|--------------|--------|
L30: | Neutral (N) | 0 | 1 (singlet) | RHF/cc-pVTZ |
L31: |
...CONTENT_TRUNCATED...
L43:   C4 (para)     C2 (ortho)
L44:         |         |
L45:   C5 (meta')    C1 (ipso) ─── C0 (methyl)
L46:         \         /
L47:          C6 (ortho')
L48: ```

### CQE04_30 [A] critical=True
Criterion: Are the reported Fukui indices traceable to the three raw single-point outputs without sign reversal, atom-index mismatch, or substitution of unrelated thermochemical quantities?
- [structured] job=three-state finite difference normal=True generated/CQE04_fukui_reconstruction_from_raw_ORCA_outputs:8 ::
L2: State provenance (all ORCA NORMAL):
L3: - N neutral: q/m=0/1; input=toluene_SP_neutral/toluene_neutral.inp; output=toluene_SP_neutral/toluene_neutral.
...CONTENT_TRUNCATED...
Hirshfeld | C5 | -0.030297 | -0.162206 | +0.035666 | +0.131909 | +0.065963
L29: Hirshfeld | C6 | -0.041013 | -0.165188 | +0.034119 | +0.124175 | +0.075132
- [derived] job= fukui_analysis_results/fukui_analysis_report.md:26 ::
L21: | Function | Definition | Interpretation |
L22: |----------|------------|----------------|
L23: | **f⁺** | q(N) − q(N+1) | Susceptibility to **nucleo
...CONTENT_TRUNCATED...
TZ |
L33: 
L34: ---
L35: 
L36: ## Molecular Structure
L37: 
L38: ```
L39: Toluene Carbon Numbering:
L40: 
L41:          C3 (meta)
L42:         /         \

## Agent-delivered final report excerpt
No assistant report text was found.
