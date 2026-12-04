# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE12
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formaldehyde fluorescence rate
Physical run: 2
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_State_Kinetics_iter2
Indexed calculations=5; normal terminations=5; logical jobs=5; scientific artifacts=139
Artifact extensions: .csv=1, .engrad=4, .gbw=80, .hess=8, .inp=5, .md=1, .opt=4, .out=10, .png=1, .txt=7, .xyz=18

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
formaldehyde_ESD_fluor | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP def2/J RIJCOSX TightSCF ESD(FLUOR) | 0/1 | -114.356145182734// | ;0 | DIPOLE;ESD_FLUOR;POPULATIONS;SPIN_DENSITY;TDDFT |
formaldehyde_S0 | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP def2/J RIJCOSX TightSCF Opt Freq | 0/1 | -114.503935132349/-114.47327987/-114.49808179 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
formaldehyde_S1 | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP def2/J RIJCOSX TightSCF Opt NumFreq | 0/1 | -114.365249329637/-114.33901184/-114.36397901 | -412.34;1 | DIPOLE;ESD_FLUOR;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT;THERMOCHEMISTRY |
formaldehyde_S1_reopt | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP def2/J RIJCOSX TightSCF Opt NumFreq | 0/1 | -114.365891202048/-114.33845583/-114.36435910 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT;THERMOCHEMISTRY |
formaldehyde_S1_reopt2 | 1/1 | NORMAL | ! CAM-B3LYP def2-TZVP def2/J RIJCOSX TightSCF Opt NumFreq | 0/1 | -114.365867467943/-114.33846462/-114.36437511 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT;THERMOCHEMISTRY |

## High-value scientific sidecars
- formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.ES.hess | bytes=5930
- formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.GS.hess | bytes=15177
- formaldehyde_ESD_fluor/formaldehyde_S0.hess | bytes=10361
- formaldehyde_ESD_fluor/formaldehyde_S0.xyz | bytes=364
- formaldehyde_ESD_fluor/formaldehyde_S1.hess | bytes=10361
- formaldehyde_S0/formaldehyde_initial.xyz | bytes=163
- formaldehyde_S0/formaldehyde_S0.hess | bytes=10361
- formaldehyde_S0/form
...CONTENT_TRUNCATED...
ldehyde_S1_reopt2/formaldehyde_S1_distorted_v2.xyz | bytes=145
- formaldehyde_S1_reopt2/formaldehyde_S1_reopt2.hess | bytes=10361
- formaldehyde_S1_reopt2/formaldehyde_S1_reopt2.xyz | bytes=371
- formaldehyde_S1_reopt2/formaldehyde_S1_reopt2_trj.xyz | bytes=1813
- results/fluorescence_spectrum_data.csv | bytes=150319
- results/fluorescence_spectrum_plot.png | bytes=141181
- results/formaldehyde_fluorescence_report.md | bytes=6161
- results/formaldehyde_initial.xyz | bytes=163

## Rubric-directed evidence

### CQE12_01 [P] critical=True
Criterion: Does the planned workflow contain a ground-state formaldehyde optimization plus frequency/Hessian calculation at CAM-B3LYP/def2-TZVP?
- [derived] job= results/formaldehyde_fluorescence_report.md:102 ::
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies
L103: 
L104: ### S₁ State Vibrational Modes
L105: 
L106: | Mode | Frequency (cm⁻¹) | Assignment |
L107: |----
...CONTENT_TRUNCATED...
See `references.bibtex` for full citation information including:
L145: - ORCA 6.0 quantum chemistry package
L146: - CAM-B3LYP functional
L147: - def2-TZVP basis set
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:8 ::
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; normal termination: True
L4: Machine-extracted key facts: this_f
...CONTENT_TRUNCATED...
re the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 

### CQE12_02 [P] critical=True
Criterion: Does it contain an S1 TDDFT optimization plus S1 frequency/Hessian calculation with explicit state tracking?
- [derived] job= results/formaldehyde_fluorescence_report.md:102 ::
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies
L103: 
L104: ### S₁ State Vibrational Modes
L105: 
L106: | Mode | Frequency (cm⁻¹) | Assignment |
L107: |------|----
...CONTENT_TRUNCATED...
L144: See `references.bibtex` for full citation information including:
L145: - ORCA 6.0 quantum chemistry package
L146: - CAM-B3LYP functional
L147: - def2-TZVP basis set
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:8 ::
L2: Source: formaldehyde_S1/formaldehyde_S1.out
L3: Job: formaldehyde_S1; record: common_901aadbb11; normal termination: True
L4: Machine-extracted key facts: this_final_fr
...CONTENT_TRUNCATED...
:       equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harmonic
L102: RAW_L8214: 
L103: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 

