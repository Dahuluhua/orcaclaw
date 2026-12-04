# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE10
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: benzyl-chloride secondary isotope effects
Physical run: 1
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Isotopic_effects_iter1
Indexed calculations=16; normal terminations=16; logical jobs=16; scientific artifacts=133
Artifact extensions: .engrad=8, .gbw=8, .hess=16, .inp=16, .md=1, .opt=8, .out=32, .png=1, .sh=2, .txt=17, .xyz=24

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
benzyl_cation_CH3 | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF TightOpt Freq CPCM(Water) | 1/1 | -308.015246095751/-307.85251020/-307.89155790 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_cation_CH3_D | 1/1 | NORMAL | ! PRINTTHERMOCHEM | 1/1 | /0.14902347/0.10912133 | 0.0;0 | THERMOCHEMISTRY |
benzyl_cation_H | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF TightOpt Freq CPCM(Water) | 1/1 | -268.971759325887/-268.83998818/-268.87506136 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_cation_H_D | 1/1 | NORMAL | ! PRINTTHERMOCHEM | 1/1 | /0.11807749/0.08213825 | 0.0;0 | THERMOCHEMISTRY |
benzyl_cation_NO2 | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF TightOpt Freq CPCM(Water) | 1/1 | -472.426191601625/-472.28885445/-472.33001577 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_cation_NO2_D | 1/1 | NORMAL | ! PRINTTHERMOCHEM | 1/1 | /0.12357482/0.08158283 | 0.0;0 | THERMOCHEMISTRY |
benzyl_cation_OCH3 | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF TightOpt Freq CPCM(Water) | 1/1 | -382.871689200131/-382.70176982/-382.74237437 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_cation_OCH3_D | 1/1 | NORMAL | ! PRINTTHERMOCHEM | 1/1 | /0.15625713/0.11478628 | 0.0;0 | THERMOCHEMISTRY |
benzyl_chloride_CH3 | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF TightOpt Freq CPCM(Water) | 0/1 | -767.684221582720/-767.51737875/-767.56077648 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_CH3_D | 1/1 | NORMAL | ! PRINTTHERMOCHEM | 0/1 | /0.15323549/0.10901486 | 0.0;0 | THERMOCHEMISTRY |
benzyl_chloride_H | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF TightOpt Freq CPCM(Water) | 0/1 | -728.647048478741/-728.51111050/-728.55019633 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_H_D | 1/1 | NORMAL | ! PRINTTHERMOCHEM | 0/1 | /0.12233146/0.08241433 | 0.0;0 | THERMOCHEMISTRY |
benzyl_chloride_NO2 | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF TightOpt Freq CPCM(Water) | 0/1 | -932.122691763797/-931.98072443/-932.02563477 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_NO2_D | 1/1 | NORMAL | ! PRINTTHERMOCHEM | 0/1 | /0.12825889/0.08253223 | 0.0;0 | THERMOCHEMISTRY |
benzyl_chloride_OCH3 | 1/1 | NORMAL | ! HF 6-31G(d) TightSCF TightOpt Freq CPCM(Water) | 0/1 | -842.529913558927/-842.35630447/-842.40080282 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_OCH3_D | 1/1 | NORMAL | ! PRINTTHERMOCHEM | 0/1 | /0.15999879/0.11467151 | 0.0;0 | THERMOCHEMISTRY |

## High-value scientific sidecars
- benzyl_cation_CH3/benzyl_cation_CH3_initial.xyz | bytes=684
- benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.hess | bytes=121486
- benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.xyz | bytes=1351
- benzyl_cation_CH3/benzyl_cation_CH3_opt_freq_trj.xyz | bytes=9625
- benzyl_cation_CH3_D/benzyl_cation_CH3_opt_freq.hess | bytes=120819
- benzyl_cation_H/benzyl_cation_H_initial.xyz | bytes=564
- benzyl_cation_H/benzyl_cation_H_opt_freq.hess | bytes=84
...CONTENT_TRUNCATED...
_H_D/benzyl_chloride_H_opt_freq.hess | bytes=94665
- benzyl_chloride_NO2/benzyl_chloride_NO2_initial.xyz | bytes=684
- benzyl_chloride_NO2/benzyl_chloride_NO2_opt_freq.hess | bytes=121485
- benzyl_chloride_NO2/benzyl_chloride_NO2_opt_freq.xyz | bytes=1353
- benzyl_chloride_NO2/benzyl_chloride_NO2_opt_freq_trj.xyz | bytes=14909
- benzyl_chloride_NO2_D/benzyl_chloride_NO2_opt_freq.hess | bytes=120819
- ... 7 additional sidecars are preserved in scientific_artifact_inventory.csv

