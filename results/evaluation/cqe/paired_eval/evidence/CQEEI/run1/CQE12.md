---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE12", "run_id": "1", "display_digest": "6da0b0b04ef872c129e092c1e6798599d258fd900c489702b8ff64a0e83a1371", "source_bundle_digest": "583b14c350bd4b843f817d132afe1ad28341a5bc69b5280961fcbbb6065dcd55", "source_index_digest": "c65e1137f41bd91601475143252dbcd4362690e32e1ebf94f6fb0a131bf873a6"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE12
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formaldehyde fluorescence rate
Physical run: 1
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_State_Kinetics_iter1
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=57
Artifact extensions: .engrad=2, .gbw=28, .hess=6, .inp=3, .md=1, .opt=2, .out=6, .txt=4, .xyz=5

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
formaldehyde_ESD_fluor | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP TightSCF ESD(FLUOR) | 0/1 | -114.354935137957// | ;0 | DIPOLE;ESD_FLUOR;POPULATIONS;SPIN_DENSITY;TDDFT |
formaldehyde_GS_opt | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP TightSCF Opt Freq | 0/1 | -114.503934688516/-114.47328018/-114.49808212 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
formaldehyde_S1_opt | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP TightSCF Opt NumFreq | 0/1 | -114.364380341816/-114.33689374/-114.36283129 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT;THERMOCHEMISTRY |

## High-value scientific sidecars
- formaldehyde_fluorescence/fluorescence_report.md | bytes=8220
- formaldehyde_fluorescence/formaldehyde.xyz | bytes=163
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.ES.hess | bytes=5930
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.GS.hess | bytes=15177
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_GS_opt.hess | bytes=10361
- formaldehyde_fluorescence/formaldehyde_ESD
...CONTENT_TRUNCATED...
e_GS_opt/formaldehyde_GS_opt.hess | bytes=10361
- formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.xyz | bytes=368
- formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt_trj.xyz | bytes=1536
- formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.hess | bytes=10361
- formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.xyz | bytes=368
- formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt_trj.xyz | bytes=5120

## Scientific evidence sections

### E001 — Formaldehyde ground-state geometry and Hessian workflow
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|--------
...CONTENT_TRUNCATED...
)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; record: common_0899822cc5; normal termination: True
L
...CONTENT_TRUNCATED...
re the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 

### E002 — S1 geometry, Hessian, and electronic-state tracking workflow
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|-----------|---
...CONTENT_TRUNCATED...
0.086 Å)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out
L3: Job: formaldehyde_S1_opt; record: common_e613853502; normal termination: True
L4: Mach
...CONTENT_TRUNCATED...
ed are the standard statistical mechanics
L101: RAW_L18429:       equations for an ideal gas
L102: RAW_L18430:   (5) All vibrations are strictly harmonic
L103: RAW_L18431: 

### E003 — Hessian-based vibronic fluorescence-rate methodology
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|------
...CONTENT_TRUNCATED...
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; record: common_0899822cc5; normal termination: True
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 

### E004 — Gas-phase CAM-B3LYP/def2-TZVP fluorescence model
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|-----------
...CONTENT_TRUNCATED...
6 Å)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; r
...CONTENT_TRUNCATED...
d are the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 

### E005 — Formaldehyde connectivity, charge, and multiplicity
- [geometry] job=formaldehyde formaldehyde_fluorescence/formaldehyde.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=fed63a7796d820492f17e9485346b20a9a96455954abf8
...CONTENT_TRUNCATED...
A
L7: Coordinates:
L8: C -0.03304700 0.00475000 -0.10612900
L9: O 1.16064900 -0.16681500 0.07477200
L10: H -0.61823100 -0.75176000 -0.61721800
L11: H -0.50937200 0.91382500 0.24409100
- [geometry] job=formaldehyde_GS_opt formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=6b32dcf5ff8ccfacba2
...CONTENT_TRUNCATED...
A
L7: Coordinates:
L8: C -0.00635778 0.00090883 -0.10208269
L9: O 1.16314588 -0.16716809 0.07515197
L10: H -0.63278639 -0.74902219 -0.61910078
L11: H -0.52400271 0.91528146 0.24154750