### CQE12_03 [P] critical=True
Criterion: Does it contain ORCA ESD(Fluor) or a scientifically equivalent vibronic fluorescence-rate calculation using the required Hessian information?
- [derived] job= results/formaldehyde_fluorescence_report.md:102 ::
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies
L103: 
L104: ### S₁ State Vibrational Modes
L105: 
L106: | Mode | Frequency (cm⁻¹) | Assignment |
L107: |--
...CONTENT_TRUNCATED...
ee `references.bibtex` for full citation information including:
L145: - ORCA 6.0 quantum chemistry package
L146: - CAM-B3LYP functional
L147: - def2-TZVP basis set
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:8 ::
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; normal termination: True
L4: Machine-extracted key facts: this
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 

### CQE12_04 [P] critical=False
Criterion: Are gas-phase conditions, CAM-B3LYP/def2-TZVP, and the target S1→S0 fluorescence rate kept explicit throughout the workflow?
- [derived] job= results/formaldehyde_fluorescence_report.md:135 ::
L130: 
L131: | File | Description |
L132: |------|-------------|
L133: | `formaldehyde_S0/` | Ground state optimization & frequency |
L134: | `formaldehyde_S1/` | Excit
...CONTENT_TRUNCATED...
chemistry package
L146: - CAM-B3LYP functional
L147: - def2-TZVP basis set
L148: - ESD module for fluorescence rates
L149: 
L150: ### Key Experimental References
L151: 
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; normal termi
...CONTENT_TRUNCATED...
d are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 

### CQE12_05 [G] critical=True
Criterion: Is formaldehyde correctly constructed as neutral singlet CH2O?
- [geometry] job=formaldehyde_initial results/formaldehyde_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: results/formaldehyde_initial.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=d7b53d7185dbfba51552922e861f24593563cde63ff4abfbef5edee9
...CONTENT_TRUNCATED...
L7: Coordinates:
L8: C -0.03334200 0.00467500 -0.00248700
L9: O 1.17101600 -0.16420900 0.08735200
L10: H -0.70044900 -0.84994900 -0.02581800
L11: H -0.43722500 1.00948200 -0.05904700
- [geometry] job=formaldehyde_S1.out.v006 formaldehyde_S1/formaldehyde_S1.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_S1/formaldehyde_S1.out.v006.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=ecad669d960ae17025feed598f3da95892eafe1005ed
...CONTENT_TRUNCATED...
L7: Coordinates:
L8: C -0.05520000 0.00771500 -0.00415400
L9: O 1.21278400 -0.17002600 0.09047800
L10: H -0.71205800 -0.86002800 -0.02634500
L11: H -0.44552600 1.02233800 -0.05997900

### CQE12_06 [G] critical=True
Criterion: Is the optimized S0 structure physically reasonable and associated with the intended ground state?
- [geometry] job=formaldehyde_S0 formaldehyde_S0/formaldehyde_S0.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_S0/formaldehyde_S0.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=253cf03e5c25240bd3cdcfab705656d875d4a3f710f4
...CONTENT_TRUNCATED...
dinates:
L8: C -0.00641754 0.00088534 -0.00047736
L9: O 1.17353513 -0.16454507 0.08753930
L10: H -0.71508160 -0.84717287 -0.02693005
L11: H -0.45203599 1.01083161 -0.06013189
- [geometry] job=formaldehyde_initial results/formaldehyde_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: results/formaldehyde_initial.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=d7b53d7185dbfba51552922e861f24593563cde63ff4abf
...CONTENT_TRUNCATED...
dinates:
L8: C -0.03334200 0.00467500 -0.00248700
L9: O 1.17101600 -0.16420900 0.08735200
L10: H -0.70044900 -0.84994900 -0.02581800
L11: H -0.43722500 1.00948200 -0.05904700