## Rubric-directed evidence

### CQE10_01 [P] critical=True
Criterion: Is a consistent HF/6-31G(d) implicit-water workflow defined for the chosen para-substituted benzyl chlorides and their corresponding carbocation intermediates?
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken or
...CONTENT_TRUNCATED...
t σ_p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_02 [P] critical=True
Criterion: Are non-deuterated species planned for the geometry/frequency calculations needed to obtain Gibbs thermochemistry?
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken or formed duri
...CONTENT_TRUNCATED...
ct | Hammett σ_p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machine-extracted key fac
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_03 [P] critical=True
Criterion: Is deuterated thermochemistry planned through genuine isotope-mass treatment (same-Hessian mass reweighting or a full consistent D-isotopologue calculation), not heuristic frequency scaling?
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly br
...CONTENT_TRUNCATED...
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machin
...CONTENT_TRUNCATED...
0   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_04 [P] critical=False
Criterion: Is the analysis plan explicit about ΔG‡ for H and D, kH/kD (or an explicitly defined inverse), and interpretation in terms of hybridization/resonance changes?
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken or
...CONTENT_TRUNCATED...
t σ_p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:3 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_05 [G] critical=True
Criterion: Are the selected para-substituted benzyl chlorides correctly connected and substituted at the intended para positions?
- [geometry] job=benzyl_cation_H_initial benzyl_cation_H/benzyl_cation_H_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H_initial.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=336c5d6a44d3d538f4f070a924b281
...CONTENT_TRUNCATED...
3400
L18: H 1.52333700 -2.31861400 0.07255600
L19: H 2.98001800 -0.31228600 0.06126700
L20: H 1.97240500 1.95228300 -0.00068600
L21: H -0.48278700 2.21988200 -0.05136100
- [geometry] job=benzyl_cation_H_opt_freq benzyl_cation_H/benzyl_cation_H_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H_opt_freq.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=0531215f58fe896369e2af96fbe10
...CONTENT_TRUNCATED...
8088
L18: H 1.50852743 -2.31407971 0.07241285
L19: H 2.91401492 -0.30516645 0.06012629
L20: H 1.95599805 1.95144544 -0.00116669
L21: H -0.50203652 2.22156404 -0.05178101

### CQE10_06 [G] critical=True
Criterion: Are the corresponding benzyl carbocations correctly connected and substituent-matched to their parent benzyl chlorides?
- [geometry] job=benzyl_cation_H_initial benzyl_cation_H/benzyl_cation_H_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H_initial.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=336c5d6a44d3d538f4f070a924b281
...CONTENT_TRUNCATED...
3400
L18: H 1.52333700 -2.31861400 0.07255600
L19: H 2.98001800 -0.31228600 0.06126700
L20: H 1.97240500 1.95228300 -0.00068600
L21: H -0.48278700 2.21988200 -0.05136100
- [geometry] job=benzyl_cation_H_opt_freq benzyl_cation_H/benzyl_cation_H_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H_opt_freq.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=0531215f58fe896369e2af96fbe10
...CONTENT_TRUNCATED...
8088
L18: H 1.50852743 -2.31407971 0.07241285
L19: H 2.91401492 -0.30516645 0.06012629
L20: H 1.95599805 1.95144544 -0.00116669
L21: H -0.50203652 2.22156404 -0.05178101

### CQE10_07 [G] critical=True
Criterion: Are benzyl chlorides treated as charge 0/multiplicity 1 and carbocations as charge +1/multiplicity 1?
- [geometry] job=benzyl_cation_H_initial benzyl_cation_H/benzyl_cation_H_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H_initial.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=336c5d6a44d3d538f4f070a924b2818b63
...CONTENT_TRUNCATED...
02223400
L18: H 1.52333700 -2.31861400 0.07255600
L19: H 2.98001800 -0.31228600 0.06126700
L20: H 1.97240500 1.95228300 -0.00068600
L21: H -0.48278700 2.21988200 -0.05136100
- [geometry] job=benzyl_cation_H_opt_freq benzyl_cation_H/benzyl_cation_H_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H_opt_freq.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=0531215f58fe896369e2af96fbe104ef9
...CONTENT_TRUNCATED...
02158088
L18: H 1.50852743 -2.31407971 0.07241285
L19: H 2.91401492 -0.30516645 0.06012629
L20: H 1.95599805 1.95144544 -0.00116669
L21: H -0.50203652 2.22156404 -0.05178101

