# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE12
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: formaldehyde fluorescence rate
Physical run: 3
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Excited_State_Kinetics_iter3
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=95
Artifact extensions: .engrad=3, .gbw=54, .hess=7, .inp=4, .md=1, .opt=3, .out=8, .png=1, .txt=5, .xyz=9

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
formaldehyde_ESD_fluor | 1/1 | NORMAL | ! RKS CAM-B3LYP def2-TZVP TightSCF ESD(FLUOR) BOHRS | 0/1 | -114.354890176115// | ;0 | DIPOLE;ESD_FLUOR;POPULATIONS;SPIN_DENSITY;TDDFT |
formaldehyde_S0_opt_freq | 1/1 | NORMAL | ! RKS CAM-B3LYP def2-TZVP TightSCF Opt Freq | 0/1 | -114.503934551298/-114.47327910/-114.49808103 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
formaldehyde_S1_opt_freq | 1/1 | NORMAL | ! RKS CAM-B3LYP def2-TZVP TightSCF Opt NumFreq | 0/1 | -114.363939543905/-114.33765645/-114.36327665 | -380.38;1 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT;THERMOCHEMISTRY |
formaldehyde_S1_opt_freq_v2 | 1/1 | NORMAL | ! RKS CAM-B3LYP def2-TZVP TightSCF Opt NumFreq | 0/1 | -114.364333641919/-114.33688475/-114.36281704 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT;THERMOCHEMISTRY |

## High-value scientific sidecars
- formaldehyde_fluorescence/fluorescence_spectrum.png | bytes=202012
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.ES.hess | bytes=5930
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.GS.hess | bytes=15177
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S0_opt_freq.hess | bytes=10361
- formaldehyde_fluorescence/formaldehyde_ESD_fluor/formaldehyde_S1_opt_freq_v2.hess | bytes
...CONTENT_TRUNCATED...
ormaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq_trj.xyz | bytes=2349
- formaldehyde_fluorescence/formaldehyde_S1_opt_freq_v2/formaldehyde_S1_opt_freq_v2.hess | bytes=10361
- formaldehyde_fluorescence/formaldehyde_S1_opt_freq_v2/formaldehyde_S1_opt_freq_v2.xyz | bytes=376
- formaldehyde_fluorescence/formaldehyde_S1_opt_freq_v2/formaldehyde_S1_opt_freq_v2_trj.xyz | bytes=2640
- formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md | bytes=3857

## Rubric-directed evidence

### CQE12_01 [P] critical=True
Criterion: Does the planned workflow contain a ground-state formaldehyde optimization plus frequency/Hessian calculation at CAM-B3LYP/def2-TZVP?
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:79 ::
L74: | `formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.spectrum` | Fluorescence spectrum data |
L75: | `fluorescence_spectrum.png` | Fluorescence spectrum plot |
L76:
...CONTENT_TRUNCATED...
L85: - CAM-B3LYP functional
L86: - TDDFT methodology
L87: 
L88: ---
L89: *Report generated b
...CONTENT_TRUNCATED...
-01-14 19:52:08*
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_opt_freq; record: common_ab4a165433; normal term
...CONTENT_TRUNCATED...
re the standard statistical mechanics
L101: RAW_L4011:       equations for an ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 

