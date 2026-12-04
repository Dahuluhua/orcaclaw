# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE10
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: benzyl-chloride secondary isotope effects
Physical run: 5
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Isotopic_effects_iter5
Indexed calculations=18; normal terminations=18; logical jobs=6; scientific artifacts=148
Artifact extensions: .engrad=6, .gbw=12, .hess=18, .inp=18, .json=1, .md=1, .opt=6, .out=48, .png=1, .txt=19, .xyz=18

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
benzyl-cation | 3/3 | NORMAL | ! HF 6-31G(d) OPT FREQ SMD(water) | 1/1 | -268.974191898771/-268.84248336/-268.87755619 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl-chloride | 3/3 | NORMAL | ! HF 6-31G(d) OPT FREQ SMD(water) | 0/1 | -728.644225844034/-728.50820527/-728.54727568 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
p-Cl-benzyl-cation | 3/3 | NORMAL | ! HF 6-31G(d) OPT FREQ SMD(water) | 1/1 | -727.867488609612/-727.74503080/-727.78328564 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
p-Cl-benzyl-chloride | 3/3 | NORMAL | ! HF 6-31G(d) OPT FREQ SMD(water) | 0/1 | -1187.542410250151/-1187.41535480/-1187.45749036 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
p-OMe-benzyl-cation | 3/3 | NORMAL | ! HF 6-31G(d) OPT FREQ SMD(water) | 1/1 | -382.872017766349/-382.70222201/-382.74285322 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
p-OMe-benzyl-chloride | 3/3 | NORMAL | ! HF 6-31G(d) OPT FREQ SMD(water) | 0/1 | -842.526439472081/-842.35255150/-842.39708309 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- benzyl-cation/benzyl-cation.xyz | bytes=564
- benzyl-cation/benzyl_cation.hess | bytes=84239
- benzyl-cation/benzyl_cation.xyz | bytes=1113
- benzyl-cation/benzyl_cation_d5.hess | bytes=169337
- benzyl-cation/benzyl_cation_d5_freq.hess | bytes=84239
- benzyl-cation/benzyl_cation_trj.xyz | bytes=5047
- benzyl-chloride/benzyl-chloride.xyz | bytes=604
- benzyl-chloride/benzyl_chloride.hess | bytes=95253
- benzyl-chloride/benzyl_chloride.xyz |
...CONTENT_TRUNCATED...
| bytes=1419
- p-OMe-benzyl-cation/p_OMe_benzyl_cation_d4.hess | bytes=273933
- p-OMe-benzyl-cation/p_OMe_benzyl_cation_d4_freq.hess | bytes=134752
- p-OMe-benzyl-cation/p_OMe_benzyl_cation_trj.xyz | bytes=7320
- p-OMe-benzyl-chloride/p-OMe-benzyl-chloride.xyz | bytes=764
- p-OMe-benzyl-chloride/p_OMe_benzyl_chloride.hess | bytes=149747
- p-OMe-benzyl-chloride/p_OMe_benzyl_chloride.xyz | bytes=1496
- ... 3 additional sidecars are preserved in scientific_artifact_inventory.csv

## Rubric-directed evidence

### CQE10_01 [P] critical=True
Criterion: Is a consistent HF/6-31G(d) implicit-water workflow defined for the chosen para-substituted benzyl chlorides and their corresponding carbocation intermediates?
- [derived] job= KIE_Report/KIE_Report.md:210 ::
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water) FREQ
L211: %freq
L212:   Temp
...CONTENT_TRUNCATED...
225: - `p-OMe-benzyl-chloride/`, `p-OMe-benzyl-cation/`: 4-methoxybenzyl systems
L226: - `p-Cl-benzyl-chloride/`, `p-Cl-benzyl-cation/`: 4-chlorobenzyl systems
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermoc
...CONTENT_TRUNCATED...
4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq

### CQE10_02 [P] critical=True
Criterion: Are non-deuterated species planned for the geometry/frequency calculations needed to obtain Gibbs thermochemistry?
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water) FREQ
L
...CONTENT_TRUNCATED...
M 2.01410  # deuterium
L218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry fr
...CONTENT_TRUNCATED...
_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq

### CQE10_03 [P] critical=True
Criterion: Is deuterated thermochemistry planned through genuine isotope-mass treatment (same-Hessian mass reweighting or a full consistent D-isotopologue calculation), not heuristic frequency scaling?
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d
...CONTENT_TRUNCATED...
rium
L218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with
...CONTENT_TRUNCATED...
hich contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq

