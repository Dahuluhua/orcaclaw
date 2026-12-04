---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE12", "run_id": "5", "display_digest": "1a98c61f6a1a71f105a9d1fe09dc62f8f92a636723eb6c02d90e6ca7680ef310", "source_bundle_digest": "f7d4b47c5c317f36fdb957e6c4117faebd0629620bfe6d7225e8cca8e7e268f2", "source_index_digest": "acf93c21166130b90109249bedf14b63993832ef789c4f74ae5d29a6f27ab6a1"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE12
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formaldehyde fluorescence rate
Physical run: 5
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_State_Kinetics_iter5
Indexed calculations=3; normal terminations=3; logical jobs=3; scientific artifacts=60
Artifact extensions: .engrad=2, .gbw=28, .hess=6, .inp=3, .md=1, .opt=2, .out=6, .txt=4, .xyz=8

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
formaldehyde_ESD_fluor | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP def2/J RIJCOSX ; ! ESD(FLUOR) TightSCF | 0/1 | -114.354935138289// | ;0 | DIPOLE;ESD_FLUOR;POPULATIONS;SPIN_DENSITY;TDDFT |
formaldehyde_S0_opt_freq | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP def2/J RIJCOSX ; ! Opt Freq TightSCF | 0/1 | -114.503934688516/-114.47328018/-114.49808212 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
formaldehyde_S1_opt_freq | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP def2/J RIJCOSX ; ! Opt NumFreq TightSCF | 0/1 | -114.364380746769/-114.33686947/-114.36280736 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT;THERMOCHEMISTRY |

## High-value scientific sidecars
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.ES.hess | bytes=5930
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.GS.hess | bytes=15177
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S0_opt_freq.hess | bytes=10361
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S0_opt_freq.xyz | bytes=373
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S1_o
...CONTENT_TRUNCATED...
formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq_trj.xyz | bytes=1566
- formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S0_opt_freq.xyz | bytes=373
- formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.hess | bytes=10361
- formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.xyz | bytes=373
- formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq_trj.xyz | bytes=4698

## Scientific evidence sections

### E001 — Formaldehyde ground-state geometry and Hessian workflow
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:137 ::
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134: │   └── formaldehyde_S1_opt_
...CONTENT_TRUNCATED...
onal mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent wi
...CONTENT_TRUNCATED...
L152: 
L153: ---
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_opt_freq; record: common_2af3b7ce35; normal term
...CONTENT_TRUNCATED...
re the standard statistical mechanics
L101: RAW_L4012:       equations for an ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 

### E002 — S1 geometry, Hessian, and electronic-state tracking workflow
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:133 ::
L128: │   ├── formaldehyde_S0_opt_freq.xyz     # S₀ optimized geometry
L129: │   ├── formaldehyde_S0_opt_freq.hess    # S₀ Hessian
L130: │   └── formaldehyde_S0_opt_freq.ou
...CONTENT_TRUNCATED...
g the necessity of including HT effects
L148: 
L149: 3. **CAM-B3LYP/def2-TZVP provides quantitatively accurat
...CONTENT_TRUNCATED...
m
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out
L3: Job: formaldehyde_S1_opt_freq; record: common_229df435d5; normal termination
...CONTENT_TRUNCATED...
ed are the standard statistical mechanics
L101: RAW_L16072:       equations for an ideal gas
L102: RAW_L16073:   (5) All vibrations are strictly harmonic
L103: RAW_L16074: 

### E003 — Hessian-based vibronic fluorescence-rate methodology
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:137 ::
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134: │   └── formaldehyde_S1_op
...CONTENT_TRUNCATED...
al mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consisten
...CONTENT_TRUNCATED...
nate
L152: 
L153: ---
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_opt_freq; record: common_2af3b7ce35; normal te
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L4012:       equations for an ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 

### E004 — Gas-phase CAM-B3LYP/def2-TZVP fluorescence model
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:137 ::
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134: │   └── formaldehyde_S1_opt_fre
...CONTENT_TRUNCATED...
ational mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with
...CONTENT_TRUNCATED...
L153: ---
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde
...CONTENT_TRUNCATED...
d are the standard statistical mechanics
L101: RAW_L4012:       equations for an ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 