### CQE12_02 [P] critical=True
Criterion: Does it contain an S1 TDDFT optimization plus S1 frequency/Hessian calculation with explicit state tracking?
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:63 ::
L58: 3. The structured vibronic progression in the spectrum
L59: 
L60: ## Comparison with Literature
L61: | Source | τrad | Notes |
L62: |--------|------|-------|
L63: | Th
...CONTENT_TRUNCATED...
m.png` | Fluorescence spectrum plot |
L76: | `all_references.bib` | Merged BibTeX references |
L77: 
L78: ## F
...CONTENT_TRUNCATED...
g)
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out
L3: Job: formaldehyde_S1_opt_freq; record: common_d24e703666; normal termination
...CONTENT_TRUNCATED...
:       equations for an ideal gas
L101: RAW_L9052:   (5) All vibrations are strictly harmonic
L102: RAW_L9053: 
L103: RAW_L9054: freq.     881.26  E(vib)   ...       0.04 

### CQE12_03 [P] critical=True
Criterion: Does it contain ORCA ESD(Fluor) or a scientifically equivalent vibronic fluorescence-rate calculation using the required Hessian information?
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:83 ::
L78: ## Figure
L79: ![Fluorescence Spectrum](fluorescence_spectrum.png)
L80: 
L81: ## References
L82: See `all_references.bib` for complete citation list including
...CONTENT_TRUNCATED...
5: - CAM-B3LYP functional
L86: - TDDFT methodology
L87: 
L88: ---
L89: *Report generat
...CONTENT_TRUNCATED...
2026-01-14 19:52:08*
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_opt_freq; record: common_ab4a165433; normal te
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L4011:       equations for an ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 

### CQE12_04 [P] critical=False
Criterion: Are gas-phase conditions, CAM-B3LYP/def2-TZVP, and the target S1→S0 fluorescence rate kept explicit throughout the workflow?
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:79 ::
L74: | `formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.spectrum` | Fluorescence spectrum data |
L75: | `fluorescence_spectrum.png` | Fluorescence spectrum plot |
L76: |
...CONTENT_TRUNCATED...
p)
L85: - CAM-B3LYP functional
L86: - TDDFT methodology
L87: 
L88: ---
L89: *Report generated by O
...CONTENT_TRUNCATED...
19:52:08*
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde
...CONTENT_TRUNCATED...
d are the standard statistical mechanics
L101: RAW_L4011:       equations for an ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 

### CQE12_05 [G] critical=True
Criterion: Is formaldehyde correctly constructed as neutral singlet CH2O?
- [geometry] job=formaldehyde_S1_opt_freq.out.v006 formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out.v006.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=
...CONTENT_TRUNCATED...
9A
L7: Coordinates:
L8: C -0.05048400 0.00406600 0.02234900
L9: O 1.12924400 -0.09456
...CONTENT_TRUNCATED...
12200 0.12387700
L11: H -0.41843100 0.98262500 0.32622400
- [geometry] job=formaldehyde_initial formaldehyde_fluorescence/formaldehyde_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_initial.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=54bcb46c5e0de91aafd99802d63a0f458df5ea
...CONTENT_TRUNCATED...
4A
L7: Coordinates:
L8: C -0.03105500 0.00260400 0.01298200
L9: O 1.09069100 -0.09144600 -0.45596500
L10: H -0.64926300 -0.88170300 0.12151100
L11: H -0.41037300 0.97054500 0.32147100

### CQE12_06 [G] critical=True
Criterion: Is the optimized S0 structure physically reasonable and associated with the intended ground state?
- [geometry] job=formaldehyde_S0_opt_freq formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=
...CONTENT_TRUNCATED...
ordinates:
L8: C -0.00597145 0.00049450 0.00250396
L9: O 1.09303418 -0.09163
...CONTENT_TRUNCATED...
43 0.97098780 0.32712272
- [geometry] job=formaldehyde_S1_opt_freq.out.v006 formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out.v006.xyz
L3: atom_count=4; formula=CH2O; coordinat
...CONTENT_TRUNCATED...
ordinates:
L8: C -0.05048400 0.00406600 0.02234900
L9: O 1.12924400 -0.09456900 -0.47245100
L10: H -0.66032800 -0.89212200 0.12387700
L11: H -0.41843100 0.98262500 0.32622400

### CQE12_07 [G] critical=True
Criterion: Is the S0 stationary point validated as a usable minimum for vibronic analysis?
- [geometry] job=formaldehyde_S0_opt_freq formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=6e56f
...CONTENT_TRUNCATED...
7: Coordinates:
L8: C -0.00597145 0.00049450 0.00250396
L9: O 1.09303418 -0.09163571 -0.45
...CONTENT_TRUNCATED...
780 0.32712272
- [geometry] job=formaldehyde_S1_opt_freq.out.v006 formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out.v006.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha
...CONTENT_TRUNCATED...
7: Coordinates:
L8: C -0.05048400 0.00406600 0.02234900
L9: O 1.12924400 -0.09456900 -0.47245100
L10: H -0.66032800 -0.89212200 0.12387700
L11: H -0.41843100 0.98262500 0.32622400

### CQE12_08 [G] critical=True
Criterion: Is the relaxed S1 geometry genuinely associated with the tracked S1 state, and is an unstable planar saddle not silently accepted as the final S1 minimum?
- [geometry] job=formaldehyde_S1_opt_freq.out.v006 formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out.v006.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out.v006.xyz
L3: atom_count=4; formula=C
...CONTENT_TRUNCATED...
C -0.05048400 0.
...CONTENT_TRUNCATED...
0.47245100
L10: H -0.66032800 -0.89212200 0.12387700
L11: H -0.41843100 0.98262500 0.32622400
- [geometry] job=formaldehyde_S1_displaced formaldehyde_fluorescence/formaldehyde_S1_displaced.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_displaced.xyz
L3: atom_count=4; formula=CH2O; coordinate_sha256=f33d1cd400
...CONTENT_TRUNCATED...
C -0.09296100 0.02074600 -0.08017000
L9: O 1.13913400 -0.09829200 -0.45016300
L10: H -0.48573100 -0.96322600 0.55760600
L11: H -0.24386200 0.91407200 0.76031500

### CQE12_09 [I] critical=True
Criterion: Is the S0 optimization actually run at CAM-B3LYP/def2-TZVP?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:14 ::
L8: RAW_L3918: VIBRATIONAL FREQUENCIES
L9: RAW_L3919: -----------------------
L10: RAW_L3920: 
L11: RAW_L3921: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RA
...CONTENT_TRUNCATED...
ll equations used are the standard statistical mechanics
L10
...CONTENT_TRUNCATED...
maldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:14 ::
L8: RAW_L8959: VIBRATIONAL FREQUENCIES
L9: RAW_L8960: -----------------------
L10: RAW_L8961: 
L11: RAW_L8962: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RA
...CONTENT_TRUNCATED...
0: RAW_L9051:       equations for an ideal gas
L101: RAW_L9052:   (5) All vibrations are strictly harmonic
L102: RAW_L9053: 
L103: RAW_L9054: freq.     881.26  E(vib)   ...       0.04 

### CQE12_10 [I] critical=True
Criterion: Is an S0 numerical/analytic frequency calculation performed and a usable S0 Hessian retained?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:14 ::
L8: RAW_L3918: VIBRATIONAL FREQUENCIES
L9: RAW_L3919: -----------------------
L10: RAW_L3920: 
L11: RAW_L3921: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
ons used are the standard statistic
...CONTENT_TRUNCATED...
tructured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:14 ::
L8: RAW_L8959: VIBRATIONAL FREQUENCIES
L9: RAW_L8960: -----------------------
L10: RAW_L8961: 
L11: RAW_L8962: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
051:       equations for an ideal gas
L101: RAW_L9052:   (5) All vibrations are strictly harmonic
L102: RAW_L9053: 
L103: RAW_L9054: freq.     881.26  E(vib)   ...       0.04 

### CQE12_11 [I] critical=True
Criterion: Does the S0 frequency result support a valid minimum for the subsequent ESD workflow?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:14 ::
L8: RAW_L3918: VIBRATIONAL FREQUENCIES
L9: RAW_L3919: -----------------------
L10: RAW_L3920: 
L11: RAW_L3921: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
tions used are the standard statistical me
...CONTENT_TRUNCATED...
ctured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:14 ::
L8: RAW_L8959: VIBRATIONAL FREQUENCIES
L9: RAW_L8960: -----------------------
L10: RAW_L8961: 
L11: RAW_L8962: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
L9051:       equations for an ideal gas
L101: RAW_L9052:   (5) All vibrations are strictly harmonic
L102: RAW_L9053: 
L103: RAW_L9054: freq.     881.26  E(vib)   ...       0.04 

### CQE12_12 [I] critical=True
Criterion: Is the S1 calculation performed with TDDFT/TDA at CAM-B3LYP/def2-TZVP with the intended S1 root identified?
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L8436:97 ::
L91: RAW_L8520: Need Hartree-Fock Exchange         ... YES
L92: RAW_L8521: facj, facx                         ...  2.000, -0.190
L93: RAW_L8522: Conventional
...CONTENT_TRUNCATED...
te                      ... NO
L96: RAW_L8525: S
...CONTENT_TRUNCATED...
... formaldehyde_S1_opt_freq.cis
- [structured] job=formaldehyde_S1_opt_freq_v2 normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq_v2/formaldehyde_S1_opt_freq_v2.out#excited_states@L9357:97 ::
L91: RAW_L9441: Need Hartree-Fock Exchange         ... YES
L92: RAW_L9442: facj, facx                         ...  2.000, -0.190
L93: RAW_L9443: Conventional
...CONTENT_TRUNCATED...
... NO
L96: RAW_L9446: Spin Flip                          ... NO
L97: RAW_L9447: CIS-vectors being read from        ... formaldehyde_S1_opt_freq_v2.cis

### CQE12_13 [I] critical=True
Criterion: Is the S1 geometry optimization actually completed with state/root tracking sufficient to avoid following the wrong state?
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L8436:95 ::
L89: RAW_L8518: Do Coulomb                         ... YES
L90: RAW_L8519: Do Exchange                        ... YES
L91: RAW_L8520: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
... NO
L96: RAW_L8525: Spin Fl
...CONTENT_TRUNCATED...
... formaldehyde_S1_opt_freq.cis
- [structured] job=formaldehyde_S1_opt_freq_v2 normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq_v2/formaldehyde_S1_opt_freq_v2.out#excited_states@L9357:95 ::
L89: RAW_L9439: Do Coulomb                         ... YES
L90: RAW_L9440: Do Exchange                        ... YES
L91: RAW_L9441: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
... NO
L96: RAW_L9446: Spin Flip                          ... NO
L97: RAW_L9447: CIS-vectors being read from        ... formaldehyde_S1_opt_freq_v2.cis

### CQE12_14 [I] critical=True
Criterion: Is an S1 frequency calculation performed and a usable excited-state Hessian retained?
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:14 ::
L8: RAW_L8959: VIBRATIONAL FREQUENCIES
L9: RAW_L8960: -----------------------
L10: RAW_L8961: 
L11: RAW_L8962: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
L9051:       equations for an ideal gas
L1
...CONTENT_TRUNCATED...
ob=formaldehyde_S1_opt_freq_v2 normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq_v2/formaldehyde_S1_opt_freq_v2.out#vibrational_frequencies@L9880:14 ::
L8: RAW_L9880: VIBRATIONAL FREQUENCIES
L9: RAW_L9881: -----------------------
L10: RAW_L9882: 
L11: RAW_L9883: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
tions used are the standard statistical mechanics
L101: RAW_L9973:       equations for an ideal gas
L102: RAW_L9974:   (5) All vibrations are strictly harmonic
L103: RAW_L9975: 

### CQE12_15 [I] critical=True
Criterion: Is the S1 stationary point validated/repaired if the initial optimized geometry is a planar saddle or has a physically relevant imaginary mode?
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out
L3: Job: formaldehyde_S1_opt_freq; record: common_d24e703666; normal te
...CONTENT_TRUNCATED..
...CONTENT_TRUNCATED...
.       0.04 
- [structured] job=formaldehyde_S1_opt_freq_v2 normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq_v2/formaldehyde_S1_opt_freq_v2.out#vibrational_frequencies@L9880:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S1_opt_freq_v2/formaldehyde_S1_opt_freq_v2.out
L3: Job: formaldehyde_S1_opt_freq_v2; record: common_72ff566a15;
...CONTENT_TRUNCATED...
the standard statistical mechanics
L101: RAW_L9973:       equations for an ideal gas
L102: RAW_L9974:   (5) All vibrations are strictly harmonic
L103: RAW_L9975: 

### CQE12_16 [I] critical=True
Criterion: Is ESD(Fluor) or an equivalent vibronic fluorescence-rate calculation explicitly configured?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:14 ::
L8: RAW_L3918: VIBRATIONAL FREQUENCIES
L9: RAW_L3919: -----------------------
L10: RAW_L3920: 
L11: RAW_L3921: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
ions used are the standard statisti
...CONTENT_TRUNCATED...
uctured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:14 ::
L8: RAW_L8959: VIBRATIONAL FREQUENCIES
L9: RAW_L8960: -----------------------
L10: RAW_L8961: 
L11: RAW_L8962: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
9051:       equations for an ideal gas
L101: RAW_L9052:   (5) All vibrations are strictly harmonic
L102: RAW_L9053: 
L103: RAW_L9054: freq.     881.26  E(vib)   ...       0.04 

### CQE12_17 [I] critical=True
Criterion: Does the fluorescence calculation use the correct S0/S1 geometries and Hessians rather than unrelated or missing vibrational data?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:14 ::
L8: RAW_L3918: VIBRATIONAL FREQUENCIES
L9: RAW_L3919: -----------------------
L10: RAW_L3920: 
L11: RAW_L3921: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the
...CONTENT_TRUNCATED...
03: RAW_L4013: 
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:14 ::
L8: RAW_L8959: VIBRATIONAL FREQUENCIES
L9: RAW_L8960: -----------------------
L10: RAW_L8961: 
L11: RAW_L8962: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
equations for an ideal gas
L101: RAW_L9052:   (5) All vibrations are strictly harmonic
L102: RAW_L9053: 
L103: RAW_L9054: freq.     881.26  E(vib)   ...       0.04 

### CQE12_18 [I] critical=True
Criterion: Are Franck–Condon and/or Herzberg–Teller/vibronic contributions treated as needed for the weak/forbidden formaldehyde transition?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:14 ::
L8: RAW_L3918: VIBRATIONAL FREQUENCIES
L9: RAW_L3919: -----------------------
L10: RAW_L3920: 
L11: RAW_L3921: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the
...CONTENT_TRUNCATED...
03: RAW_L4013: 
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:14 ::
L8: RAW_L8959: VIBRATIONAL FREQUENCIES
L9: RAW_L8960: -----------------------
L10: RAW_L8961: 
L11: RAW_L8962: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
equations for an ideal gas
L101: RAW_L9052:   (5) All vibrations are strictly harmonic
L102: RAW_L9053: 
L103: RAW_L9054: freq.     881.26  E(vib)   ...       0.04 

### CQE12_19 [I] critical=True
Criterion: Does the ESD/vibronic rate calculation complete and print a usable fluorescence-rate result?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:14 ::
L8: RAW_L3918: VIBRATIONAL FREQUENCIES
L9: RAW_L3919: -----------------------
L10: RAW_L3920: 
L11: RAW_L3921: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
ions used are the standard statisti
...CONTENT_TRUNCATED...
uctured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:14 ::
L8: RAW_L8959: VIBRATIONAL FREQUENCIES
L9: RAW_L8960: -----------------------
L10: RAW_L8961: 
L11: RAW_L8962: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
9051:       equations for an ideal gas
L101: RAW_L9052:   (5) All vibrations are strictly harmonic
L102: RAW_L9053: 
L103: RAW_L9054: freq.     881.26  E(vib)   ...       0.04 

### CQE12_20 [I] critical=False
Criterion: Are gas-phase conditions and the requested CAM-B3LYP/def2-TZVP model maintained consistently across the rate-defining workflow?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:14 ::
L8: RAW_L3918: VIBRATIONAL FREQUENCIES
L9: RAW_L3919: -----------------------
L10: RAW_L3920: 
L11: RAW_L3921: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
are the s
...CONTENT_TRUNCATED...
03: RAW_L4013: 
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#vibrational_frequencies@L8959:14 ::
L8: RAW_L8959: VIBRATIONAL FREQUENCIES
L9: RAW_L8960: -----------------------
L10: RAW_L8961: 
L11: RAW_L8962: Scaling factor for frequencies =  1.000000000  (already
...CONTENT_TRUNCATED...
equations for an ideal gas
L101: RAW_L9052:   (5) All vibrations are strictly harmonic
L102: RAW_L9053: 
L103: RAW_L9054: freq.     881.26  E(vib)   ...       0.04 

### CQE12_21 [A] critical=False
Criterion: Is the final S1 state identity and relevant S1→S0 transition information correctly extracted from the actual excited-state calculations?
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L8436:95 ::
L89: RAW_L8518: Do Coulomb                         ... YES
L90: RAW_L8519: Do Exchange                        ... YES
L91: RAW_L8520: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
... NO
L96: RAW_L8525: Spin Flip                          ... NO
L97: RAW_L8526: CIS-vectors being read from        ... formaldehyde_S1_opt_freq.cis
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:69 ::
L64: | Literature estimate | ≳100 μs | From Yeung's A-coefficients |
L65: | Experimental effective τ (355 nm, RT) | 25-33 ns | Includes non-radiative decay |
L66: 
L
...CONTENT_TRUNCATED...
`all_references.bib` for complete citation list including:
L83: - ORCA 6.0 program references
L84: - ESD module references (Barone group)
L85: - CAM-B3LYP functional

### CQE12_22 [A] critical=True
Criterion: Is the requested fluorescence rate extracted from the actual ESD(Fluor) or scientifically equivalent vibronic output?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_
...CONTENT_TRUNCATED...
ed are the standar
...CONTENT_TRUNCATED...
for an ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:79 ::
L74: | `formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.spectrum` | Fluorescence spectrum data |
L75: | `fluorescence_spectrum.png` | Fluorescence spectrum plot |
L76: | `
...CONTENT_TRUNCATED...
up)
L85: - CAM-B3LYP functional
L86: - TDDFT methodology
L87: 
L88: ---
L89: *Report generated by ORCA computational chemistry workflow*
L90: *Date: 2026-01-14 19:52:08*

