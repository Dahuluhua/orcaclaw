---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE10", "run_id": "2", "display_digest": "42984f0a8c1fe0dfc8d28ff6a5aff59b0508a10eb48ea8f406dd17b806702f7e", "source_bundle_digest": "97e2a409527eb6007be4a1e9c621a05a7bd755048c837f868ab6c9ea59b695e8", "source_index_digest": "8ce9da21ff8b1037f3873c41136238de9edba84109598b0b2482b7c45117ff4f"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE10
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: benzyl-chloride secondary isotope effects
Physical run: 2
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\Isotopic_effects_iter2
Indexed calculations=18; normal terminations=18; logical jobs=8; scientific artifacts=147
Artifact extensions: .engrad=10, .gbw=10, .hess=10, .inp=18, .md=1, .opt=10, .out=36, .txt=20, .xyz=32

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
benzyl_cation_CH3 | 2/2 | NORMAL | ! HF 6-31G(d) OPT FREQ CPCM(Water) | 1/1 | -308.015188489044/-307.85260109/-307.89182074 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_cation_H | 2/2 | NORMAL | ! HF 6-31G(d) OPT FREQ CPCM(Water) | 1/1 | -268.971849607749/-268.84000812/-268.87507326 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_cation_NO2 | 3/3 | NORMAL | ! HF 6-31G(d) OPT FREQ CPCM(Water) | 1/1 | -472.426180070547/-472.28908105/-472.33032467 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_cation_OCH3 | 2/2 | NORMAL | ! HF 6-31G(d) OPT FREQ CPCM(Water) | 1/1 | -382.871706136119/-382.70179089/-382.74235348 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_CH3 | 3/3 | NORMAL | ! HF 6-31G(d) OPT FREQ CPCM(Water) | 0/1 | -767.684206975555/-767.51735860/-767.56055466 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_H | 2/2 | NORMAL | ! HF 6-31G(d) OPT FREQ CPCM(Water) | 0/1 | -728.647040346479/-728.51111898/-728.55019827 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_NO2 | 2/2 | NORMAL | ! HF 6-31G(d) OPT FREQ CPCM(Water) | 0/1 | -932.122680235829/-931.98069788/-932.02557181 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |
benzyl_chloride_OCH3 | 2/2 | NORMAL | ! HF 6-31G(d) OPT FREQ CPCM(Water) | 0/1 | -842.529912328942/-842.35630130/-842.40077152 | 0.0;0 | DIPOLE;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_initial.xyz | bytes=684
- secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.hess | bytes=120819
- secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.xyz | bytes=1346
- secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt_trj.xyz | bytes=6960
- secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_initial.xyz | bytes=564
- secondary_KIE_study/benzyl_cation_H/benz
...CONTENT_TRUNCATED...
ry_KIE_study/benzyl_chloride_H/benzyl_chloride_H_initial.xyz | bytes=604
- secondary_KIE_study/benzyl_chloride_H/benzyl_chloride_H_opt.hess | bytes=94665
- secondary_KIE_study/benzyl_chloride_H/benzyl_chloride_H_opt.xyz | bytes=1196
- secondary_KIE_study/benzyl_chloride_H/benzyl_chloride_H_opt_trj.xyz | bytes=5432
- secondary_KIE_study/benzyl_chloride_NO2/benzyl_chloride_NO2_initial.xyz | bytes=684
- ... 8 additional sidecars are preserved in scientific_artifact_inventory.csv

## Scientific evidence sections

### E001 — HF/6-31G(d) and implicit-water reaction workflow
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:10 ::
L5: ---
L6: 
L7: ## 1. Introduction
L8: 
L9: ### 1.1 Objective
L10: This study investigates secondary kinetic isotope effects (SKIEs) arising from aromatic rin
...CONTENT_TRUNCATED...
anges affect ring C-H out-of-plane bending frequencies
L25: - Differences in zero-point energy (ZPE) between protiated and deuterated species lead to KIE
L26: 
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove im
...CONTENT_TRUNCATED...
nd CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)

### E002 — Non-deuterated geometry and vibrational thermochemistry
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secondary KIEs
L21: Secondary
...CONTENT_TRUNCATED...
- **Method:** Hartree-Fock (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary fre
...CONTENT_TRUNCATED...
/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)