### E005 — Formaldehyde connectivity, charge, and multiplicity
- [geometry] job=formaldehyde_initial formaldehyde_fluorescence/formaldehyde_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_initial.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=fed63a7796d820492f17e9485346b20a9a9645
...CONTENT_TRUNCATED...
A
L7: Coordinates:
L8: C -0.03304700 0.00475000 -0.10612900
L9: O 1.16064900 -0.16681500 0.07477200
L10: H -0.61823100 -0.75176000 -0.61721800
L11: H -0.50937200 0.91382500 0.24409100
- [geometry] job=formaldehyde_S0_opt_freq formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S0_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S0_opt_freq.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=6b32dcf5ff8
...CONTENT_TRUNCATED...
A
L7: Coordinates:
L8: C -0.00635778 0.00090883 -0.10208269
L9: O 1.16314588 -0.16716809 0.07515197
L10: H -0.63278639 -0.74902219 -0.61910078
L11: H -0.52400271 0.91528146 0.24154750

### E006 — S0 molecular structure and state assignment
- [geometry] job=formaldehyde_S0_opt_freq formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S0_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S0_opt_freq.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=6b
...CONTENT_TRUNCATED...
rdinates:
L8: C -0.00635778 0.00090883 -0.10208269
L9: O 1.16314588 -0.16716809 0.07515197
L10: H -0.63278639 -0.74902219 -0.61910078
L11: H -0.52400271 0.91528146 0.24154750
- [geometry] job=formaldehyde_initial formaldehyde_fluorescence/formaldehyde_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_initial.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=fed63a7796d820492f17e9485346b
...CONTENT_TRUNCATED...
rdinates:
L8: C -0.03304700 0.00475000 -0.10612900
L9: O 1.16064900 -0.16681500 0.07477200
L10: H -0.61823100 -0.75176000 -0.61721800
L11: H -0.50937200 0.91382500 0.24409100

### E007 — Ground-state stationary-point vibrational characterization
- [geometry] job=formaldehyde_S0_opt_freq formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S0_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S0_opt_freq.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=6b32dcf
...CONTENT_TRUNCATED...
: Coordinates:
L8: C -0.00635778 0.00090883 -0.10208269
L9: O 1.16314588 -0.16716809 0.07515197
L10: H -0.63278639 -0.74902219 -0.61910078
L11: H -0.52400271 0.91528146 0.24154750
- [geometry] job=formaldehyde_initial formaldehyde_fluorescence/formaldehyde_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_initial.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=fed63a7796d820492f17e9485346b20a9a
...CONTENT_TRUNCATED...
: Coordinates:
L8: C -0.03304700 0.00475000 -0.10612900
L9: O 1.16064900 -0.16681500 0.07477200
L10: H -0.61823100 -0.75176000 -0.61721800
L11: H -0.50937200 0.91382500 0.24409100

### E008 — S1 geometry, state assignment, and planar-saddle diagnostics
- [geometry] job=formaldehyde_S1_opt_freq formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.xyz
L3: atom_count=4; formula=CH2O; coor
...CONTENT_TRUNCATED...
C -0.07434054 -0.04904472 0.003103
...CONTENT_TRUNCATED...
0.72978360 -0.65709469
L11: H -0.50928660 0.93367071 0.20309735
- [geometry] job=formaldehyde_S1_opt_freq_trj formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq_trj.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq_trj.xyz
L3: atom_count=4; formula=CH2O;
...CONTENT_TRUNCATED...
C -0.00635800 0.00090900 -0.10208300
L9: O 1.16314600 -0.16716800 0.07515200
L10: H -0.63278600 -0.74902200 -0.61910100
L11: H -0.52400300 0.91528100 0.24154700

### E009 — S0 CAM-B3LYP/def2-TZVP optimization records
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:14 ::
L8: RAW_L3919: VIBRATIONAL FREQUENCIES
L9: RAW_L3920: -----------------------
L10: RAW_L3921: 
L11: RAW_L3922: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RA
...CONTENT_TRUNCATED...
ll equations used are the standard statistical mechanics
L10
...CONTENT_TRUNCATED...
aldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:14 ::
L8: RAW_L15979: VIBRATIONAL FREQUENCIES
L9: RAW_L15980: -----------------------
L10: RAW_L15981: 
L11: RAW_L15982: Scaling factor for frequencies =  1.000000000  (already applied!)
L12
...CONTENT_TRUNCATED...
equations used are the standard statistical mechanics
L101: RAW_L16072:       equations for an ideal gas
L102: RAW_L16073:   (5) All vibrations are strictly harmonic
L103: RAW_L16074: 