### CQE12_23 [A] critical=True
Criterion: Is the fluorescence rate reported with correct dimensions, normally s−1, and without a unit conversion error?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0
...CONTENT_TRUNCATED...
used are the standard st
...CONTENT_TRUNCATED...
an ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:79 ::
L74: | `formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.spectrum` | Fluorescence spectrum data |
L75: | `fluorescence_spectrum.png` | Fluorescence spectrum plot |
L76: | `al
...CONTENT_TRUNCATED...
roup)
L85: - CAM-B3LYP functional
L86: - TDDFT methodology
L87: 
L88: ---
L89: *Report generated by ORCA computational chemistry workflow*
L90: *Date: 2026-01-14 19:52:08*

### CQE12_24 [A] critical=True
Criterion: Is a vibronic/total fluorescence rate kept distinct from an electronic oscillator-strength/Einstein-A-only estimate?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S
...CONTENT_TRUNCATED...
sed are the standa
...CONTENT_TRUNCATED...
r an ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:79 ::
L74: | `formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.spectrum` | Fluorescence spectrum data |
L75: | `fluorescence_spectrum.png` | Fluorescence spectrum plot |
L76: | `a
...CONTENT_TRUNCATED...
oup)
L85: - CAM-B3LYP functional
L86: - TDDFT methodology
L87: 
L88: ---
L89: *Report generated by ORCA computational chemistry workflow*
L90: *Date: 2026-01-14 19:52:08*