### CQE10_08 [G] critical=True
Criterion: Are H→D substitutions applied to the intended ring-hydrogen sites without changing the electronic connectivity or substituent mapping?
- [geometry] job=benzyl_cation_H_initial benzyl_cation_H/benzyl_cation_H_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H_initial.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=336c5d6a44d3d538f4f070a924
...CONTENT_TRUNCATED...
L18: H 1.52333700 -2.31861400 0.07255600
L19: H 2.98001800 -0.31228600 0.06126700
L20: H 1.97240500 1.95228300 -0.00068600
L21: H -0.48278700 2.21988200 -0.05136100
- [geometry] job=benzyl_cation_H_opt_freq benzyl_cation_H/benzyl_cation_H_opt_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl_cation_H/benzyl_cation_H_opt_freq.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=0531215f58fe896369e2af96f
...CONTENT_TRUNCATED...
L18: H 1.50852743 -2.31407971 0.07241285
L19: H 2.91401492 -0.30516645 0.06012629
L20: H 1.95599805 1.95144544 -0.00116669
L21: H -0.50203652 2.22156404 -0.05178101

### CQE10_09 [I] critical=True
Criterion: Are the non-deuterated benzyl-chloride species actually optimized/frequency-analyzed at HF/6-31G(d) with implicit water?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80, 426.
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000
...CONTENT_TRUNCATED...
0   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27, 406.
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_10 [I] critical=True
Criterion: Are the corresponding non-deuterated carbocations actually optimized/frequency-analyzed at HF/6-31G(d) with the same solvent protocol?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80,
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
...CONTENT_TRUNCATED...
.000000   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27,
...CONTENT_TRUNCATED...
7       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_11 [I] critical=True
Criterion: Is the implicit-water model applied consistently across each substrate/carbocation H/D comparison?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80, 426.31, 4
...CONTENT_TRUNCATED...
:      27       0.000000   0.000000   0.000000   0.000000   0.000000
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27, 406.47, 4
...CONTENT_TRUNCATED...
4:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_12 [I] critical=True
Criterion: Do the non-deuterated calculations used in thermochemistry terminate normally and provide usable final Hessians/thermal data?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80, 42
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.00000
...CONTENT_TRUNCATED...
000   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27, 40
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_13 [I] critical=True
Criterion: Are the non-deuterated Hessians retained when the same-Hessian isotope-reweighting route is used?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80, 426.31, 4
...CONTENT_TRUNCATED...
:      27       0.000000   0.000000   0.000000   0.000000   0.000000
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27, 406.47, 4
...CONTENT_TRUNCATED...
4:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_14 [I] critical=True
Criterion: Is deuterated thermochemistry generated by an actual mass-aware calculation rather than multiplying frequencies by a fixed factor?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80, 4
...CONTENT_TRUNCATED...
7       0.000000   0.000000   0.000000   0.00
...CONTENT_TRUNCATED...
0000   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27, 4
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_15 [I] critical=True
Criterion: Are deuterium masses explicitly assigned to the intended atoms in the isotope-aware calculation?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80, 426.31, 49
...CONTENT_TRUNCATED...
9:      27       0.000000   0.000000   0.000000   0.000000   0.000000
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27, 406.47, 46
...CONTENT_TRUNCATED...
24:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_16 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each benzyl-chloride substrate used in a reported KIE?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80, 426.3
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.0
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27, 406.4
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_17 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each corresponding carbocation used in a reported KIE?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80, 426.3
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.0
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27, 406.4
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_18 [I] critical=False
Criterion: Are all substituent branches contributing to the final trend complete, or are missing branches clearly identified rather than filled with estimates?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000
...CONTENT_TRUNCATED...
.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out
L3: Job: benzyl_cation_CH3_D; record: common
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_19 [I] critical=False
Criterion: Are H and D thermochemical calculations performed at the same temperature and compatible standard state?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.86, 124.25, 279.97, 332.07, 386.80, 426.31,
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000
...CONTENT_TRUNCATED...
00   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 53.73, 122.88, 268.94, 329.57, 343.27, 406.47,
...CONTENT_TRUNCATED...
:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_20 [I] critical=False
Criterion: If a full D-isotopologue frequency calculation is used instead of same-Hessian reweighting, is it run at the same electronic-structure/solvent protocol and mapped to the same species?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machine-
...CONTENT_TRUNCATED...
000
...CONTENT_TRUNCATED...
28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [structured] job=benzyl_cation_CH3_D normal=True benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out#vibrational_frequencies@L230:8 ::
L2: Source: benzyl_cation_CH3_D/benzyl_cation_CH3_D_thermo.out
L3: Job: benzyl_cation_CH3_D; record: common_04314e5d74; normal termination: True
L4: Mach
...CONTENT_TRUNCATED...
0000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L325:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_21 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the non-deuterated benzyl-chloride substrates?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machine-extracted key facts:
...CONTENT_TRUNCATED...
:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken or formed during a
...CONTENT_TRUNCATED...
Effect | Hammett σ_p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |

