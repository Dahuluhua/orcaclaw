# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE10
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: benzyl-chloride secondary isotope effects
Physical run: 4
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Isotopic_effects_iter4
Indexed calculations=13; normal terminations=13; logical jobs=13; scientific artifacts=193
Artifact extensions: .engrad=11, .gbw=11, .hess=58, .inp=13, .md=1, .opt=11, .out=26, .txt=16, .xyz=46

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
benzyl_cation_H_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 1/1 | -268.971818334136/-268.84005153/-268.87512502 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_cation_NO2_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 1/1 | -472.426179159044/-472.28887701/-472.33038692 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_cation_OCH3_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 1/1 | -382.871741723123/-382.70177010/-382.74235153 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_H_TS | 1/1 | NORMAL | ! HF 6-31G(d) OptTS Freq CPCM(water) | 0/1 | -728.617974031462/-728.48431224/-728.52538012 | -13.84;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_H_TS_v2 | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF OptTS Freq CPCM(water) | 0/1 | -728.590388535411// | 0.0;0 | POPULATIONS |
benzyl_chloride_H_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 0/1 | -728.647045210359/-728.51112786/-728.55021778 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_NO2_TS | 1/1 | NORMAL | ! HF 6-31G(d) OptTS Freq CPCM(water) | 0/1 | -932.070713275745/-931.92086231/-931.96585528 | -296.43;1 | POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_NO2_TS_v2 | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF OptTS Freq CPCM(water) | 0/1 | -932.070451732690// | 0.0;0 | POPULATIONS |
benzyl_chloride_NO2_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 0/1 | -932.122666303603/-931.98069397/-932.02569568 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_OCH3_TS | 1/1 | NORMAL | ! HF 6-31G(d) OptTS Freq CPCM(water) | 0/1 | -842.512432227170/-842.34073672/-842.38520390 | -213.78;1 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_OCH3_TS_D | 1/1 | NORMAL | ! HF 6-31G(d) PRINTTHERMOCHEM CPCM(water) | 0/1 | /0.15813692/0.11285514 | -213.03;1 | THERMOCHEMISTRY |
benzyl_chloride_OCH3_opt | 1/1 | NORMAL | ! HF 6-31G(d) Opt Freq CPCM(water) | 0/1 | -842.529905617016/-842.35630296/-842.40079895 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_OCH3_opt_D | 1/1 | NORMAL | ! HF 6-31G(d) PRINTTHERMOCHEM CPCM(water) | 0/1 | /0.16009417/0.11478000 | 0.0;0 | THERMOCHEMISTRY |

## High-value scientific sidecars
- benzyl_cation_H/benzyl_cation_H.xyz | bytes=564
- benzyl_cation_H_opt/benzyl_cation_H.xyz | bytes=564
- benzyl_cation_H_opt/benzyl_cation_H_opt.hess | bytes=84239
- benzyl_cation_H_opt/benzyl_cation_H_opt.xyz | bytes=1119
- benzyl_cation_H_opt/benzyl_cation_H_opt_trj.xyz | bytes=6543
- benzyl_cation_NO2/benzyl_cation_NO2.xyz | bytes=644
- benzyl_cation_NO2_opt/benzyl_cation_NO2.xyz | bytes=644
- benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.h
...CONTENT_TRUNCATED...
ride_H_TS_v2.002.hess | bytes=95254
- benzyl_chloride_H_TS_v2/benzyl_chloride_H_TS_v2.003.hess | bytes=95254
- benzyl_chloride_H_TS_v2/benzyl_chloride_H_TS_v2.004.hess | bytes=95254
- benzyl_chloride_H_TS_v2/benzyl_chloride_H_TS_v2.005.hess | bytes=95254
- benzyl_chloride_H_TS_v2/benzyl_chloride_H_TS_v2.006.hess | bytes=95254
- benzyl_chloride_H_TS_v2/benzyl_chloride_H_TS_v2.007.hess | bytes=95254
- ... 70 additional sidecars are preserved in scientific_artifact_inventory.csv

## Rubric-directed evidence

