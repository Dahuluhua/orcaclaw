---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE04", "run_id": "2", "display_digest": "77b778bcb788f62f5031f3460e500154ddeb2f91467542f1cca19d01e58e1325", "source_bundle_digest": "59ddede1caf67f82d1c7260827be6468334a0242be3a8afa1412054ae9290f78", "source_index_digest": "be0bf1f22c300d3e7b345d91ba29b8e3eccc0d00f4252ac9fe740b5ac91cf876"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE04
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: condensed Fukui functions
Physical run: 2
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Condensed_Fukui_Functions_iter2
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

## Scientific evidence sections

### E001 — Neutral-toluene reference optimization plan for finite-difference calculations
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

### E002 — Common neutral-geometry planning for N, N+1, and N−1 single-point calculations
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

### E003 — Mulliken, Hirshfeld, and Löwdin population-analysis coverage across electron-count states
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

### E004 — Carbon-atom f+ and f− analysis plan, sign conventions, and three-scheme comparison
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

### E005 — Neutral toluene connectivity and reference-molecule identity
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

### E006 — Charge 0 and singlet multiplicity specifications for the neutral toluene reference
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

### E007 — Atom-order correspondence and seven-carbon indexing across neutral, anion, and cation single points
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

### E008 — Cartesian-coordinate comparison across N, N+1, and N−1 single-point jobs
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

### E009 — Neutral-toluene geometry-optimization evidence and HF/ROHF cc-pVTZ settings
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

### E010 — Neutral single-point geometry provenance, charge 0, and singlet multiplicity settings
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

### E011 — Neutral-toluene Mulliken populations and charges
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

### E012 — Neutral-toluene Löwdin populations and charges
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

### E013 — Neutral-toluene Hirshfeld populations and charges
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

### E014 — N+1 anion single-point geometry provenance, charge −1, doublet multiplicity, and open-shell HF/ROHF treatment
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

### E015 — Anion Mulliken, Hirshfeld, and Löwdin population and charge output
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

### E016 — N−1 cation single-point geometry provenance, charge +1, doublet multiplicity, and open-shell HF/ROHF treatment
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

### E017 — Cation Mulliken, Hirshfeld, and Löwdin population and charge output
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

### E018 — SCF convergence evidence across all three electron-count single points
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

### E019 — Ionic-geometry treatment and optimization history before finite-difference population analysis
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

### E020 — Atom-index mapping and atom-list completeness across the three outputs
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

### E021 — Carbon population and charge extraction and alignment across N, N+1, N−1 and the three population schemes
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

### E022 — Charge and electron-population sign conventions in f+ and f− derivation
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

### E023 — Carbon-by-carbon Mulliken f+ derivation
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

### E024 — Carbon-by-carbon Mulliken f− derivation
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

### E025 — Carbon-by-carbon Hirshfeld f+ derivation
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

### E026 — Carbon-by-carbon Hirshfeld f− derivation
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

### E027 — Carbon-by-carbon Löwdin f+ derivation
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

### E028 — Carbon-by-carbon Löwdin f− derivation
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

### E029 — Reactive-site rankings and cross-scheme comparison of Mulliken, Hirshfeld, and Löwdin indices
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

### E030 — Fukui-index provenance, sign handling, atom mapping, and source-quantity identification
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