### E006 — S0 molecular structure and state assignment
- [geometry] job=formaldehyde_GS_opt formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=6b32dcf5ff
...CONTENT_TRUNCATED...
rdinates:
L8: C -0.00635778 0.00090883 -0.10208269
L9: O 1.16314588 -0.16716809 0.07515197
L10: H -0.63278639 -0.74902219 -0.61910078
L11: H -0.52400271 0.91528146 0.24154750
- [geometry] job=formaldehyde formaldehyde_fluorescence/formaldehyde.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=fed63a7796d820492f17e9485346b20a9a964
...CONTENT_TRUNCATED...
rdinates:
L8: C -0.03304700 0.00475000 -0.10612900
L9: O 1.16064900 -0.16681500 0.07477200
L10: H -0.61823100 -0.75176000 -0.61721800
L11: H -0.50937200 0.91382500 0.24409100

### E007 — Ground-state stationary-point vibrational characterization
- [geometry] job=formaldehyde_GS_opt formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=6b32dcf5ff8ccfa
...CONTENT_TRUNCATED...
: Coordinates:
L8: C -0.00635778 0.00090883 -0.10208269
L9: O 1.16314588 -0.16716809 0.07515197
L10: H -0.63278639 -0.74902219 -0.61910078
L11: H -0.52400271 0.91528146 0.24154750
- [geometry] job=formaldehyde formaldehyde_fluorescence/formaldehyde.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=fed63a7796d820492f17e9485346b20a9a96455954
...CONTENT_TRUNCATED...
: Coordinates:
L8: C -0.03304700 0.00475000 -0.10612900
L9: O 1.16064900 -0.16681500 0.07477200
L10: H -0.61823100 -0.75176000 -0.61721800
L11: H -0.50937200 0.91382500 0.24409100

### E008 — S1 geometry, state assignment, and planar-saddle diagnostics
- [geometry] job=formaldehyde_S1_opt formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha
...CONTENT_TRUNCATED...
C -0.07439526 -0.04900807 0.00301807
L9: O 1.20152210 -0.15508368 0.04691787
L10: H -0.61791935 -0.72970011 -0.65731604
L11: H -0.50920850 0.93379186 0.20289610
- [geometry] job=formaldehyde_S1_opt_trj formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt_trj.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt_trj.xyz
L3: atom_count=4; formula=CH2O; coordinate
...CONTENT_TRUNCATED...
C -0.00635800 0.00090900 -0.10208300
L9: O 1.16314600 -0.16716800 0.07515200
L10: H -0.63278600 -0.74902200 -0.61910100
L11: H -0.52400300 0.91528100 0.24154700

### E009 — S0 CAM-B3LYP/def2-TZVP optimization records
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:14 ::
L8: RAW_L3909: VIBRATIONAL FREQUENCIES
L9: RAW_L3910: -----------------------
L10: RAW_L3911: 
L11: RAW_L3912: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RA
...CONTENT_TRUNCATED...
ll equations used are the standard statistical mechanics
L101: RAW_L4002:
...CONTENT_TRUNCATED...
tured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:14 ::
L8: RAW_L18336: VIBRATIONAL FREQUENCIES
L9: RAW_L18337: -----------------------
L10: RAW_L18338: 
L11: RAW_L18339: Scaling factor for frequencies =  1.000000000  (already applied!)
L12
...CONTENT_TRUNCATED...
equations used are the standard statistical mechanics
L101: RAW_L18429:       equations for an ideal gas
L102: RAW_L18430:   (5) All vibrations are strictly harmonic
L103: RAW_L18431: 