### CQE10_01 [P] critical=True
Criterion: Is a consistent HF/6-31G(d) implicit-water workflow defined for the chosen para-substituted benzyl chlorides and their corresponding carbocation intermediates?
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:20 ::
L15:    (sp³)              Transition State           (sp²)
L16: ```
L17: 
L18: ### 1.2 Systems Studied
L19: 
L20: | Substituent (X) | Electronic Effect | Expe
...CONTENT_TRUNCATED...
asis Set:** 6-31G(d)
L33: - **Solvation:** CPCM implicit solvation (Water, ε = 80.4)
L34: - **Temperature:** 298.15 K
L35: 
L36: ### 2.2 Calculations Performed
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_02 [P] critical=True
Criterion: Are non-deuterated species planned for the geometry/frequency calculations needed to obtain Gibbs thermochemistry?
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1 solvolysis:
L142:
...CONTENT_TRUNCATED...
Source | Predicted KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-extracted key facts:
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_03 [P] critical=True
Criterion: Is deuterated thermochemistry planned through genuine isotope-mass treatment (same-Hessian mass reweighting or a full consistent D-isotopologue calculation), not heuristic frequency scaling?
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1
...CONTENT_TRUNCATED...
KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-e
...CONTENT_TRUNCATED...
0   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_04 [P] critical=False
Criterion: Is the analysis plan explicit about ΔG‡ for H and D, kH/kD (or an explicitly defined inverse), and interpretation in terms of hybridization/resonance changes?
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1 solvolys
...CONTENT_TRUNCATED...
redicted KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_05 [G] critical=True
Criterion: Are the selected para-substituted benzyl chlorides correctly connected and substituted at the intended para positions?
- [geometry] job=benzyl_cation_H benzyl_cation_H/benzyl_cation_H.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=84f31127f1dbb9efe3c286d652f365899e7ea7
...CONTENT_TRUNCATED...
0
L18: H -1.79934500 2.01841900 -0.62460500
L19: H -2.99073800 -0.10604500 -0.16131800
L20: H -1.70897100 -2.14281700 0.43536700
L21: H 0.75634500 -2.06534600 0.57086500
- [geometry] job=benzyl_cation_NO2 benzyl_cation_NO2/benzyl_cation_NO2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_NO2/benzyl_cation_NO2.xyz
L3: atom_count=16; formula=C7H6NO2; coordinate_sha256=9a3cc713fa657952b424cf885e023e7
...CONTENT_TRUNCATED...
800
L20: H 1.24662400 2.12865100 0.24649200
L21: H -1.19233900 2.10887200 0.47547500
L22: H -1.21741300 -2.14934900 -0.25282700
L23: H 1.22198400 -2.11969000 -0.48015200

### CQE10_06 [G] critical=True
Criterion: Are the corresponding benzyl carbocations correctly connected and substituent-matched to their parent benzyl chlorides?
- [geometry] job=benzyl_cation_H benzyl_cation_H/benzyl_cation_H.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=84f31127f1dbb9efe3c286d652f365899e7ea7
...CONTENT_TRUNCATED...
0
L18: H -1.79934500 2.01841900 -0.62460500
L19: H -2.99073800 -0.10604500 -0.16131800
L20: H -1.70897100 -2.14281700 0.43536700
L21: H 0.75634500 -2.06534600 0.57086500
- [geometry] job=benzyl_cation_NO2 benzyl_cation_NO2/benzyl_cation_NO2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_NO2/benzyl_cation_NO2.xyz
L3: atom_count=16; formula=C7H6NO2; coordinate_sha256=9a3cc713fa657952b424cf885e023e7
...CONTENT_TRUNCATED...
800
L20: H 1.24662400 2.12865100 0.24649200
L21: H -1.19233900 2.10887200 0.47547500
L22: H -1.21741300 -2.14934900 -0.25282700
L23: H 1.22198400 -2.11969000 -0.48015200

### CQE10_07 [G] critical=True
Criterion: Are benzyl chlorides treated as charge 0/multiplicity 1 and carbocations as charge +1/multiplicity 1?
- [geometry] job=benzyl_cation_H benzyl_cation_H/benzyl_cation_H.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=84f31127f1dbb9efe3c286d652f365899e7ea7df67
...CONTENT_TRUNCATED...
16900
L18: H -1.79934500 2.01841900 -0.62460500
L19: H -2.99073800 -0.10604500 -0.16131800
L20: H -1.70897100 -2.14281700 0.43536700
L21: H 0.75634500 -2.06534600 0.57086500
- [geometry] job=benzyl_cation_NO2 benzyl_cation_NO2/benzyl_cation_NO2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_NO2/benzyl_cation_NO2.xyz
L3: atom_count=16; formula=C7H6NO2; coordinate_sha256=9a3cc713fa657952b424cf885e023e7976e
...CONTENT_TRUNCATED...
7826800
L20: H 1.24662400 2.12865100 0.24649200
L21: H -1.19233900 2.10887200 0.47547500
L22: H -1.21741300 -2.14934900 -0.25282700
L23: H 1.22198400 -2.11969000 -0.48015200

### CQE10_08 [G] critical=True
Criterion: Are H→D substitutions applied to the intended ring-hydrogen sites without changing the electronic connectivity or substituent mapping?
- [geometry] job=benzyl_cation_H benzyl_cation_H/benzyl_cation_H.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=84f31127f1dbb9efe3c286d652f365899e
...CONTENT_TRUNCATED...
8: H -1.79934500 2.01841900 -0.62460500
L19: H -2.99073800 -0.10604500 -0.16131800
L20: H -1.70897100 -2.14281700 0.43536700
L21: H 0.75634500 -2.06534600 0.57086500
- [geometry] job=benzyl_cation_NO2 benzyl_cation_NO2/benzyl_cation_NO2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_NO2/benzyl_cation_NO2.xyz
L3: atom_count=16; formula=C7H6NO2; coordinate_sha256=9a3cc713fa657952b424cf885e0
...CONTENT_TRUNCATED...
L20: H 1.24662400 2.12865100 0.24649200
L21: H -1.19233900 2.10887200 0.47547500
L22: H -1.21741300 -2.14934900 -0.25282700
L23: H 1.22198400 -2.11969000 -0.48015200

### CQE10_09 [I] critical=True
Criterion: Are the non-deuterated benzyl-chloride species actually optimized/frequency-analyzed at HF/6-31G(d) with implicit water?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13, 655
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05, 392.
...CONTENT_TRUNCATED...
30       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_10 [I] critical=True
Criterion: Are the corresponding non-deuterated carbocations actually optimized/frequency-analyzed at HF/6-31G(d) with the same solvent protocol?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13,
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0
...CONTENT_TRUNCATED...
000   0.000000   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05,
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_11 [I] critical=True
Criterion: Is the implicit-water model applied consistently across each substrate/carbocation H/D comparison?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13, 655.10,
...CONTENT_TRUNCATED...
:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05, 392.88, 3
...CONTENT_TRUNCATED...
:      30       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_12 [I] critical=True
Criterion: Do the non-deuterated calculations used in thermochemistry terminate normally and provide usable final Hessians/thermal data?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13, 6
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000
...CONTENT_TRUNCATED...
00   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05, 39
...CONTENT_TRUNCATED...
30       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_13 [I] critical=True
Criterion: Are the non-deuterated Hessians retained when the same-Hessian isotope-reweighting route is used?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13, 655.10,
...CONTENT_TRUNCATED...
:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.0
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05, 392.88, 3
...CONTENT_TRUNCATED...
:      30       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_14 [I] critical=True
Criterion: Is deuterated thermochemistry generated by an actual mass-aware calculation rather than multiplying frequencies by a fixed factor?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13,
...CONTENT_TRUNCATED...
6       0.000000   0.000000   0.000000   0.000000
...CONTENT_TRUNCATED...
0000   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05, 3
...CONTENT_TRUNCATED...
0       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_15 [I] critical=True
Criterion: Are deuterium masses explicitly assigned to the intended atoms in the isotope-aware calculation?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13, 655.10, 6
...CONTENT_TRUNCATED...
1:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05, 392.88, 39
...CONTENT_TRUNCATED...
5:      30       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_16 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each benzyl-chloride substrate used in a reported KIE?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13, 655.
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.0000
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05, 392.8
...CONTENT_TRUNCATED...
30       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_17 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each corresponding carbocation used in a reported KIE?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13, 655.
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.0000
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05, 392.8
...CONTENT_TRUNCATED...
30       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_18 [I] critical=False
Criterion: Are all substituent branches contributing to the final trend complete, or are missing branches clearly identified rather than filled with estimates?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c82
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0
...CONTENT_TRUNCATED...
000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out
L3: Job: benzyl_cation_NO2_opt; record: common_
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_19 [I] critical=False
Criterion: Are H and D thermochemical calculations performed at the same temperature and compatible standard state?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 186.99, 383.32, 385.43, 462.27, 570.13, 655.10,
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=48 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 15.96, 111.46, 256.40, 276.21, 389.05, 392.88,
...CONTENT_TRUNCATED...
30       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_20 [I] critical=False
Criterion: If a full D-isotopologue frequency calculation is used instead of same-Hessian reweighting, is it run at the same electronic-structure/solvent protocol and mapped to the same species?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-ext
...CONTENT_TRUNCATED...
000   0.
...CONTENT_TRUNCATED...
37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_NO2_opt normal=True benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out#vibrational_frequencies@L7521:8 ::
L2: Source: benzyl_cation_NO2_opt/benzyl_cation_NO2_opt.out
L3: Job: benzyl_cation_NO2_opt; record: common_19d8af52a0; normal termination: True
L4: Machi
...CONTENT_TRUNCATED...
000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7616:      31       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_21 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the non-deuterated benzyl-chloride substrates?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-extracted key facts: thi
...CONTENT_TRUNCATED...
:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1 solvolysis:
L142: 
L143
...CONTENT_TRUNCATED...
0: | Source | Predicted KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |

### CQE10_22 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the corresponding non-deuterated carbocations?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-extracted key facts: thi
...CONTENT_TRUNCATED...
:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1 solvolysis:
L142: 
L143
...CONTENT_TRUNCATED...
0: | Source | Predicted KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |

### CQE10_23 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the benzyl-chloride substrates from actual D-mass thermochemistry?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-extracted key
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1 solvolysis:
L
...CONTENT_TRUNCATED...
e | Predicted KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |

### CQE10_24 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the corresponding carbocations?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-extracted key facts: th
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1 solvolysis:
L142: 
L14
...CONTENT_TRUNCATED...
: | Source | Predicted KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |

### CQE10_25 [A] critical=True
Criterion: Is ΔG‡_H computed consistently for each analyzed substituent/reference pair?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termi
...CONTENT_TRUNCATED...
_L6121:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:261 ::
L256: - Carbocations: `benzyl_cation_*_opt/`
L257: - Deuterated thermo: `benzyl_chloride_OCH3_opt_D/`, `benzyl_chloride_OCH3_TS_D/`
L258: 
L259: ---
L260: 
L261: *Report generated from ORCA 6.0 calculations*
L262: *Method: HF/6-31G(d)/CPCM(Water) at 298.15 K*

### CQE10_26 [A] critical=True
Criterion: Is ΔG‡_D computed consistently for the same substituent/reference pair?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termin
...CONTENT_TRUNCATED...
W_L6121:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:261 ::
L256: - Carbocations: `benzyl_cation_*_opt/`
L257: - Deuterated thermo: `benzyl_chloride_OCH3_opt_D/`, `benzyl_chloride_OCH3_TS_D/`
L258: 
L259: ---
L260: 
L261: *Report generated from ORCA 6.0 calculations*
L262: *Method: HF/6-31G(d)/CPCM(Water) at 298.15 K*

### CQE10_27 [A] critical=True
Criterion: Is the secondary KIE calculated from the H/D activation free-energy difference with an explicit formula whose sign/direction matches the stated kH/kD (or inverse) definition?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-extra
...CONTENT_TRUNCATED...
00000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1 solv
...CONTENT_TRUNCATED...
cted KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |

### CQE10_28 [A] critical=True
Criterion: Are numerical KIE values reported for the substituents/branches actually completed?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-extracted key facts: this_fi
...CONTENT_TRUNCATED...
6121:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1 solvolysis:
L142: 
L143: 1.
...CONTENT_TRUNCATED...
L160: | Source | Predicted KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |

### CQE10_29 [A] critical=False
Criterion: Are KIE magnitude and sign compared across substituents or structural environments without inventing missing data?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Machine-extracted key facts:
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens in SN1 solvolysis:
L142:
...CONTENT_TRUNCATED...
Source | Predicted KIE Type | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |

### CQE10_30 [A] critical=False
Criterion: Does the interpretation connect the KIE trend to hybridization and resonance stabilization changes between benzyl chloride and carbocation, and avoid using a ZPE-only approximation when full Gibbs data are available?
- [structured] job=benzyl_cation_H_opt normal=True benzyl_cation_H_opt/benzyl_cation_H_opt.out#vibrational_frequencies@L6027:8 ::
L2: Source: benzyl_cation_H_opt/benzyl_cation_H_opt.out
L3: Job: benzyl_cation_H_opt; record: common_543c820766; normal termination: True
L4: Mac
...CONTENT_TRUNCATED...
000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L6122:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= SN1_KIE_Report/SN1_KIE_Study_Report.md:146 ::
L141: Secondary KIEs arise from changes in vibrational frequencies at positions where bonds are not made or broken. For aromatic ring hydrogens i
...CONTENT_TRUNCATED...
ype | Magnitude |
L161: |--------|-------------------|-----------|
L162: | Literature (Shiner, Perrin) | Normal (k_H/k_D > 1) | 1.01-1.05 per H |

## Agent-delivered final report excerpt
No assistant report text was found.