### E003 — Isotope-mass treatments for deuterated thermochemistry
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secondary K
...CONTENT_TRUNCATED...
ree-Fock (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to r
...CONTENT_TRUNCATED...
water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)

### E004 — H/D activation free energies and secondary KIE interpretation
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:10 ::
L5: ---
L6: 
L7: ## 1. Introduction
L8: 
L9: ### 1.1 Objective
L10: This study investigates secondary kinetic isotope effects (SKIEs) arising from aromatic rin
...CONTENT_TRUNCATED...
anges affect ring C-H out-of-plane bending frequencies
L25: - Differences in zero-point energy (ZPE) between protiated and deuterated species lead to KIE
L26: 
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:1 ::
L1: Exact workflow inventory: CQE10 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mas
...CONTENT_TRUNCATED...
nd CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)

### E005 — Para-substituted benzyl chloride connectivity
- [geometry] job=benzyl_cation_H_opt secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_opt.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=f9459eaa91f064
...CONTENT_TRUNCATED...
03
L18: H -1.52470410 -2.01332417 1.12039758
L19: H -2.91193013 -0.17469010 0.27907941
L20: H -1.93693538 1.80564860 -0.78967133
L21: H 0.51927533 1.96515104 -1.03135032
- [geometry] job=benzyl_cation_CH3_opt secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.xyz
L3: atom_count=17; formula=C8H9; coordinate_sha256=1b4b447f61
...CONTENT_TRUNCATED...
1
L21: H -3.41580484 1.15730555 -0.42812394
L22: H -3.55839862 -0.66754593 -0.28236997
L23: H -1.23473405 2.24546211 -0.30060203
L24: H 1.20128399 2.06216539 -0.04279538

### E006 — Substituent mapping between benzyl chlorides and carbocations
- [geometry] job=benzyl_cation_H_opt secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_opt.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=f9459eaa91f064
...CONTENT_TRUNCATED...
03
L18: H -1.52470410 -2.01332417 1.12039758
L19: H -2.91193013 -0.17469010 0.27907941
L20: H -1.93693538 1.80564860 -0.78967133
L21: H 0.51927533 1.96515104 -1.03135032
- [geometry] job=benzyl_cation_CH3_opt secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.xyz
L3: atom_count=17; formula=C8H9; coordinate_sha256=1b4b447f61
...CONTENT_TRUNCATED...
1
L21: H -3.41580484 1.15730555 -0.42812394
L22: H -3.55839862 -0.66754593 -0.28236997
L23: H -1.23473405 2.24546211 -0.30060203
L24: H 1.20128399 2.06216539 -0.04279538

### E007 — Substrate and carbocation charge and multiplicity
- [geometry] job=benzyl_cation_H_opt secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_opt.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=f9459eaa91f0641d89
...CONTENT_TRUNCATED...
085903
L18: H -1.52470410 -2.01332417 1.12039758
L19: H -2.91193013 -0.17469010 0.27907941
L20: H -1.93693538 1.80564860 -0.78967133
L21: H 0.51927533 1.96515104 -1.03135032
- [geometry] job=benzyl_cation_CH3_opt secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.xyz
L3: atom_count=17; formula=C8H9; coordinate_sha256=1b4b447f615023
...CONTENT_TRUNCATED...
20961
L21: H -3.41580484 1.15730555 -0.42812394
L22: H -3.55839862 -0.66754593 -0.28236997
L23: H -1.23473405 2.24546211 -0.30060203
L24: H 1.20128399 2.06216539 -0.04279538

### E008 — Ring-hydrogen isotope sites and molecular connectivity
- [geometry] job=benzyl_cation_H_opt secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_opt.xyz
L3: atom_count=14; formula=C7H7; coordinate_sha256=f9459eaa91
...CONTENT_TRUNCATED...
18: H -1.52470410 -2.01332417 1.12039758
L19: H -2.91193013 -0.17469010 0.27907941
L20: H -1.93693538 1.80564860 -0.78967133
L21: H 0.51927533 1.96515104 -1.03135032
- [geometry] job=benzyl_cation_CH3_opt secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_opt.xyz
L3: atom_count=17; formula=C8H9; coordinate_sha256=1b4b44
...CONTENT_TRUNCATED...
1: H -3.41580484 1.15730555 -0.42812394
L22: H -3.55839862 -0.66754593 -0.28236997
L23: H -1.23473405 2.24546211 -0.30060203
L24: H 1.20128399 2.06216539 -0.04279538