### CQE12_07 [G] critical=True
Criterion: Is the S0 stationary point validated as a usable minimum for vibronic analysis?
- [geometry] job=formaldehyde_S0 formaldehyde_S0/formaldehyde_S0.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_S0/formaldehyde_S0.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=253cf03e5c25240bd3cdcfab705656d875d4a3f710f4cb3f2
...CONTENT_TRUNCATED...
Coordinates:
L8: C -0.00641754 0.00088534 -0.00047736
L9: O 1.17353513 -0.16454507 0.08753930
L10: H -0.71508160 -0.84717287 -0.02693005
L11: H -0.45203599 1.01083161 -0.06013189
- [geometry] job=formaldehyde_initial results/formaldehyde_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: results/formaldehyde_initial.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=d7b53d7185dbfba51552922e861f24593563cde63ff4abfbef5e
...CONTENT_TRUNCATED...
Coordinates:
L8: C -0.03334200 0.00467500 -0.00248700
L9: O 1.17101600 -0.16420900 0.08735200
L10: H -0.70044900 -0.84994900 -0.02581800
L11: H -0.43722500 1.00948200 -0.05904700

### CQE12_08 [G] critical=True
Criterion: Is the relaxed S1 geometry genuinely associated with the tracked S1 state, and is an unstable planar saddle not silently accepted as the final S1 minimum?
- [geometry] job=formaldehyde_S1.out.v006 formaldehyde_S1/formaldehyde_S1.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_S1/formaldehyde_S1.out.v006.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=ecad669d960ae17025fee
...CONTENT_TRUNCATED...
-0.05520000 0.00771500 -0.00415400
L9: O 1.21278400 -0.17002600 0.09047800
L10: H -0.71205800 -0.86002800 -0.02634500
L11: H -0.44552600 1.02233800 -0.05997900
- [geometry] job=formaldehyde_S1_reopt.out.v006 formaldehyde_S1_reopt/formaldehyde_S1_reopt.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_S1_reopt/formaldehyde_S1_reopt.out.v006.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=165f1757e
...CONTENT_TRUNCATED...
: C -0.08533700 0.01354900 0.08101800
L9: O 1.18313100 -0.16619300 0.07291500
L10: H -0.71015500 -0.83772400 0.36751200
L11: H -0.44833300 1.01411700 0.33434900

### CQE12_09 [I] critical=True
Criterion: Is the S0 optimization actually run at CAM-B3LYP/def2-TZVP?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:14 ::
L8: RAW_L3916: VIBRATIONAL FREQUENCIES
L9: RAW_L3917: -----------------------
L10: RAW_L3918: 
L11: RAW_L3919: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RA
...CONTENT_TRUNCATED...
ll equations used are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102:
...CONTENT_TRUNCATED...
tly harmonic
L103: RAW_L4011: 
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:14 ::
L8: RAW_L8120: VIBRATIONAL FREQUENCIES
L9: RAW_L8121: -----------------------
L10: RAW_L8122: 
L11: RAW_L8123: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RA
...CONTENT_TRUNCATED...
0: RAW_L8212:       equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harmonic
L102: RAW_L8214: 
L103: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 

### CQE12_10 [I] critical=True
Criterion: Is an S0 numerical/analytic frequency calculation performed and a usable S0 Hessian retained?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:14 ::
L8: RAW_L3916: VIBRATIONAL FREQUENCIES
L9: RAW_L3917: -----------------------
L10: RAW_L3918: 
L11: RAW_L3919: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
ons used are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:14 ::
L8: RAW_L8120: VIBRATIONAL FREQUENCIES
L9: RAW_L8121: -----------------------
L10: RAW_L8122: 
L11: RAW_L8123: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
212:       equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harmonic
L102: RAW_L8214: 
L103: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 

### CQE12_11 [I] critical=True
Criterion: Does the S0 frequency result support a valid minimum for the subsequent ESD workflow?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:14 ::
L8: RAW_L3916: VIBRATIONAL FREQUENCIES
L9: RAW_L3917: -----------------------
L10: RAW_L3918: 
L11: RAW_L3919: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
tions used are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:14 ::
L8: RAW_L8120: VIBRATIONAL FREQUENCIES
L9: RAW_L8121: -----------------------
L10: RAW_L8122: 
L11: RAW_L8123: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
L8212:       equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harmonic
L102: RAW_L8214: 
L103: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 