### E010 — S0 frequency calculations and Hessian artifacts
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:14 ::
L8: RAW_L3909: VIBRATIONAL FREQUENCIES
L9: RAW_L3910: -----------------------
L10: RAW_L3911: 
L11: RAW_L3912: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
ons used are the standard statistical mechanics
L1
...CONTENT_TRUNCATED...
AW_L4004: 
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:14 ::
L8: RAW_L18336: VIBRATIONAL FREQUENCIES
L9: RAW_L18337: -----------------------
L10: RAW_L18338: 
L11: RAW_L18339: Scaling factor for frequencies =  1.000000000  (already appl
...CONTENT_TRUNCATED...
used are the standard statistical mechanics
L101: RAW_L18429:       equations for an ideal gas
L102: RAW_L18430:   (5) All vibrations are strictly harmonic
L103: RAW_L18431: 

### E011 — S0 imaginary modes and minimum characterization
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:14 ::
L8: RAW_L3909: VIBRATIONAL FREQUENCIES
L9: RAW_L3910: -----------------------
L10: RAW_L3911: 
L11: RAW_L3912: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
tions used are the standard statistical mechanics
L101: R
...CONTENT_TRUNCATED...
004: 
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:14 ::
L8: RAW_L18336: VIBRATIONAL FREQUENCIES
L9: RAW_L18337: -----------------------
L10: RAW_L18338: 
L11: RAW_L18339: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
ns used are the standard statistical mechanics
L101: RAW_L18429:       equations for an ideal gas
L102: RAW_L18430:   (5) All vibrations are strictly harmonic
L103: RAW_L18431: 

### E012 — S1 TDDFT/TDA model and root specification
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#excited_states@L17814:97 ::
L91: RAW_L17898: Need Hartree-Fock Exchange         ... YES
L92: RAW_L17899: facj, facx                         ...  2.000, -0.190
L93: RAW_L17900: Conventional
...CONTENT_TRUNCATED...
state                      ... NO
L96: RAW_L17903: Spin Fli
...CONTENT_TRUNCATED...
ehyde_S1_opt.cis
- [structured] job=formaldehyde_ESD_fluor normal=True formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.out#excited_states@L1131:65 ::
L59: RAW_L1183: FINAL SINGLE POINT ENERGY      -114.354935137957
L60: RAW_L1184: -------------------------   --------------------
L61: RAW_L1185: 
L62: RAW_L1186: 
L63: RAW
...CONTENT_TRUNCATED...
3: RAW_L1217: 
L94: RAW_L1218: General magnetic properties:
L95: RAW_L1219: Magnetizability                         ...  NO
L96: RAW_L1220: 
L97: RAW_L1221: EPR properties:

### E013 — Excited-state optimization and root-tracking records
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#excited_states@L17814:95 ::
L89: RAW_L17896: Do Coulomb                         ... YES
L90: RAW_L17897: Do Exchange                        ... YES
L91: RAW_L17898: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
e                      ... NO
L96: RAW_L1
...CONTENT_TRUNCATED...
formaldehyde_S1_opt.cis
- [structured] job=formaldehyde_ESD_fluor normal=True formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.out#excited_states@L1131:65 ::
L59: RAW_L1183: FINAL SINGLE POINT ENERGY      -114.354935137957
L60: RAW_L1184: -------------------------   --------------------
L61: RAW_L1185: 
L62: RAW_L1186: 
L63:
...CONTENT_TRUNCATED...
AW_L1217: 
L94: RAW_L1218: General magnetic properties:
L95: RAW_L1219: Magnetizability                         ...  NO
L96: RAW_L1220: 
L97: RAW_L1221: EPR properties:

### E014 — S1 frequency calculations and Hessian artifacts
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:14 ::
L8: RAW_L18336: VIBRATIONAL FREQUENCIES
L9: RAW_L18337: -----------------------
L10: RAW_L18338: 
L11: RAW_L18339: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
ns used are the standard statistical mechanics
L101: RA
...CONTENT_TRUNCATED...
18431: 
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:14 ::
L8: RAW_L3909: VIBRATIONAL FREQUENCIES
L9: RAW_L3910: -----------------------
L10: RAW_L3911: 
L11: RAW_L3912: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
tions used are the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 

### E015 — S1 stationary-point diagnostics and geometry refinement
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out
L3: Job: formaldehyde_S1_opt; record: common_e613853502; normal termination: True
...CONTENT_TRUNCATED...
e standard s
...CONTENT_TRUNCATED...
strictly harmonic
L103: RAW_L18431: 
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; record: common_0899822cc5; normal termination: True
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 

### E016 — ESD(Fluor) and vibronic rate settings
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:14 ::
L8: RAW_L3909: VIBRATIONAL FREQUENCIES
L9: RAW_L3910: -----------------------
L10: RAW_L3911: 
L11: RAW_L3912: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
ions used are the standard statistical mechanics
L
...CONTENT_TRUNCATED...
L4004: 
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:14 ::
L8: RAW_L18336: VIBRATIONAL FREQUENCIES
L9: RAW_L18337: -----------------------
L10: RAW_L18338: 
L11: RAW_L18339: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
s used are the standard statistical mechanics
L101: RAW_L18429:       equations for an ideal gas
L102: RAW_L18430:   (5) All vibrations are strictly harmonic
L103: RAW_L18431: 

### E017 — Geometry and Hessian pairing in fluorescence calculations
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:14 ::
L8: RAW_L3909: VIBRATIONAL FREQUENCIES
L9: RAW_L3910: -----------------------
L10: RAW_L3911: 
L11: RAW_L3912: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the standard stati
...CONTENT_TRUNCATED...
y harmonic
L103: RAW_L4004: 
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:14 ::
L8: RAW_L18336: VIBRATIONAL FREQUENCIES
L9: RAW_L18337: -----------------------
L10: RAW_L18338: 
L11: RAW_L18339: Scaling factor for frequencies =  1.000000000  (alr
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L18429:       equations for an ideal gas
L102: RAW_L18430:   (5) All vibrations are strictly harmonic
L103: RAW_L18431: 

### E018 — Franck–Condon and Herzberg–Teller contributions
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:14 ::
L8: RAW_L3909: VIBRATIONAL FREQUENCIES
L9: RAW_L3910: -----------------------
L10: RAW_L3911: 
L11: RAW_L3912: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the standard statis
...CONTENT_TRUNCATED...
y harmonic
L103: RAW_L4004: 
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:14 ::
L8: RAW_L18336: VIBRATIONAL FREQUENCIES
L9: RAW_L18337: -----------------------
L10: RAW_L18338: 
L11: RAW_L18339: Scaling factor for frequencies =  1.000000000  (alr
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L18429:       equations for an ideal gas
L102: RAW_L18430:   (5) All vibrations are strictly harmonic
L103: RAW_L18431: 

### E019 — Vibronic calculation termination and rate output
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:14 ::
L8: RAW_L3909: VIBRATIONAL FREQUENCIES
L9: RAW_L3910: -----------------------
L10: RAW_L3911: 
L11: RAW_L3912: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
ions used are the standard statistical mechanics
L
...CONTENT_TRUNCATED...
L4004: 
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:14 ::
L8: RAW_L18336: VIBRATIONAL FREQUENCIES
L9: RAW_L18337: -----------------------
L10: RAW_L18338: 
L11: RAW_L18339: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
s used are the standard statistical mechanics
L101: RAW_L18429:       equations for an ideal gas
L102: RAW_L18430:   (5) All vibrations are strictly harmonic
L103: RAW_L18431: 

### E020 — Gas-phase and electronic-structure settings across the workflow
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:14 ::
L8: RAW_L3909: VIBRATIONAL FREQUENCIES
L9: RAW_L3910: -----------------------
L10: RAW_L3911: 
L11: RAW_L3912: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the standard statist
...CONTENT_TRUNCATED...
armonic
L103: RAW_L4004: 
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#vibrational_frequencies@L18336:14 ::
L8: RAW_L18336: VIBRATIONAL FREQUENCIES
L9: RAW_L18337: -----------------------
L10: RAW_L18338: 
L11: RAW_L18339: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
e the standard statistical mechanics
L101: RAW_L18429:       equations for an ideal gas
L102: RAW_L18430:   (5) All vibrations are strictly harmonic
L103: RAW_L18431: 

### E021 — S1 identity and S1-to-S0 transition data
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#excited_states@L17814:95 ::
L89: RAW_L17896: Do Coulomb                         ... YES
L90: RAW_L17897: Do Exchange                        ... YES
L91: RAW_L17898: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
... NO
L96: RAW_L17903: Spin Flip                          ... NO
L97: RAW_L17904: CIS-vectors being read from        ... formaldehyde_S1_opt.cis
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|--------
...CONTENT_TRUNCATED...
)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

### E022 — Fluorescence rates from vibronic calculation output
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; re
...CONTENT_TRUNCATED...
ed are the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|-----------|
...CONTENT_TRUNCATED...
86 Å)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

### E023 — Fluorescence-rate dimensions and unit conversions
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; reco
...CONTENT_TRUNCATED...
used are the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|-----------|--
...CONTENT_TRUNCATED...
.086 Å)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