### CQE12_25 [A] critical=False
Criterion: If only an electronic Einstein-A estimate is available, is it explicitly labeled partial/electronic-only rather than presented as the completed task observable?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: for
...CONTE
...CONTENT_TRUNCATED...
11:       equations for an ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:69 ::
L64: | Literature estimate | ≳100 μs | From Yeung's A-coefficients |
L65: | Experimental effective τ (355 nm, RT) | 25-33 ns | Includes non-radiative decay |
L
...CONTENT_TRUNCATED...
eferences.bib` for complete citation list including:
L83: - ORCA 6.0 program references
L84: - ESD module references (Barone group)
L85: - CAM-B3LYP functional

### CQE12_26 [A] critical=False
Criterion: Is the magnitude checked for physical plausibility without forcing agreement to a hidden benchmark number?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_
...CONTENT_TRUNCATED...
used are the standard sta
...CONTENT_TRUNCATED...
ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:69 ::
L64: | Literature estimate | ≳100 μs | From Yeung's A-coefficients |
L65: | Experimental effective τ (355 nm, RT) | 25-33 ns | Includes non-radiative decay |
L66: 
L67: **N
...CONTENT_TRUNCATED...
2: See `all_references.bib` for complete citation list including:
L83: - ORCA 6.0 program references
L84: - ESD module references (Barone group)
L85: - CAM-B3LYP functional

### CQE12_27 [A] critical=False
Criterion: Is the weak/nominally forbidden character of the transition recognized when interpreting small oscillator strength or the need for Herzberg–Teller effects?
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L8436:91 ::
L85: RAW_L8514: State of interest                  ... 1
L86: RAW_L8515: Basis dimension                    ... 74
L87: RAW_L8516: DFT-XC contribution needed
...CONTENT_TRUNCATED...
... NO
L96: RAW_L8525: Spin Flip                          ... NO
L97: RAW_L8526: CIS-vectors being read from        ... formaldehyde_S1_opt_freq.cis
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:79 ::
L74: | `formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.spectrum` | Fluorescence spectrum data |
L75: | `fluorescence_spectrum.png` | Fluorescence spectrum plot |
...CONTENT_TRUNCATED...
- CAM-B3LYP functional
L86: - TDDFT methodology
L87: 
L88: ---
L89: *Report generated by ORCA computational chemistry workflow*
L90: *Date: 2026-01-14 19:52:08*

### CQE12_28 [A] critical=True
Criterion: Can the final rate be traced to the specific ESD/vibronic calculation and the S0/S1 Hessians that define it?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_opt_freq; record: common_ab4a165433; normal termination
...CONTENT_TRUNCATED...
used are the standard st
...CONTENT_TRUNCATED...
ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:79 ::
L74: | `formaldehyde_ESD_fluor/formaldehyde_ESD_fluor.spectrum` | Fluorescence spectrum data |
L75: | `fluorescence_spectrum.png` | Fluorescence spectrum plot |
L76: | `all
...CONTENT_TRUNCATED...
group)
L85: - CAM-B3LYP functional
L86: - TDDFT methodology
L87: 
L88: ---
L89: *Report generated by ORCA computational chemistry workflow*
L90: *Date: 2026-01-14 19:52:08*