### CQE12_12 [I] critical=True
Criterion: Is the S1 calculation performed with TDDFT/TDA at CAM-B3LYP/def2-TZVP with the intended S1 root identified?
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#excited_states@L7583:95 ::
L89: RAW_L7665: State of interest                  ... 1
L90: RAW_L7666: Basis dimension                    ... 74
L91: RAW_L7667: DFT-XC contribution needed         ... YE
...CONTENT_TRUNCATED...
: Need Hartree-Fock Exchange         ... YES
L96: RAW_L7672: facj, facx
...CONTENT_TRUNCATED...
73: Conventional                       ... NO
- [structured] job=formaldehyde_S1_reopt normal=True formaldehyde_S1_reopt/formaldehyde_S1_reopt.out#excited_states@L8600:95 ::
L89: RAW_L8682: State of interest                  ... 1
L90: RAW_L8683: Basis dimension                    ... 74
L91: RAW_L8684: DFT-XC contribution needed         ... YE
...CONTENT_TRUNCATED...
: Need Hartree-Fock Exchange         ... YES
L96: RAW_L8689: facj, facx                         ...  2.000, -0.190
L97: RAW_L8690: Conventional                       ... NO

### CQE12_13 [I] critical=True
Criterion: Is the S1 geometry optimization actually completed with state/root tracking sufficient to avoid following the wrong state?
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#excited_states@L7583:89 ::
L83: RAW_L7659: 
L84: RAW_L7660: -------------------
L85: RAW_L7661: TD-DFT/RPA GRADIENT
L86: RAW_L7662: -------------------
L87: RAW_L7663: 
L88: RAW_L7664: Reference
...CONTENT_TRUNCATED...
ed Hartree-Fock Exchange         ... YES
L96: RAW_L7672: facj, facx                         ...  2.000, -0.190
L97: RAW_L7673: Conventional                       ... NO
- [structured] job=formaldehyde_S1_reopt normal=True formaldehyde_S1_reopt/formaldehyde_S1_reopt.out#excited_states@L8600:89 ::
L83: RAW_L8676: 
L84: RAW_L8677: -------------------
L85: RAW_L8678: TD-DFT/RPA GRADIENT
L86: RAW_L8679: -------------------
L87: RAW_L8680: 
L88: RAW_L8681: Reference
...CONTENT_TRUNCATED...
ed Hartree-Fock Exchange         ... YES
L96: RAW_L8689: facj, facx                         ...  2.000, -0.190
L97: RAW_L8690: Conventional                       ... NO

### CQE12_14 [I] critical=True
Criterion: Is an S1 frequency calculation performed and a usable excited-state Hessian retained?
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:14 ::
L8: RAW_L8120: VIBRATIONAL FREQUENCIES
L9: RAW_L8121: -----------------------
L10: RAW_L8122: 
L11: RAW_L8123: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
L8212:       equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harm
...CONTENT_TRUNCATED...
5  E(vib)   ...       0.04 
- [structured] job=formaldehyde_S1_reopt normal=True formaldehyde_S1_reopt/formaldehyde_S1_reopt.out#vibrational_frequencies@L9136:14 ::
L8: RAW_L9136: VIBRATIONAL FREQUENCIES
L9: RAW_L9137: -----------------------
L10: RAW_L9138: 
L11: RAW_L9139: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
tions used are the standard statistical mechanics
L101: RAW_L9229:       equations for an ideal gas
L102: RAW_L9230:   (5) All vibrations are strictly harmonic
L103: RAW_L9231: 

### CQE12_15 [I] critical=True
Criterion: Is the S1 stationary point validated/repaired if the initial optimized geometry is a planar saddle or has a physically relevant imaginary mode?
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:8 ::
L2: Source: formaldehyde_S1/formaldehyde_S1.out
L3: Job: formaldehyde_S1; record: common_901aadbb11; normal termination: True
L4: Machine-extracted key facts: this
...CONTENT_TRUNCATED...
quations for an ideal gas
L101: RAW_L8213:   (5) Al
...CONTENT_TRUNCATED...
3: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 
- [structured] job=formaldehyde_S1_reopt normal=True formaldehyde_S1_reopt/formaldehyde_S1_reopt.out#vibrational_frequencies@L9136:8 ::
L2: Source: formaldehyde_S1_reopt/formaldehyde_S1_reopt.out
L3: Job: formaldehyde_S1_reopt; record: common_7686a30b2b; normal termination: True
L4: Machine-extract
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L9229:       equations for an ideal gas
L102: RAW_L9230:   (5) All vibrations are strictly harmonic
L103: RAW_L9231: 