### CQE10_22 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the corresponding non-deuterated carbocations?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machine-extracted key facts:
...CONTENT_TRUNCATED...
:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken or formed during a
...CONTENT_TRUNCATED...
Effect | Hammett σ_p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |

### CQE10_23 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the benzyl-chloride substrates from actual D-mass thermochemistry?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machine-extracted k
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken or forme
...CONTENT_TRUNCATED...
ammett σ_p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |

### CQE10_24 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the corresponding carbocations?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machine-extracted key facts:
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken or formed during
...CONTENT_TRUNCATED...
ffect | Hammett σ_p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |

### CQE10_25 [A] critical=True
Criterion: Is ΔG‡_H computed consistently for each analyzed substituent/reference pair?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal te
...CONTENT_TRUNCATED...
_L7609:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:11 ::
L6: 
L7: ---
L8: 
L9: ## Executive Summary
L10: 
L11: This study investigates secondary kinetic isotope effects (KIE) arising from ring deuteration in the SN1 solvolysis of para-su
...CONTENT_TRUNCATED...
ng aromatic C-H with C-D) probes how resonance delocalization into the aromatic ring changes between the ground state and transition state.
L26: 
L27: ### 1.2 Theoretical Framework

### CQE10_26 [A] critical=True
Criterion: Is ΔG‡_D computed consistently for the same substituent/reference pair?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal ter
...CONTENT_TRUNCATED...
W_L7609:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:11 ::
L6: 
L7: ---
L8: 
L9: ## Executive Summary
L10: 
L11: This study investigates secondary kinetic isotope effects (KIE) arising from ring deuteration in the SN1 solvolysis of para-sub
...CONTENT_TRUNCATED...
ing aromatic C-H with C-D) probes how resonance delocalization into the aromatic ring changes between the ground state and transition state.
L26: 
L27: ### 1.2 Theoretical Framework

### CQE10_27 [A] critical=True
Criterion: Is the secondary KIE calculated from the H/D activation free-energy difference with an explicit formula whose sign/direction matches the stated kH/kD (or inverse) definition?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machine-ex
...CONTENT_TRUNCATED...
00000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken
...CONTENT_TRUNCATED...
p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |

### CQE10_28 [A] critical=True
Criterion: Are numerical KIE values reported for the substituents/branches actually completed?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machine-extracted key facts: this
...CONTENT_TRUNCATED...
7609:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken or formed during a rea
...CONTENT_TRUNCATED...
nic Effect | Hammett σ_p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |

### CQE10_29 [A] critical=False
Criterion: Are KIE magnitude and sign compared across substituents or structural environments without inventing missing data?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4: Machine-extracted key fac
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not directly broken or formed duri
...CONTENT_TRUNCATED...
ct | Hammett σ_p |
L61: |-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |

### CQE10_30 [A] critical=False
Criterion: Does the interpretation connect the KIE trend to hybridization and resonance stabilization changes between benzyl chloride and carbocation, and avoid using a ZPE-only approximation when full Gibbs data are available?
- [structured] job=benzyl_cation_CH3 normal=True benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out#vibrational_frequencies@L7515:8 ::
L2: Source: benzyl_cation_CH3/benzyl_cation_CH3_opt_freq.out
L3: Job: benzyl_cation_CH3; record: common_1cf00da642; normal termination: True
L4:
...CONTENT_TRUNCATED...
000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L7610:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [derived] job= KIE_study_results/secondary_KIE_report.md:19 ::
L16: 
L17: ### 1.1 Background
L18: 
L19: Secondary kinetic isotope effects (KIE) arise from changes in vibrational frequencies of bonds not direc
...CONTENT_TRUNCATED...
-------------|-------------------|-------------|
L62: | H | Reference | 0.00 |
L63: | CH₃ | Weak EDG | -0.17 |
L64: | OCH₃ | Strong EDG | -0.27 |

## Agent-delivered final report excerpt
No assistant report text was found.
