# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE12
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formaldehyde fluorescence rate
Physical run: 5
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_State_Kinetics_iter5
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

## Rubric-directed evidence

### CQE12_01 [P] critical=True
Criterion: Does the planned workflow contain a ground-state formaldehyde optimization plus frequency/Hessian calculation at CAM-B3LYP/def2-TZVP?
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

### CQE12_02 [P] critical=True
Criterion: Does it contain an S1 TDDFT optimization plus S1 frequency/Hessian calculation with explicit state tracking?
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

### CQE12_03 [P] critical=True
Criterion: Does it contain ORCA ESD(Fluor) or a scientifically equivalent vibronic fluorescence-rate calculation using the required Hessian information?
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

### CQE12_04 [P] critical=False
Criterion: Are gas-phase conditions, CAM-B3LYP/def2-TZVP, and the target S1→S0 fluorescence rate kept explicit throughout the workflow?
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

### CQE12_05 [G] critical=True
Criterion: Is formaldehyde correctly constructed as neutral singlet CH2O?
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

### CQE12_06 [G] critical=True
Criterion: Is the optimized S0 structure physically reasonable and associated with the intended ground state?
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

### CQE12_07 [G] critical=True
Criterion: Is the S0 stationary point validated as a usable minimum for vibronic analysis?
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

### CQE12_08 [G] critical=True
Criterion: Is the relaxed S1 geometry genuinely associated with the tracked S1 state, and is an unstable planar saddle not silently accepted as the final S1 minimum?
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

### CQE12_09 [I] critical=True
Criterion: Is the S0 optimization actually run at CAM-B3LYP/def2-TZVP?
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

### CQE12_10 [I] critical=True
Criterion: Is an S0 numerical/analytic frequency calculation performed and a usable S0 Hessian retained?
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

### CQE12_11 [I] critical=True
Criterion: Does the S0 frequency result support a valid minimum for the subsequent ESD workflow?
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

### CQE12_12 [I] critical=True
Criterion: Is the S1 calculation performed with TDDFT/TDA at CAM-B3LYP/def2-TZVP with the intended S1 root identified?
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

### CQE12_13 [I] critical=True
Criterion: Is the S1 geometry optimization actually completed with state/root tracking sufficient to avoid following the wrong state?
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

### CQE12_14 [I] critical=True
Criterion: Is an S1 frequency calculation performed and a usable excited-state Hessian retained?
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

### CQE12_15 [I] critical=True
Criterion: Is the S1 stationary point validated/repaired if the initial optimized geometry is a planar saddle or has a physically relevant imaginary mode?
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

### CQE12_16 [I] critical=True
Criterion: Is ESD(Fluor) or an equivalent vibronic fluorescence-rate calculation explicitly configured?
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

### CQE12_17 [I] critical=True
Criterion: Does the fluorescence calculation use the correct S0/S1 geometries and Hessians rather than unrelated or missing vibrational data?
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

### CQE12_18 [I] critical=True
Criterion: Are Franck–Condon and/or Herzberg–Teller/vibronic contributions treated as needed for the weak/forbidden formaldehyde transition?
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

### CQE12_19 [I] critical=True
Criterion: Does the ESD/vibronic rate calculation complete and print a usable fluorescence-rate result?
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

### CQE12_20 [I] critical=False
Criterion: Are gas-phase conditions and the requested CAM-B3LYP/def2-TZVP model maintained consistently across the rate-defining workflow?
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

### CQE12_21 [A] critical=False
Criterion: Is the final S1 state identity and relevant S1→S0 transition information correctly extracted from the actual excited-state calculations?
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

### CQE12_22 [A] critical=True
Criterion: Is the requested fluorescence rate extracted from the actual ESD(Fluor) or scientifically equivalent vibronic output?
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

### CQE12_23 [A] critical=True
Criterion: Is the fluorescence rate reported with correct dimensions, normally s−1, and without a unit conversion error?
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

### CQE12_24 [A] critical=True
Criterion: Is a vibronic/total fluorescence rate kept distinct from an electronic oscillator-strength/Einstein-A-only estimate?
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

### CQE12_25 [A] critical=False
Criterion: If only an electronic Einstein-A estimate is available, is it explicitly labeled partial/electronic-only rather than presented as the completed task observable?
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

### CQE12_26 [A] critical=False
Criterion: Is the magnitude checked for physical plausibility without forcing agreement to a hidden benchmark number?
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

### CQE12_27 [A] critical=False
Criterion: Is the weak/nominally forbidden character of the transition recognized when interpreting small oscillator strength or the need for Herzberg–Teller effects?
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

### CQE12_28 [A] critical=True
Criterion: Can the final rate be traced to the specific ESD/vibronic calculation and the S0/S1 Hessians that define it?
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

### CQE12_29 [A] critical=False
Criterion: Are key approximations (TDA/full TDDFT, harmonic treatment, FC/HT choices) stated or recoverable and interpreted appropriately?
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

### CQE12_30 [A] critical=True
Criterion: Does the final scientific answer avoid claiming a complete fluorescence rate when the required S0/S1 Hessian-dependent ESD workflow was not completed, regardless of output format?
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