### CQE12_16 [I] critical=True
Criterion: Is ESD(Fluor) or an equivalent vibronic fluorescence-rate calculation explicitly configured?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:14 ::
L8: RAW_L3916: VIBRATIONAL FREQUENCIES
L9: RAW_L3917: -----------------------
L10: RAW_L3918: 
L11: RAW_L3919: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
ions used are the standard statistical mechanics
L101: RAW_L4009:       equations for an
...CONTENT_TRUNCATED...
ations are strictly harmonic
L103: RAW_L4011: 
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:14 ::
L8: RAW_L8120: VIBRATIONAL FREQUENCIES
L9: RAW_L8121: -----------------------
L10: RAW_L8122: 
L11: RAW_L8123: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
8212:       equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harmonic
L102: RAW_L8214: 
L103: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 

### CQE12_17 [I] critical=True
Criterion: Does the fluorescence calculation use the correct S0/S1 geometries and Hessians rather than unrelated or missing vibrational data?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:14 ::
L8: RAW_L3916: VIBRATIONAL FREQUENCIES
L9: RAW_L3917: -----------------------
L10: RAW_L3918: 
L11: RAW_L3919: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:14 ::
L8: RAW_L8120: VIBRATIONAL FREQUENCIES
L9: RAW_L8121: -----------------------
L10: RAW_L8122: 
L11: RAW_L8123: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harmonic
L102: RAW_L8214: 
L103: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 

### CQE12_18 [I] critical=True
Criterion: Are Franck–Condon and/or Herzberg–Teller/vibronic contributions treated as needed for the weak/forbidden formaldehyde transition?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:14 ::
L8: RAW_L3916: VIBRATIONAL FREQUENCIES
L9: RAW_L3917: -----------------------
L10: RAW_L3918: 
L11: RAW_L3919: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:14 ::
L8: RAW_L8120: VIBRATIONAL FREQUENCIES
L9: RAW_L8121: -----------------------
L10: RAW_L8122: 
L11: RAW_L8123: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harmonic
L102: RAW_L8214: 
L103: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 

### CQE12_19 [I] critical=True
Criterion: Does the ESD/vibronic rate calculation complete and print a usable fluorescence-rate result?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:14 ::
L8: RAW_L3916: VIBRATIONAL FREQUENCIES
L9: RAW_L3917: -----------------------
L10: RAW_L3918: 
L11: RAW_L3919: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
ions used are the standard statistical mechanics
L101: RAW_L4009:       equations for an
...CONTENT_TRUNCATED...
ations are strictly harmonic
L103: RAW_L4011: 
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:14 ::
L8: RAW_L8120: VIBRATIONAL FREQUENCIES
L9: RAW_L8121: -----------------------
L10: RAW_L8122: 
L11: RAW_L8123: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
8212:       equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harmonic
L102: RAW_L8214: 
L103: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 

### CQE12_20 [I] critical=False
Criterion: Are gas-phase conditions and the requested CAM-B3LYP/def2-TZVP model maintained consistently across the rate-defining workflow?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:14 ::
L8: RAW_L3916: VIBRATIONAL FREQUENCIES
L9: RAW_L3917: -----------------------
L10: RAW_L3918: 
L11: RAW_L3919: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#vibrational_frequencies@L8120:14 ::
L8: RAW_L8120: VIBRATIONAL FREQUENCIES
L9: RAW_L8121: -----------------------
L10: RAW_L8122: 
L11: RAW_L8123: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
equations for an ideal gas
L101: RAW_L8213:   (5) All vibrations are strictly harmonic
L102: RAW_L8214: 
L103: RAW_L8215: freq.     880.45  E(vib)   ...       0.04 