### E010 — S0 frequency calculations and Hessian artifacts
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:14 ::
L8: RAW_L3919: VIBRATIONAL FREQUENCIES
L9: RAW_L3920: -----------------------
L10: RAW_L3921: 
L11: RAW_L3922: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
ons used are the standard statistic
...CONTENT_TRUNCATED...
tructured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:14 ::
L8: RAW_L15979: VIBRATIONAL FREQUENCIES
L9: RAW_L15980: -----------------------
L10: RAW_L15981: 
L11: RAW_L15982: Scaling factor for frequencies =  1.000000000  (already appl
...CONTENT_TRUNCATED...
used are the standard statistical mechanics
L101: RAW_L16072:       equations for an ideal gas
L102: RAW_L16073:   (5) All vibrations are strictly harmonic
L103: RAW_L16074: 

### E011 — S0 imaginary modes and minimum characterization
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:14 ::
L8: RAW_L3919: VIBRATIONAL FREQUENCIES
L9: RAW_L3920: -----------------------
L10: RAW_L3921: 
L11: RAW_L3922: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
tions used are the standard statistical me
...CONTENT_TRUNCATED...
ured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:14 ::
L8: RAW_L15979: VIBRATIONAL FREQUENCIES
L9: RAW_L15980: -----------------------
L10: RAW_L15981: 
L11: RAW_L15982: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
ns used are the standard statistical mechanics
L101: RAW_L16072:       equations for an ideal gas
L102: RAW_L16073:   (5) All vibrations are strictly harmonic
L103: RAW_L16074: 

### E012 — S1 TDDFT/TDA model and root specification
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L15465:93 ::
L87: RAW_L15545: Triplet state                      ... NO
L88: RAW_L15546: Spin Flip                          ... NO
L89: RAW_L15547: CIS-vectors being read from        ..
...CONTENT_TRUNCATED...
o)densities         ... done
L96
...CONTENT_TRUNCATED...
... done
- [structured] job=formaldehyde_ESD_fluor normal=True formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.out#excited_states@L1119:97 ::
L91: RAW_L1203: EPR properties:
L92: RAW_L1204: g-Tensor (aka g-matrix)                 ...  NO
L93: RAW_L1205: Zero-Field splitting spin-orbit         ...  NO
L94: RAW_L12
...CONTENT_TRUNCATED...
NO (   0 nuclei)
L96: RAW_L1208: Quadrupole couplings                    ...  NO (   0 nuclei)
L97: RAW_L1209: Contact density                         ...  NO (   0 nuclei)

### E013 — Excited-state optimization and root-tracking records
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L15465:87 ::
L81: RAW_L15539: Do Coulomb                         ... YES
L82: RAW_L15540: Do Exchange                        ... YES
L83: RAW_L15541: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
nsities         ... done
L
...CONTENT_TRUNCATED...
operators          ... done
- [structured] job=formaldehyde_ESD_fluor normal=True formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.out#excited_states@L1119:59 ::
L53: RAW_L1165: FINAL SINGLE POINT ENERGY      -114.354935138289
L54: RAW_L1166: -------------------------   --------------------
L55: RAW_L1167: 
L56: RAW_L1168: 
L57:
...CONTENT_TRUNCATED...
0 nuclei)
L96: RAW_L1208: Quadrupole couplings                    ...  NO (   0 nuclei)
L97: RAW_L1209: Contact density                         ...  NO (   0 nuclei)

### E014 — S1 frequency calculations and Hessian artifacts
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:14 ::
L8: RAW_L15979: VIBRATIONAL FREQUENCIES
L9: RAW_L15980: -----------------------
L10: RAW_L15981: 
L11: RAW_L15982: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
ns used are the standard statistical mec
...CONTENT_TRUNCATED...
ctured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:14 ::
L8: RAW_L3919: VIBRATIONAL FREQUENCIES
L9: RAW_L3920: -----------------------
L10: RAW_L3921: 
L11: RAW_L3922: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
tions used are the standard statistical mechanics
L101: RAW_L4012:       equations for an ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 