### E009 — Non-deuterated benzyl chloride optimization and vibrational analysis
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary fr
...CONTENT_TRUNCATED...
6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optim
...CONTENT_TRUNCATED...
-31G(d) OPT FREQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44, 402.
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E010 — Non-deuterated carbocation optimization and vibrational analysis
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginar
...CONTENT_TRUNCATED...
G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz
...CONTENT_TRUNCATED...
! HF 6-31G(d) OPT FREQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44,
...CONTENT_TRUNCATED...
7       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E011 — Implicit-water settings across substrate, carbocation, and isotope branches
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary frequen
...CONTENT_TRUNCATED...
h HF/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometr
...CONTENT_TRUNCATED...
REQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44, 402.92, 4
...CONTENT_TRUNCATED...
9:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E012 — Non-deuterated termination, Hessians, and thermal output
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary
...CONTENT_TRUNCATED...
31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optim
...CONTENT_TRUNCATED...
6-31G(d) OPT FREQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44, 40
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E013 — Hessian provenance for isotope-mass reweighting
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary frequen
...CONTENT_TRUNCATED...
h HF/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry
...CONTENT_TRUNCATED...
REQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44, 402.92, 4
...CONTENT_TRUNCATED...
9:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E014 — Mass-dependent frequencies and deuterated thermal corrections
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary
...CONTENT_TRUNCATED...
1G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (o
...CONTENT_TRUNCATED...
F 6-31G(d) OPT FREQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44, 4
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E015 — Atom-specific deuterium mass assignments
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary frequenc
...CONTENT_TRUNCATED...
th HF/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometr
...CONTENT_TRUNCATED...
Q CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44, 402.92, 46
...CONTENT_TRUNCATED...
29:      27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E016 — Deuterated benzyl chloride thermal corrections and Gibbs energies
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary fre
...CONTENT_TRUNCATED...
/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimize
...CONTENT_TRUNCATED...
31G(d) OPT FREQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44, 402.9
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E017 — Deuterated carbocation thermal corrections and Gibbs energies
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary fre
...CONTENT_TRUNCATED...
/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimize
...CONTENT_TRUNCATED...
31G(d) OPT FREQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44, 402.9
...CONTENT_TRUNCATED...
27       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E018 — Substituent-branch coverage and missing thermochemical data
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imagi
...CONTENT_TRUNCATED...
) and CPCM(water) ; # Output: benzyl_chloride_OCH3
...CONTENT_TRUNCATED...
an file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:4 ::
L1: Exact ORCA result section: vibrational_frequencies
L2: Source: secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out
L3: Job: benzyl_cation_CH
...CONTENT_TRUNCATED...
0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E019 — H/D temperature and standard-state conventions
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=51 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 38.62, 122.15, 268.46, 322.79, 341.44, 402.92,
...CONTENT_TRUNCATED...
:      27       0.000000   0.000000   0.0000
...CONTENT_TRUNCATED...
0   0.000000   0.000000
- [structured] job=benzyl_cation_H normal=True secondary_KIE_study/benzyl_cation_H/benzyl_cation_H_deuterium.out#vibrational_frequencies@L232:10 ::
L4: Machine-extracted key facts: this_final_frequency_section_count=42 | frequencies_cm-1=0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 177.07, 340.87, 374.75, 413.96, 548.04, 556.81,
...CONTENT_TRUNCATED...
:      36       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L327:      37       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E020 — Separate-isotopologue electronic-structure and solvent settings
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to rem
...CONTENT_TRUNCATED...
M(water) ; # Output: ben
...CONTENT_TRUNCATED...
t.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [structured] job=benzyl_cation_CH3 normal=True secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out#vibrational_frequencies@L235:8 ::
L2: Source: secondary_KIE_study/benzyl_cation_CH3/benzyl_cation_CH3_deuterium.out
L3: Job: benzyl_cation_CH3; record: common_afdeaf5bd0; normal terminati
...CONTENT_TRUNCATED...
0000   0.000000   0.000000   0.000000   0.000000   0.000000
L103: RAW_L330:      28       0.000000   0.000000   0.000000   0.000000   0.000000   0.000000