### E024 — Vibronic rates and electronic Einstein-A estimates
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; rec
...CONTENT_TRUNCATED...
sed are the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|-----------|-
...CONTENT_TRUNCATED...
086 Å)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

### E025 — Scope of an electronic-only emission-rate estimate
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_
...CONTENT_TRUNCATED...
standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|--
...CONTENT_TRUNCATED...
: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

### E026 — Fluorescence-rate magnitude and physical plausibility
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; recor
...CONTENT_TRUNCATED...
used are the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|-----------|---
...CONTENT_TRUNCATED...
0.086 Å)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

### E027 — Transition intensity and vibronic intensity mechanisms
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#excited_states@L17814:91 ::
L85: RAW_L17892: State of interest                  ... 1
L86: RAW_L17893: Basis dimension                    ... 74
L87: RAW_L17894: DFT-XC contribution needed
...CONTENT_TRUNCATED...
... NO
L96: RAW_L17903: Spin Flip                          ... NO
L97: RAW_L17904: CIS-vectors being read from        ... formaldehyde_S1_opt.cis
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|---
...CONTENT_TRUNCATED...
4: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

### E028 — Fluorescence-rate provenance and defining Hessian pair
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; record: common_0899822cc5; normal termination: True
L4: Mach
...CONTENT_TRUNCATED...
used are the standard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|-----------|---
...CONTENT_TRUNCATED...
0.086 Å)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