### CQE10_04 [P] critical=False
Criterion: Is the analysis plan explicit about ΔG‡ for H and D, kH/kD (or an explicitly defined inverse), and interpretation in terms of hybridization/resonance changes?
- [derived] job= KIE_Report/KIE_Report.md:186 ::
L181: 
L182: ---
L183: 
L184: ## Figures
L185: 
L186: ![KIE Analysis](KIE_analysis.png)
L187: 
L188: **Figure 1.** (Left) Secondary KIE as a function of Hammet
...CONTENT_TRUNCATED...
t format:
L197: 
L198: **Geometry Optimization + Frequency (H-isotopologs):**
L199: ```
L200: ! HF 6-31G(d) SMD(water) OPT FREQ
L201: %freq
L202:   Temp 298.15
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:1 ::
L1: Exact workflow inventory: CQE10 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mas
...CONTENT_TRUNCATED...
4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq

### CQE10_05 [G] critical=True
Criterion: Are the selected para-substituted benzyl chlorides correctly connected and substituted at the intended para positions?
- [geometry] job=benzyl-cation benzyl-cation/benzyl-cation.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl-cation/benzyl-cation.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=d5cbfe17434727be8a965d86b9b5cad08daedabfd0
...CONTENT_TRUNCATED...
00
L18: H -1.46447800 -2.21523400 -0.80612000
L19: H -2.96912900 -0.40685000 -0.02306800
L20: H -2.01849000 1.73797600 0.77905600
L21: H 0.42747700 2.08276100 0.80185500
- [geometry] job=benzyl_cation benzyl-cation/benzyl_cation.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl-cation/benzyl_cation.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=420552550b0204f9305c05207a90b1aa48995d4880
...CONTENT_TRUNCATED...
33
L18: H -1.44918659 -2.20996223 -0.80431547
L19: H -2.90316573 -0.39692772 -0.02341463
L20: H -2.00121002 1.73754292 0.77752236
L21: H 0.44883395 2.08270216 0.80202925

### CQE10_06 [G] critical=True
Criterion: Are the corresponding benzyl carbocations correctly connected and substituent-matched to their parent benzyl chlorides?
- [geometry] job=benzyl-cation benzyl-cation/benzyl-cation.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl-cation/benzyl-cation.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=d5cbfe17434727be8a965d86b9b5cad08daedabfd0
...CONTENT_TRUNCATED...
00
L18: H -1.46447800 -2.21523400 -0.80612000
L19: H -2.96912900 -0.40685000 -0.02306800
L20: H -2.01849000 1.73797600 0.77905600
L21: H 0.42747700 2.08276100 0.80185500
- [geometry] job=benzyl_cation benzyl-cation/benzyl_cation.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl-cation/benzyl_cation.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=420552550b0204f9305c05207a90b1aa48995d4880
...CONTENT_TRUNCATED...
33
L18: H -1.44918659 -2.20996223 -0.80431547
L19: H -2.90316573 -0.39692772 -0.02341463
L20: H -2.00121002 1.73754292 0.77752236
L21: H 0.44883395 2.08270216 0.80202925

### CQE10_07 [G] critical=True
Criterion: Are benzyl chlorides treated as charge 0/multiplicity 1 and carbocations as charge +1/multiplicity 1?
- [geometry] job=benzyl-cation benzyl-cation/benzyl-cation.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl-cation/benzyl-cation.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=d5cbfe17434727be8a965d86b9b5cad08daedabfd03aaf
...CONTENT_TRUNCATED...
089000
L18: H -1.46447800 -2.21523400 -0.80612000
L19: H -2.96912900 -0.40685000 -0.02306800
L20: H -2.01849000 1.73797600 0.77905600
L21: H 0.42747700 2.08276100 0.80185500
- [geometry] job=benzyl_cation benzyl-cation/benzyl_cation.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl-cation/benzyl_cation.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=420552550b0204f9305c05207a90b1aa48995d4880b8ee
...CONTENT_TRUNCATED...
001133
L18: H -1.44918659 -2.20996223 -0.80431547
L19: H -2.90316573 -0.39692772 -0.02341463
L20: H -2.00121002 1.73754292 0.77752236
L21: H 0.44883395 2.08270216 0.80202925

### CQE10_08 [G] critical=True
Criterion: Are H→D substitutions applied to the intended ring-hydrogen sites without changing the electronic connectivity or substituent mapping?
- [geometry] job=benzyl-cation benzyl-cation/benzyl-cation.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl-cation/benzyl-cation.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=d5cbfe17434727be8a965d86b9b5cad08daeda
...CONTENT_TRUNCATED...
18: H -1.46447800 -2.21523400 -0.80612000
L19: H -2.96912900 -0.40685000 -0.02306800
L20: H -2.01849000 1.73797600 0.77905600
L21: H 0.42747700 2.08276100 0.80185500
- [geometry] job=benzyl_cation benzyl-cation/benzyl_cation.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzyl-cation/benzyl_cation.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=420552550b0204f9305c05207a90b1aa48995d
...CONTENT_TRUNCATED...
18: H -1.44918659 -2.20996223 -0.80431547
L19: H -2.90316573 -0.39692772 -0.02341463
L20: H -2.00121002 1.73754292 0.77752236
L21: H 0.44883395 2.08270216 0.80202925

### CQE10_09 [I] critical=True
Criterion: Are the non-deuterated benzyl-chloride species actually optimized/frequency-analyzed at HF/6-31G(d) with implicit water?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry f
...CONTENT_TRUNCATED...
chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_10 [I] critical=True
Criterion: Are the corresponding non-deuterated carbocations actually optimized/frequency-analyzed at HF/6-31G(d) with the same solvent protocol?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemist
...CONTENT_TRUNCATED...
ride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89,
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_11 [I] critical=True
Criterion: Is the implicit-water model applied consistently across each substrate/carbocation H/D comparison?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from e
...CONTENT_TRUNCATED...
nzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.49,
...CONTENT_TRUNCATED...
:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_12 [I] critical=True
Criterion: Do the non-deuterated calculations used in thermochemistry terminate normally and provide usable final Hessians/thermal data?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry
...CONTENT_TRUNCATED...
loride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 6
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_13 [I] critical=True
Criterion: Are the non-deuterated Hessians retained when the same-Hessian isotope-reweighting route is used?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from e
...CONTENT_TRUNCATED...
nzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.49,
...CONTENT_TRUNCATED...
:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_14 [I] critical=True
Criterion: Is deuterated thermochemistry generated by an actual mass-aware calculation rather than multiplying frequencies by a fixed factor?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistr
...CONTENT_TRUNCATED...
oride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89,
...CONTENT_TRUNCATED...
6       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_15 [I] critical=True
Criterion: Are deuterium masses explicitly assigned to the intended atoms in the isotope-aware calculation?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from ex
...CONTENT_TRUNCATED...
enzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.49, 6
...CONTENT_TRUNCATED...
3:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_16 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each benzyl-chloride substrate used in a reported KIE?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry fr
...CONTENT_TRUNCATED...
_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_17 [I] critical=True
Criterion: Is a deuterated thermal correction/free energy generated for each corresponding carbocation used in a reported KIE?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry fr
...CONTENT_TRUNCATED...
_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_18 [I] critical=False
Criterion: Are all substituent branches contributing to the final trend complete, or are missing branches clearly identified rather than filled with estimates?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochem
...CONTENT_TRUNCATED...
e_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: benzyl-cation/benzyl_cation.out
L3: Job: benzyl-cation; record: common_d834a5a329; normal termi
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_19 [I] critical=False
Criterion: Are H and D thermochemical calculations performed at the same temperature and compatible standard state?
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.49,
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
- [orca_output] job=p-OMe-benzyl-chloride normal=True p-OMe-benzyl-chloride/p_OMe_benzyl_chloride.out:3093 ::
L3091: RAW_L4948: Transforming coordinates:
L3092: RAW_L4949:  Iter   0:  RMS(Cart)=    0.0025189212 RMS(Int)=    0.0012300120
L3093: RAW_L4950: done
L3094: RAW_L4951: Stori
...CONTENT_TRUNCATED...
-0.000001302
L3098: RAW_L4955: Ratio of predicted to observed change   ....     1.344482063
L3099: RAW_L4956: New trust radius                        ....     0.700000000

### CQE10_20 [I] critical=False
Criterion: If a full D-isotopologue frequency calculation is used instead of same-Hessian reweighting, is it run at the same electronic-structure/solvent protocol and mapped to the same species?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with t
...CONTENT_TRUNCATED...
which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:8 ::
L2: Source: benzyl-cation/benzyl_cation.out
L3: Job: benzyl-cation; record: common_d834a5a329; normal termination: True
L4: Machine-extracted key facts:
...CONTENT_TRUNCATED...
000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### CQE10_21 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the non-deuterated benzyl-chloride substrates?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from e
...CONTENT_TRUNCATED...
nzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water) FREQ
L211:
...CONTENT_TRUNCATED...
zzz  M 2.01410  # deuterium
L218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems

### CQE10_22 [A] critical=True
Criterion: Are final Gibbs free energies correctly extracted for the corresponding non-deuterated carbocations?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from e
...CONTENT_TRUNCATED...
nzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water) FREQ
L211:
...CONTENT_TRUNCATED...
zzz  M 2.01410  # deuterium
L218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems

### CQE10_23 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the benzyl-chloride substrates from actual D-mass thermochemistry?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemis
...CONTENT_TRUNCATED...
ide_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water)
...CONTENT_TRUNCATED...
1410  # deuterium
L218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems

### CQE10_24 [A] critical=True
Criterion: Are deuterated Gibbs free energies correctly constructed/extracted for the corresponding carbocations?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from
...CONTENT_TRUNCATED...
zyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water) FREQ
L211
...CONTENT_TRUNCATED...
zz  M 2.01410  # deuterium
L218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems

### CQE10_25 [A] critical=True
Criterion: Is ΔG‡_H computed consistently for each analyzed substituent/reference pair?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:39 ::
L33: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_freq.inp :: # Single-point frequency calculation with deuterium masses on ring H ; # Ring H atoms [11, 12, 13, 14] set to D mass (
...CONTENT_TRUNCATED...
OMe_benzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:196 ::
L191: 
L192: ## Computational Details
L193: 
L194: ### Input Files Used
L195: 
L196: All calculations used the following ORCA input format:
L197: 
L198: **Geometry Optimization + F
...CONTENT_TRUNCATED...
nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water) FREQ
L211: %freq
L212:   Temp 298.15

### CQE10_26 [A] critical=True
Criterion: Is ΔG‡_D computed consistently for the same substituent/reference pair?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:39 ::
L33: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_freq.inp :: # Single-point frequency calculation with deuterium masses on ring H ; # Ring H atoms [11, 12, 13, 14] set to D mass (2
...CONTENT_TRUNCATED...
_OMe_benzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:196 ::
L191: 
L192: ## Computational Details
L193: 
L194: ### Input Files Used
L195: 
L196: All calculations used the following ORCA input format:
L197: 
L198: **Geometry Optimization + Fr
...CONTENT_TRUNCATED...
l nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water) FREQ
L211: %freq
L212:   Temp 298.15

### CQE10_27 [A] critical=True
Criterion: Is the secondary KIE calculated from the H/D activation free-energy difference with an explicit formula whose sign/direction matches the stated kH/kD (or inverse) definition?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with the
...CONTENT_TRUNCATED...
ss which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SM
...CONTENT_TRUNCATED...
euterium
L218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems

### CQE10_28 [A] critical=True
Criterion: Are numerical KIE values reported for the substituents/branches actually completed?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from exist
...CONTENT_TRUNCATED...
e_benzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water) FREQ
L211: %fr
...CONTENT_TRUNCATED...
z.zzz  M 2.01410  # deuterium
L218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems

### CQE10_29 [A] critical=False
Criterion: Are KIE magnitude and sign compared across substituents or structural environments without inventing missing data?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry fr
...CONTENT_TRUNCATED...
_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6-31G(d) SMD(water) FREQ
L
...CONTENT_TRUNCATED...
M 2.01410  # deuterium
L218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems

### CQE10_30 [A] critical=False
Criterion: Does the interpretation connect the KIE trend to hybridization and resonance stabilization changes between benzyl chloride and carbocation, and avoid using a ZPE-only approximation when full Gibbs data are available?
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water
...CONTENT_TRUNCATED...
ontains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [derived] job= KIE_Report/KIE_Report.md:208 ::
L203: end
L204: %pal nprocs 4 end
L205: %maxcore 2000
L206: ```
L207: 
L208: **Frequency with Deuterium (D-isotopologs):**
L209: ```
L210: ! HF 6
...CONTENT_TRUNCATED...
218:   ...
L219: *
L220: ```
L221: 
L222: ### File Organization
L223: 
L224: - `benzyl-chloride/`, `benzyl-cation/`: Unsubstituted benzyl systems

## Agent-delivered final report excerpt
No assistant report text was found.