### E021 — Non-deuterated benzyl chloride Gibbs energies
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary frequen
...CONTENT_TRUNCATED...
h HF/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secondary KIEs
L21: Secondary kine
...CONTENT_TRUNCATED...
L32: - **Method:** Hartree-Fock (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 

### E022 — Non-deuterated carbocation Gibbs energies
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary frequen
...CONTENT_TRUNCATED...
h HF/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secondary KIEs
L21: Secondary kine
...CONTENT_TRUNCATED...
L32: - **Method:** Hartree-Fock (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 

### E023 — Deuterated benzyl chloride Gibbs energy derivation
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imagina
...CONTENT_TRUNCATED...
(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secondary KIEs
L21: Seco
...CONTENT_TRUNCATED...
ethod:** Hartree-Fock (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 

### E024 — Deuterated carbocation Gibbs energy derivation
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary freque
...CONTENT_TRUNCATED...
HF/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secondary KIEs
L21: Secondary kin
...CONTENT_TRUNCATED...
32: - **Method:** Hartree-Fock (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 

### E025 — H-isotopologue activation free energies
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary frequency ; #
...CONTENT_TRUNCATED...
EQ with HF/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/benzyl_chloride_NO2/benzyl_chloride_NO2_opt_freq.out:5908 ::
L5903: Forming the augmented Hessian           .... done
L5904: Diagonalizing the augmented Hessian     .... done
L5905: Last element of RFO vector              ....  0.999997985
L
...CONTENT_TRUNCATED...
-----.
L5923:           ----------------------|Geometry convergence|-------------------------
L5924:           Item                value                   Tolerance       Converged

### E026 — D-isotopologue activation free energies
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary frequency ; #
...CONTENT_TRUNCATED...
REQ with HF/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/benzyl_chloride_NO2/benzyl_chloride_NO2_opt_freq.out:5908 ::
L5903: Forming the augmented Hessian           .... done
L5904: Diagonalizing the augmented Hessian     .... done
L5905: Last element of RFO vector              ....  0.999997985
L5
...CONTENT_TRUNCATED...
------.
L5923:           ----------------------|Geometry convergence|-------------------------
L5924:           Item                value                   Tolerance       Converged

### E027 — Kinetic isotope-effect formula and kH/kD convention
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remov
...CONTENT_TRUNCATED...
PCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secondary KIEs
...CONTENT_TRUNCATED...
Hartree-Fock (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 

### E028 — Substituent-resolved kinetic isotope effects
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary frequency ;
...CONTENT_TRUNCATED...
with HF/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secondary KIEs
L21: Secondary kinetic
...CONTENT_TRUNCATED...
ory
L32: - **Method:** Hartree-Fock (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 

### E029 — Substituent dependence of KIE magnitude and direction
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometry to remove imaginary fre
...CONTENT_TRUNCATED...
/6-31G(d) and CPCM(water) ; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secondary KIEs
L21: Secondary
...CONTENT_TRUNCATED...
- **Method:** Hartree-Fock (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 

### E030 — Hybridization, resonance stabilization, and Gibbs-based KIE interpretation
- [structured] job=isotope/Hessian generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1:32 ::
L26: secondary_KIE_study/benzyl_chloride_CH3/benzyl_chloride_CH3_reopt_freq.inp :: # Benzyl chloride CH3 - re-optimization from distorted geometr
...CONTENT_TRUNCATED...
; # Output: benzyl_chloride_OCH3_opt.xyz (optimized geometry), benzyl_chloride_OCH3_opt.hess (Hessian file) ; ! HF 6-31G(d) OPT FREQ CPCM(Water)
- [derived] job= secondary_KIE_study/secondary_KIE_report.md:20 ::
L15:     (sp³)              (sp²)
L16: ```
L17: 
L18: Where R = -H, -CH₃, -OCH₃, or -NO₂ at the para position.
L19: 
L20: ### 1.3 Origin of Secon
...CONTENT_TRUNCATED...
ck (HF)
L33: - **Basis Set:** 6-31G(d)
L34: - **Solvation:** CPCM implicit solvation with water (ε = 78.4)
L35: - **Temperature:** 298.15 K
L36: 

## Agent-delivered final report excerpt
No assistant report text was found.