### E029 — TDDFT, harmonic, and vibronic approximation choices
- [structured] job=formaldehyde_S1_opt normal=True formaldehyde_fluorescence/formaldehyde_S1_opt/formaldehyde_S1_opt.out#excited_states@L17814:78 ::
L72: RAW_L17879: ------------------------
L73: RAW_L17880: 
L74: RAW_L17881: Building densities                     ... done
L75: RAW_L17882: Calculating rho(r) on the
...CONTENT_TRUNCATED...
... NO
L96: RAW_L17903: Spin Flip                          ... NO
L97: RAW_L17904: CIS-vectors being read from        ... formaldehyde_S1_opt.cis
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |------|----------
...CONTENT_TRUNCATED...
Å)
L114: - Lowered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

### E030 — Fluorescence workflow coverage and observable limitations
- [structured] job=formaldehyde_GS_opt normal=True formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out#vibrational_frequencies@L3909:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_GS_opt/formaldehyde_GS_opt.out
L3: Job: formaldehyde_GS_opt; record: common_0899822cc5; normal terminat
...CONTENT_TRUNCATED...
dard statistical mechanics
L101: RAW_L4002:       equations for an ideal gas
L102: RAW_L4003:   (5) All vibrations are strictly harmonic
L103: RAW_L4004: 
- [derived] job= formaldehyde_fluorescence/fluorescence_report.md:103 ::
L98: | Pyramidalization | 0° | ~29° | **Non-planar** |
L99: 
L100: **Vibrational Frequencies (cm⁻¹):**
L101: | Mode | Frequency | Assignment |
L102: |----
...CONTENT_TRUNCATED...
owered C=O stretching frequency (1853 → 1424 cm⁻¹)
L115: - Pyramidalization at the carbonyl carbon (~29°)
L116: 
L117: ---
L118: 
L119: ### 3.3 Energetics

## Agent-delivered final report excerpt
No assistant report text was found.