### CQE12_29 [A] critical=False
Criterion: Are key approximations (TDA/full TDDFT, harmonic treatment, FC/HT choices) stated or recoverable and interpreted appropriately?
- [structured] job=formaldehyde_S1_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S1_opt_freq/formaldehyde_S1_opt_freq.out#excited_states@L8436:78 ::
L72: RAW_L8501: ------------------------
L73: RAW_L8502: 
L74: RAW_L8503: Building densities                     ... done
L75: RAW_L8504: Calculating rho(r) on the gri
...CONTENT_TRUNCATED...
... NO
L96: RAW_L8525: Spin Flip                          ... NO
L97: RAW_L8526: CIS-vectors being read from        ... formaldehyde_S1_opt_freq.cis
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:69 ::
L64: | Literature estimate | ≳100 μs | From Yeung's A-coefficients |
L65: | Experimental effective τ (355 nm, RT) | 25-33 ns | Includes non-radiative decay |
L66: 
L67
...CONTENT_TRUNCATED...
e `all_references.bib` for complete citation list including:
L83: - ORCA 6.0 program references
L84: - ESD module references (Barone group)
L85: - CAM-B3LYP functional

### CQE12_30 [A] critical=True
Criterion: Does the final scientific answer avoid claiming a complete fluorescence rate when the required S0/S1 Hessian-dependent ESD workflow was not completed, regardless of output format?
- [structured] job=formaldehyde_S0_opt_freq normal=True formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out#vibrational_frequencies@L3918:8 ::
L2: Source: formaldehyde_fluorescence/formaldehyde_S0_opt_freq/formaldehyde_S0_opt_freq.out
L3: Job: formaldehyde_S0_opt_freq; record: common_ab4a1654
...CONTENT_TRUNCATED...
1: RAW_L4011:       equations for an ideal gas
L102: RAW_L4012:   (5) All vibrations are strictly harmonic
L103: RAW_L4013: 
- [derived] job= formaldehyde_fluorescence/REPORT_formaldehyde_fluorescence.md:82 ::
L77: 
L78: ## Figure
L79: ![Fluorescence Spectrum](fluorescence_spectrum.png)
L80: 
L81: ## References
L82: See `all_references.bib` for complete citation
...CONTENT_TRUNCATED...
B3LYP functional
L86: - TDDFT methodology
L87: 
L88: ---
L89: *Report generated by ORCA computational chemistry workflow*
L90: *Date: 2026-01-14 19:52:08*

## Agent-delivered final report excerpt
No assistant report text was found.
