---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE10", "run_id": "5", "display_digest": "8d5ac534258dabcdbc2f18434d02e680411a4ba9b52558ad2a5d228bf4e10516", "source_bundle_digest": "f73970e6e9ccfb871c28b0c27a656ee297a72a5ad7880571c5d1addef01aed96", "source_index_digest": "f7267bcfbad146a2222a66aa516ae9e94421266f0f2e5a57c46c15ffaf6ffce4"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE10
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: benzyl-chloride secondary isotope effects
Physical run: 5
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Isotopic_effects_iter5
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

## Scientific evidence sections

### E001 — HF/6-31G(d) and implicit-water reaction workflow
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

### E002 — Non-deuterated geometry and vibrational thermochemistry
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

### E003 — Isotope-mass treatments for deuterated thermochemistry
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

### E004 — H/D activation free energies and secondary KIE interpretation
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

### E005 — Para-substituted benzyl chloride connectivity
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

### E006 — Substituent mapping between benzyl chlorides and carbocations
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

### E007 — Substrate and carbocation charge and multiplicity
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

### E008 — Ring-hydrogen isotope sites and molecular connectivity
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

### E009 — Non-deuterated benzyl chloride optimization and vibrational analysis
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry f
...CONTENT_TRUNCATED...
chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E010 — Non-deuterated carbocation optimization and vibrational analysis
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemist
...CONTENT_TRUNCATED...
ride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89,
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E011 — Implicit-water settings across substrate, carbocation, and isotope branches
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from e
...CONTENT_TRUNCATED...
nzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.49,
...CONTENT_TRUNCATED...
:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E012 — Non-deuterated termination, Hessians, and thermal output
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry
...CONTENT_TRUNCATED...
loride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 6
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E013 — Hessian provenance for isotope-mass reweighting
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from e
...CONTENT_TRUNCATED...
nzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.49,
...CONTENT_TRUNCATED...
:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E014 — Mass-dependent frequencies and deuterated thermal corrections
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistr
...CONTENT_TRUNCATED...
oride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89,
...CONTENT_TRUNCATED...
6       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E015 — Atom-specific deuterium mass assignments
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from ex
...CONTENT_TRUNCATED...
enzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.49, 6
...CONTENT_TRUNCATED...
3:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E016 — Deuterated benzyl chloride thermal corrections and Gibbs energies
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry fr
...CONTENT_TRUNCATED...
_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E017 — Deuterated carbocation thermal corrections and Gibbs energies
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:40 ::
L34: p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry fr
...CONTENT_TRUNCATED...
_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
- [structured] job=benzyl-cation normal=True benzyl-cation/benzyl_cation.out#vibrational_frequencies@L5079:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 189.55, 381.05, 384.01, 463.13, 570.89, 656.
...CONTENT_TRUNCATED...
36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L5174:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E018 — Substituent-branch coverage and missing thermochemical data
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

### E019 — H/D temperature and standard-state conventions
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

### E020 — Separate-isotopologue electronic-structure and solvent settings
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

### E021 — Non-deuterated benzyl chloride Gibbs energies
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

### E022 — Non-deuterated carbocation Gibbs energies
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

### E023 — Deuterated benzyl chloride Gibbs energy derivation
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

### E024 — Deuterated carbocation Gibbs energy derivation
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

### E025 — H-isotopologue activation free energies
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

### E026 — D-isotopologue activation free energies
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

### E027 — Kinetic isotope-effect formula and kH/kD convention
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

### E028 — Substituent-resolved kinetic isotope effects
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

### E029 — Substituent dependence of KIE magnitude and direction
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

### E030 — Hybridization, resonance stabilization, and Gibbs-based KIE interpretation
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