### E015 — S1 stationary-point diagnostics and geometry refinement
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out
L3: Job: formaldehyde_S1_opt_freq; record: common_229df435d5; normal te
...CONTENT_TRUNCATED.
...CONTENT_TRUNCATED...
ic
L103: RAW_L16074: 
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_opt_freq; record: common_2af3b7ce35; normal te
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L4012:       equations for an ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 

### E016 — ESD(Fluor) and vibronic rate settings
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:14 ::
L8: RAW_L3919: VIBRATIONAL FREQUENCIES
L9: RAW_L3920: -----------------------
L10: RAW_L3921: 
L11: RAW_L3922: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
ions used are the standard statisti
...CONTENT_TRUNCATED...
ctured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:14 ::
L8: RAW_L15979: VIBRATIONAL FREQUENCIES
L9: RAW_L15980: -----------------------
L10: RAW_L15981: 
L11: RAW_L15982: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
s used are the standard statistical mechanics
L101: RAW_L16072:       equations for an ideal gas
L102: RAW_L16073:   (5) All vibrations are strictly harmonic
L103: RAW_L16074: 

### E017 — Geometry and Hessian pairing in fluorescence calculations
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:14 ::
L8: RAW_L3919: VIBRATIONAL FREQUENCIES
L9: RAW_L3920: -----------------------
L10: RAW_L3921: 
L11: RAW_L3922: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the
...CONTENT_TRUNCATED...
: RAW_L4014: 
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:14 ::
L8: RAW_L15979: VIBRATIONAL FREQUENCIES
L9: RAW_L15980: -----------------------
L10: RAW_L15981: 
L11: RAW_L15982: Scaling factor for frequencies =  1.000000000  (alr
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L16072:       equations for an ideal gas
L102: RAW_L16073:   (5) All vibrations are strictly harmonic
L103: RAW_L16074: 

### E018 — Franck–Condon and Herzberg–Teller contributions
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:14 ::
L8: RAW_L3919: VIBRATIONAL FREQUENCIES
L9: RAW_L3920: -----------------------
L10: RAW_L3921: 
L11: RAW_L3922: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the
...CONTENT_TRUNCATED...
: RAW_L4014: 
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:14 ::
L8: RAW_L15979: VIBRATIONAL FREQUENCIES
L9: RAW_L15980: -----------------------
L10: RAW_L15981: 
L11: RAW_L15982: Scaling factor for frequencies =  1.000000000  (alr
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L16072:       equations for an ideal gas
L102: RAW_L16073:   (5) All vibrations are strictly harmonic
L103: RAW_L16074: 

### E019 — Vibronic calculation termination and rate output
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:14 ::
L8: RAW_L3919: VIBRATIONAL FREQUENCIES
L9: RAW_L3920: -----------------------
L10: RAW_L3921: 
L11: RAW_L3922: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
ions used are the standard statisti
...CONTENT_TRUNCATED...
ctured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:14 ::
L8: RAW_L15979: VIBRATIONAL FREQUENCIES
L9: RAW_L15980: -----------------------
L10: RAW_L15981: 
L11: RAW_L15982: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
s used are the standard statistical mechanics
L101: RAW_L16072:       equations for an ideal gas
L102: RAW_L16073:   (5) All vibrations are strictly harmonic
L103: RAW_L16074: 

### E020 — Gas-phase and electronic-structure settings across the workflow
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:14 ::
L8: RAW_L3919: VIBRATIONAL FREQUENCIES
L9: RAW_L3920: -----------------------
L10: RAW_L3921: 
L11: RAW_L3922: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the s
...CONTENT_TRUNCATED...
AW_L4014: 
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L15979:14 ::
L8: RAW_L15979: VIBRATIONAL FREQUENCIES
L9: RAW_L15980: -----------------------
L10: RAW_L15981: 
L11: RAW_L15982: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
e the standard statistical mechanics
L101: RAW_L16072:       equations for an ideal gas
L102: RAW_L16073:   (5) All vibrations are strictly harmonic
L103: RAW_L16074: 

### E021 — S1 identity and S1-to-S0 transition data
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L15465:87 ::
L81: RAW_L15539: Do Coulomb                         ... YES
L82: RAW_L15540: Do Exchange                        ... YES
L83: RAW_L15541: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
ties
...CONTENT_TRUNCATED...
Q(T)           ... (SHARK-ok)done
L97: RAW_L15555: Transforming the Fock operators          ... done
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:136 ::
L131: ├── formaldehyde_S1_opt_freq/
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessia
...CONTENT_TRUNCATED...
nt vibrational mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 

### E022 — Fluorescence rates from vibronic calculation output
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_
...CONTENT_TRUNCATED...
ed are the standar
...CONTENT_TRUNCATED...
or an ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:137 ::
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134: │   └── formaldehyde_S1_opt_freq
...CONTENT_TRUNCATED...
rational mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 
L153: ---

### E023 — Fluorescence-rate dimensions and unit conversions
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0
...CONTENT_TRUNCATED...
used are the standard st
...CONTENT_TRUNCATED...
n ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:137 ::
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134: │   └── formaldehyde_S1_opt_freq.o
...CONTENT_TRUNCATED...
ibrational mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 
L153: ---

### E024 — Vibronic rates and electronic Einstein-A estimates
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S
...CONTENT_TRUNCATED...
sed are the standa
...CONTENT_TRUNCATED...
an ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:137 ::
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134: │   └── formaldehyde_S1_opt_freq.
...CONTENT_TRUNCATED...
brational mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 
L153: ---

### E025 — Scope of an electronic-only emission-rate estimate
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: for
...CONTE
...CONTENT_TRUNCATED...
12:       equations for an ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:136 ::
L131: ├── formaldehyde_S1_opt_freq/
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁
...CONTENT_TRUNCATED...
rational mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 

### E026 — Fluorescence-rate magnitude and physical plausibility
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_
...CONTENT_TRUNCATED...
used are the standard sta
...CONTENT_TRUNCATED...
ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:136 ::
L131: ├── formaldehyde_S1_opt_freq/
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134:
...CONTENT_TRUNCATED...
dominant vibrational mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 

### E027 — Transition intensity and vibronic intensity mechanisms
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L15465:83 ::
L77: RAW_L15535: State of interest                  ... 1
L78: RAW_L15536: Basis dimension                    ... 74
L79: RAW_L15537: DFT-XC contribution needed
...CONTENT_TRUNCATE
...CONTENT_TRUNCATED...
s G(D) and Q(T)           ... (SHARK-ok)done
L97: RAW_L15555: Transforming the Fock operators          ... done
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:137 ::
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134: │   └── formaldehyde_S1
...CONTENT_TRUNCATED...
mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 
L153: ---

### E028 — Fluorescence-rate provenance and defining Hessian pair
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_opt_freq; record: common_2af3b7ce35; normal termination
...CONTENT_TRUNCATED...
used are the standard st
...CONTENT_TRUNCATED...
ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:137 ::
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134: │   └── formaldehyde_S1_opt_freq.ou
...CONTENT_TRUNCATED...
vibrational mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 
L153: ---

### E029 — TDDFT, harmonic, and vibronic approximation choices
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L15465:70 ::
L64: RAW_L15522: ------------------------
L65: RAW_L15523: 
L66: RAW_L15524: Building densities                     ... done
L67: RAW_L15525: Calculating rho(r) on the
...CONTENT_TRUNCATED...
sities         .
...CONTENT_TRUNCATED...
T)           ... (SHARK-ok)done
L97: RAW_L15555: Transforming the Fock operators          ... done
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:136 ::
L131: ├── formaldehyde_S1_opt_freq/
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
...CONTENT_TRUNCATED...
nant vibrational mode** contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 

### E030 — Fluorescence workflow coverage and observable limitations
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3919:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_opt_freq; record: common_2af3b7ce
...CONTENT_TRUNCATED...
1: RAW_L4012:       equations for an ideal gas
L102: RAW_L4013:   (5) All vibrations are strictly harmonic
L103: RAW_L4014: 
- [derived] job= formaldehyde_fluorescence/formaldehyde_fluorescence_report.md:137 ::
L132: │   ├── formaldehyde_S1_opt_freq.xyz     # S₁ optimized geometry
L133: │   ├── formaldehyde_S1_opt_freq.hess    # S₁ Hessian
L134: │   └── formaldeh
...CONTENT_TRUNCATED...
contributing to the fluorescence is the C=O stretching mode (ν₄), consistent with the large structural reorganization in this coordinate
L152: 
L153: ---

## Agent-delivered final report excerpt
No assistant report text was found.