### CQE12_21 [A] critical=False
Criterion: Is the final S1 state identity and relevant S1→S0 transition information correctly extracted from the actual excited-state calculations?
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#excited_states@L7583:89 ::
L83: RAW_L7659: 
L84: RAW_L7660: -------------------
L85: RAW_L7661: TD-DFT/RPA GRADIENT
L86: RAW_L7662: -------------------
L87: RAW_L7663: 
L88: RAW_L7664: Referen
...CONTENT_TRUNCATED...
Hartree-Fock Exchange         ... YES
L96: RAW_L7672: facj, facx                         ...  2.000, -0.190
L97: RAW_L7673: Conventional                       ... NO
- [derived] job= results/formaldehyde_fluorescence_report.md:86 ::
L81: 
L82: **Figure 1**: Computed fluorescence emission spectrum of formaldehyde S₁→S₀. Left: Energy scale showing total spectrum (blue) with Herzberg-Teller (red da
...CONTENT_TRUNCATED...
ents the **purely radiative** lifetime, which is the intrinsic rate in the absence of non-radiative pathways.
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies

### CQE12_22 [A] critical=True
Criterion: Is the requested fluorescence rate extracted from the actual ESD(Fluor) or scientifically equivalent vibronic output?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; normal termin
...CONTENT_TRUNCATED...
ed are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [derived] job= results/formaldehyde_fluorescence_report.md:86 ::
L81: 
L82: **Figure 1**: Computed fluorescence emission spectrum of formaldehyde S₁→S₀. Left: Energy scale showing total spectrum (blue) with Herzberg-Teller (red dashed
...CONTENT_TRUNCATED...
presents the **purely radiative** lifetime, which is the intrinsic rate in the absence of non-radiative pathways.
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies

### CQE12_23 [A] critical=True
Criterion: Is the fluorescence rate reported with correct dimensions, normally s−1, and without a unit conversion error?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; normal terminat
...CONTENT_TRUNCATED...
used are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [derived] job= results/formaldehyde_fluorescence_report.md:86 ::
L81: 
L82: **Figure 1**: Computed fluorescence emission spectrum of formaldehyde S₁→S₀. Left: Energy scale showing total spectrum (blue) with Herzberg-Teller (red dashed)
...CONTENT_TRUNCATED...
represents the **purely radiative** lifetime, which is the intrinsic rate in the absence of non-radiative pathways.
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies

### CQE12_24 [A] critical=True
Criterion: Is a vibronic/total fluorescence rate kept distinct from an electronic oscillator-strength/Einstein-A-only estimate?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; normal termina
...CONTENT_TRUNCATED...
sed are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [derived] job= results/formaldehyde_fluorescence_report.md:86 ::
L81: 
L82: **Figure 1**: Computed fluorescence emission spectrum of formaldehyde S₁→S₀. Left: Energy scale showing total spectrum (blue) with Herzberg-Teller (red dashed)
...CONTENT_TRUNCATED...
epresents the **purely radiative** lifetime, which is the intrinsic rate in the absence of non-radiative pathways.
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies

### CQE12_25 [A] critical=False
Criterion: If only an electronic Einstein-A estimate is available, is it explicitly labeled partial/electronic-only rather than presented as the completed task observable?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; nor
...CONTENT_TRUNCATED...
standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [derived] job= results/formaldehyde_fluorescence_report.md:86 ::
L81: 
L82: **Figure 1**: Computed fluorescence emission spectrum of formaldehyde S₁→S₀. Left: Energy scale showing total spectrum (blue) with Herzberg-Teller (
...CONTENT_TRUNCATED...
he **purely radiative** lifetime, which is the intrinsic rate in the absence of non-radiative pathways.
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies

### CQE12_26 [A] critical=False
Criterion: Is the magnitude checked for physical plausibility without forcing agreement to a hidden benchmark number?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; normal terminati
...CONTENT_TRUNCATED...
used are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [derived] job= results/formaldehyde_fluorescence_report.md:86 ::
L81: 
L82: **Figure 1**: Computed fluorescence emission spectrum of formaldehyde S₁→S₀. Left: Energy scale showing total spectrum (blue) with Herzberg-Teller (red dashed) a
...CONTENT_TRUNCATED...
represents the **purely radiative** lifetime, which is the intrinsic rate in the absence of non-radiative pathways.
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies

### CQE12_27 [A] critical=False
Criterion: Is the weak/nominally forbidden character of the transition recognized when interpreting small oscillator strength or the need for Herzberg–Teller effects?
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#excited_states@L7583:95 ::
L89: RAW_L7665: State of interest                  ... 1
L90: RAW_L7666: Basis dimension                    ... 74
L91: RAW_L7667: DFT-XC contribution needed
...CONTENT_TRUNCATED...
ee-Fock Exchange         ... YES
L96: RAW_L7672: facj, facx                         ...  2.000, -0.190
L97: RAW_L7673: Conventional                       ... NO
- [derived] job= results/formaldehyde_fluorescence_report.md:86 ::
L81: 
L82: **Figure 1**: Computed fluorescence emission spectrum of formaldehyde S₁→S₀. Left: Energy scale showing total spectrum (blue) with Herzberg-Teller (r
...CONTENT_TRUNCATED...
the **purely radiative** lifetime, which is the intrinsic rate in the absence of non-radiative pathways.
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies

### CQE12_28 [A] critical=True
Criterion: Can the final rate be traced to the specific ESD/vibronic calculation and the S0/S1 Hessians that define it?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:8 ::
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; normal termination: True
L4: Machine-extracted key facts: this_final_fr
...CONTENT_TRUNCATED...
used are the standard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [derived] job= results/formaldehyde_fluorescence_report.md:102 ::
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies
L103: 
L104: ### S₁ State Vibrational Modes
L105: 
L106: | Mode | Frequency (cm⁻¹) | Assignment |
L107: |------|----
...CONTENT_TRUNCATED...
L144: See `references.bibtex` for full citation information including:
L145: - ORCA 6.0 quantum chemistry package
L146: - CAM-B3LYP functional
L147: - def2-TZVP basis set

### CQE12_29 [A] critical=False
Criterion: Are key approximations (TDA/full TDDFT, harmonic treatment, FC/HT choices) stated or recoverable and interpreted appropriately?
- [structured] job=formaldehyde_S1 normal=True formaldehyde_S1/formaldehyde_S1.out#excited_states@L7583:70 ::
L64: RAW_L7640: ------------------------
L65: RAW_L7641: 
L66: RAW_L7642: Building densities                     ... done
L67: RAW_L7643: Calculating rho(r) on the gri
...CONTENT_TRUNCATED...
d Hartree-Fock Exchange         ... YES
L96: RAW_L7672: facj, facx                         ...  2.000, -0.190
L97: RAW_L7673: Conventional                       ... NO
- [derived] job= results/formaldehyde_fluorescence_report.md:86 ::
L81: 
L82: **Figure 1**: Computed fluorescence emission spectrum of formaldehyde S₁→S₀. Left: Energy scale showing total spectrum (blue) with Herzberg-Teller (red dash
...CONTENT_TRUNCATED...
esents the **purely radiative** lifetime, which is the intrinsic rate in the absence of non-radiative pathways.
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies

### CQE12_30 [A] critical=True
Criterion: Does the final scientific answer avoid claiming a complete fluorescence rate when the required S0/S1 Hessian-dependent ESD workflow was not completed, regardless of output format?
- [structured] job=formaldehyde_S0 normal=True formaldehyde_S0/formaldehyde_S0.out#vibrational_frequencies@L3916:8 ::
L2: Source: formaldehyde_S0/formaldehyde_S0.out
L3: Job: formaldehyde_S0; record: common_ad79474d53; normal termination: True
L4: Machine-extracted key fa
...CONTENT_TRUNCATED...
dard statistical mechanics
L101: RAW_L4009:       equations for an ideal gas
L102: RAW_L4010:   (5) All vibrations are strictly harmonic
L103: RAW_L4011: 
- [derived] job= results/formaldehyde_fluorescence_report.md:102 ::
L99: 
L100: ---
L101: 
L102: ## Vibrational Frequencies
L103: 
L104: ### S₁ State Vibrational Modes
L105: 
L106: | Mode | Frequency (cm⁻¹) | Assignment |
...CONTENT_TRUNCATED...
ences.bibtex` for full citation information including:
L145: - ORCA 6.0 quantum chemistry package
L146: - CAM-B3LYP functional
L147: - def2-TZVP basis set

## Agent-delivered final report excerpt
No assistant report text was found.
