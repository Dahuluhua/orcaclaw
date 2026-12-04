---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE03", "run_id": "2", "display_digest": "9fe7adef9cbdec1902427a0d6e2cf24cab0085c0cb28cba03e47a23b23a06cca", "source_bundle_digest": "e42493f78af809e59d40ab9fcad151e7df4a6f28be29e283a6e24d8b5f6fbcce", "source_index_digest": "b57971b3f543506e8f89514b44c5a242fc0c2085e062c62e7de271ed4c404497"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE03
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: N-oxide radical SOMO and spin density
Physical run: 2
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Orbitals_and_Densities_iter2
Indexed calculations=2; normal terminations=2; logical jobs=2; scientific artifacts=36
Artifact extensions: .cube=4, .engrad=2, .gbw=2, .hess=2, .inp=2, .md=1, .opt=2, .out=4, .png=8, .txt=3, .xyz=6

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
piperidine_N_oxide_radical | 1/1 | NORMAL | ! UHF cc-pVDZ Opt Freq | 0/2 | -324.433557656024/-324.26601446/-324.30351861 | 0.0;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;THERMOCHEMISTRY |
pyridinium_N_oxide_cation_radical | 1/1 | NORMAL | ! UHF cc-pVDZ Opt Freq | 1/2 | -321.274761359740/-321.17089386/-321.20529255 | 0.0;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;THERMOCHEMISTRY |

## High-value scientific sidecars
- final_report/N_oxide_radical_analysis_report.md | bytes=9280
- final_report/piperidine_somo.png | bytes=300815
- final_report/piperidine_spindens.png | bytes=262091
- final_report/pyridinium_somo.png | bytes=312453
- final_report/pyridinium_spindens.png | bytes=296480
- piperidine_N_oxide_radical/piperidine_N_oxide_radical_initial.xyz | bytes=684
- piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.hess | bytes=121485
- piperidine_N_
...CONTENT_TRUNCATED...
pt.hess | bytes=63410
- pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz | bytes=987
- pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt_trj.xyz | bytes=3906
- pyridinium_N_oxide_cation_radical/pyridinium_somo.png | bytes=312453
- pyridinium_N_oxide_cation_radical/pyridinium_spindens.png | bytes=296480
- pyridinium_N_oxide_cation_radical/somo.cube | bytes=14170891
- pyridinium_N_oxide_cation_radical/spindens.cube | bytes=908058

## Scientific evidence sections

### E001 — UHF/cc-pVDZ geometry-optimization plan for the piperidine N-oxide radical and pyridinium N-oxide cation radical
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized g
...CONTENT_TRUNCATED...
ces
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202
...CONTENT_TRUNCATED...
ulations with ORCA 6.0*
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3:
...CONTENT_TRUNCATED...
ary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.

### E002 — SOMO and spin-density generation and visualization plan for both N-oxide radicals
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized geometry |
...CONTENT_TRUNCATED...
am references
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: species |
...CONTENT_TRUNCATED...
tion boundary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.

### E003 — Spin-contamination diagnostics and response planning for both open-shell wavefunctions
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized g
...CONTENT_TRUNCATED...
ces
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202
...CONTENT_TRUNCATED...
ulations with ORCA 6.0*
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3:
...CONTENT_TRUNCATED...
ary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.

### E004 — Wavefunction-reliability considerations in radical-stability comparison planning
- [derived] job= final_report/N_oxide_radical_analysis_report.md:158 ::
L153: |--------|------------|------------|
L154: | **Adequacy** | Good | Questionable |
L155: | **Spin Contamination** | Acceptable | Problematic |
L156: | **Rec
...CONTENT_TRUNCATED...
(B3LYP or better) is recommended for piperidine, while multireference methods (CASSCF) may
...CONTENT_TRUNCATED...
e pyridinium radical.
L174: 
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:7 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds
...CONTENT_TRUNCATED...
: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.

### E005 — Piperidine N-oxide radical connectivity and constitutional identity
- [geometry] job=piperidine_N_oxide_radical_opt piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.xyz
L3: atom_count=17; formula=C5H10NO; coordinate_sha256=9285fc48e26
...CONTENT_TRUNCATED...
650
L21: H -2.40792975 -0.29938300 -0.41007110
L22: H -1.40964280 -0.52403989 1.02232715
L23: H -1.46248725 1.88052778 0.52447709
L24: H -0.97734719 1.57974409 -1.14919124
- [geometry] job=piperidine_N_oxide_radical_initial piperidine_N_oxide_radical/piperidine_N_oxide_radical_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: piperidine_N_oxide_radical/piperidine_N_oxide_radical_initial.xyz
L3: atom_count=17; formula=C5H10NO; coordinate_sha256=8d6bbe2
...CONTENT_TRUNCATED...
200
L21: H -2.39763000 -0.28088700 -0.41654500
L22: H -1.39418700 -0.49323100 1.05926200
L23: H -1.52075900 1.91091200 0.46598500
L24: H -0.98071600 1.57854600 -1.20565800

### E006 — Charge 0 and doublet multiplicity specifications for the piperidine N-oxide radical
- [geometry] job=piperidine_N_oxide_radical_opt piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.xyz
L3: atom_count=17; formula=C5H10NO; coordinate_sha256=9285fc48e269601b252e
...CONTENT_TRUNCATED...
-0.67949650
L21: H -2.40792975 -0.29938300 -0.41007110
L22: H -1.40964280 -0.52403989 1.02232715
L23: H -1.46248725 1.88052778 0.52447709
L24: H -0.97734719 1.57974409 -1.14919124
- [geometry] job=piperidine_N_oxide_radical_initial piperidine_N_oxide_radical/piperidine_N_oxide_radical_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: piperidine_N_oxide_radical/piperidine_N_oxide_radical_initial.xyz
L3: atom_count=17; formula=C5H10NO; coordinate_sha256=8d6bbe2c60fb526d
...CONTENT_TRUNCATED...
-0.59556200
L21: H -2.39763000 -0.28088700 -0.41654500
L22: H -1.39418700 -0.49323100 1.05926200
L23: H -1.52075900 1.91091200 0.46598500
L24: H -0.98071600 1.57854600 -1.20565800

### E007 — Pyridinium N-oxide cation-radical aromatic connectivity and atomic identities
- [geometry] job=pyridinium_N_oxide_cation_radical_opt pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz
L3: atom_count=12; formula=C5H5NO; coordinate_s
...CONTENT_TRUNCATED...
7
L16: H -1.08728101 -2.23734361 -0.03494685
L1
...CONTENT_TRUNCATED...
9: H -1.36613292 2.07907309 -0.01560404
- [geometry] job=pyridinium_N_oxide_cation_radical_initial pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_initial.xyz
L3: atom_count=12; formula=C5H5NO; coordina
...CONTENT_TRUNCATED...
0
L16: H -1.11252600 -2.22501500 -0.03539200
L17: H 1.35959300 -2.03736900 0.01572500
L18: H 1.08616200 2.19514400 0.03467700
L19: H -1.38958300 2.06360400 -0.01616100

### E008 — Charge +1 and doublet multiplicity specifications for the pyridinium N-oxide cation radical
- [geometry] job=pyridinium_N_oxide_cation_radical_opt pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz
L3: atom_count=12; formula=C5H5NO; coordinate_sha256=aa53a
...CONTENT_TRUNCATED...
-0.05133347
L16: H -1.08728101 -2.23734361 -0.03494685
L17: H 1.42977546 -1.97
...CONTENT_TRUNCATED...
907309 -0.01560404
- [geometry] job=pyridinium_N_oxide_cation_radical_initial pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_initial.xyz
L3: atom_count=12; formula=C5H5NO; coordinate_sha256=8
...CONTENT_TRUNCATED...
-0.05146800
L16: H -1.11252600 -2.22501500 -0.03539200
L17: H 1.35959300 -2.03736900 0.01572500
L18: H 1.08616200 2.19514400 0.03467700
L19: H -1.38958300 2.06360400 -0.01616100

### E009 — Piperidine N-oxide optimization inputs and UHF/HF open-shell cc-pVDZ treatment
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: species |
...CONTENT_TRUNCATED...
ion boundary: the contaminated
...CONTENT_TRUNCATED...
antitative energetics.
- [structured] job=piperidine_N_oxide_radical normal=True piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.out#atomic_populations@L21730:35 ::
L29: RAW_L21753: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L30: RAW_L21754: -----------------------------------------------------
L31: RAW_L21755: CHARGE
L32: RA
...CONTENT_TRUNCATED...
:     0.014482
L78: RAW_L21802:       dyz     :     0.008055
L79: RAW_L21803:       dx2y2   :     0.021639
L80: RAW_L21804:       dxy     :     0.016323
L81: RAW_L21805: 

### E010 — Pyridinium N-oxide cation-radical optimization inputs and UHF/HF open-shell cc-pVDZ treatment
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: speci
...CONTENT_TRUNCATED...
boundary: the contam
...CONTENT_TRUNCATED...
energetics.
- [structured] job=pyridinium_N_oxide_cation_radical normal=True pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.out#atomic_populations@L15013:30 ::
L24: RAW_L15031: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L25: RAW_L15032: -----------------------------------------------------
L26: RAW_L15033: CHARGE
L27
...CONTENT_TRUNCATED...
2.543949
L79: RAW_L15086:       px      :     0.891053
L80: RAW_L15087:       py      :     0.798236
L81: RAW_L15088:       dz2     :     0.005450  d :     0.100512

### E011 — Piperidine N-oxide geometry-optimization convergence and structural output
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: species | final_<S
...CONTENT_TRUNCATED...
terpretation boundary: the contaminated UHF result remains
...CONTENT_TRUNCATED...
tics.
- [structured] job=piperidine_N_oxide_radical normal=True piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.out#atomic_populations@L21730:35 ::
L29: RAW_L21753: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L30: RAW_L21754: -----------------------------------------------------
L31: RAW_L21755: CHARGE
L32: RAW_L21756:
...CONTENT_TRUNCATED...
dxz     :     0.014482
L78: RAW_L21802:       dyz     :     0.008055
L79: RAW_L21803:       dx2y2   :     0.021639
L80: RAW_L21804:       dxy     :     0.016323
L81: RAW_L21805: 

### E012 — Pyridinium N-oxide geometry-optimization convergence and structural output
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: species | final_<S
...CONTENT_TRUNCATED...
terpretation boundary: the contaminated UHF result remains
...CONTENT_TRUNCATED...
pyridinium_N_oxide_cation_radical normal=True pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.out#atomic_populations@L15013:30 ::
L24: RAW_L15031: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L25: RAW_L15032: -----------------------------------------------------
L26: RAW_L15033: CHARGE
L27: RAW_L15034:
...CONTENT_TRUNCATED...
0.854660  p :     2.543949
L79: RAW_L15086:       px      :     0.891053
L80: RAW_L15087:       py      :     0.798236
L81: RAW_L15088:       dz2     :     0.005450  d :     0.100512

### E013 — Piperidine N-oxide SCF convergence and open-shell wavefunction evidence
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:7 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendat
...CONTENT_TRUNCATED...
retation boundary: the contaminated UHF result
...CONTENT_TRUNCATED...
ergetics.
- [structured] job=piperidine_N_oxide_radical normal=True piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.out#atomic_populations@L21730:35 ::
L29: RAW_L21753: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L30: RAW_L21754: -----------------------------------------------------
L31: RAW_L21755: CHARGE
L32: RAW_L21
...CONTENT_TRUNCATED...
dxz     :     0.014482
L78: RAW_L21802:       dyz     :     0.008055
L79: RAW_L21803:       dx2y2   :     0.021639
L80: RAW_L21804:       dxy     :     0.016323
L81: RAW_L21805: 

### E014 — Pyridinium N-oxide SCF convergence and open-shell wavefunction evidence
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:7 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendat
...CONTENT_TRUNCATED...
retation boundary: the contaminated UHF result
...CONTENT_TRUNCATED...
ed] job=pyridinium_N_oxide_cation_radical normal=True pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.out#atomic_populations@L15013:30 ::
L24: RAW_L15031: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L25: RAW_L15032: -----------------------------------------------------
L26: RAW_L15033: CHARGE
L27: RAW_L15
...CONTENT_TRUNCATED...
4660  p :     2.543949
L79: RAW_L15086:       px      :     0.891053
L80: RAW_L15087:       py      :     0.798236
L81: RAW_L15088:       dz2     :     0.005450  d :     0.100512

### E015 — Piperidine N-oxide SOMO cube and orbital artifacts, including GBW-derived data
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:7 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA reco
...CONTENT_TRUNCATED...
n boundary: the contaminat
...CONTENT_TRUNCATED...
quantitative energetics.
- [structured] job=piperidine_N_oxide_radical normal=True piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.out#atomic_populations@L21730:29 ::
L23: RAW_L21747:   15 H :    0.050557    0.001885
L24: RAW_L21748:   16 H :    0.029699    0.001866
L25: RAW_L21749: Sum of atomic charges         :    0.0000000
L26: RAW_
...CONTENT_TRUNCATED...
:     0.014482
L78: RAW_L21802:       dyz     :     0.008055
L79: RAW_L21803:       dx2y2   :     0.021639
L80: RAW_L21804:       dxy     :     0.016323
L81: RAW_L21805: 

### E016 — Piperidine N-oxide spin-density cubes and associated artifacts
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: species | final
...CONTENT_TRUNCATED...
pretation boundary: the contaminated UHF result rema
...CONTENT_TRUNCATED...
rgetics.
- [structured] job=piperidine_N_oxide_radical normal=True piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.out#atomic_populations@L21730:35 ::
L29: RAW_L21753: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L30: RAW_L21754: -----------------------------------------------------
L31: RAW_L21755: CHARGE
L32: RAW_L217
...CONTENT_TRUNCATED...
dxz     :     0.014482
L78: RAW_L21802:       dyz     :     0.008055
L79: RAW_L21803:       dx2y2   :     0.021639
L80: RAW_L21804:       dxy     :     0.016323
L81: RAW_L21805: 

### E017 — Pyridinium N-oxide SOMO cube and orbital artifacts, including GBW-derived data
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:7 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendati
...CONTENT_TRUNCATED...
pretation boundary: the contaminated UHF result rema
...CONTENT_TRUNCATED...
] job=pyridinium_N_oxide_cation_radical normal=True pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.out#atomic_populations@L15013:30 ::
L24: RAW_L15031: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L25: RAW_L15032: -----------------------------------------------------
L26: RAW_L15033: CHARGE
L27: RAW_L150
...CONTENT_TRUNCATED...
54660  p :     2.543949
L79: RAW_L15086:       px      :     0.891053
L80: RAW_L15087:       py      :     0.798236
L81: RAW_L15088:       dz2     :     0.005450  d :     0.100512

### E018 — Pyridinium N-oxide spin-density cubes and associated artifacts
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: species | final
...CONTENT_TRUNCATED...
pretation boundary: the contaminated UHF result rema
...CONTENT_TRUNCATED...
] job=pyridinium_N_oxide_cation_radical normal=True pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.out#atomic_populations@L15013:30 ::
L24: RAW_L15031: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L25: RAW_L15032: -----------------------------------------------------
L26: RAW_L15033: CHARGE
L27: RAW_L150
...CONTENT_TRUNCATED...
54660  p :     2.543949
L79: RAW_L15086:       px      :     0.891053
L80: RAW_L15087:       py      :     0.798236
L81: RAW_L15088:       dz2     :     0.005450  d :     0.100512

### E019 — Doublet orbital occupations and SOMO selection for visualization
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:7 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document ad
...CONTENT_TRU
...CONTENT_TRUNCATED...
ted unconditionally for quantitative energetics.
- [structured] job=piperidine_N_oxide_radical normal=True piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.out#atomic_populations@L21730:35 ::
L29: RAW_L21753: MULLIKEN REDUCED ORBITAL CHARGES AND SPIN POPULATIONS
L30: RAW_L21754: -----------------------------------------------------
L31: RAW_L21755:
...CONTENT_TRUNCATED...
482
L78: RAW_L21802:       dyz     :     0.008055
L79: RAW_L21803:       dx2y2   :     0.021639
L80: RAW_L21804:       dxy     :     0.016323
L81: RAW_L21805: 

### E020 — Provenance and species identity in spin-contamination treatments using UNO/UCO, SCF alternatives, or additional methods
- [orca_input] job=piperidine_N_oxide_radical normal=True piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.inp:19 ::
L17: end
L18: 
L19: * xyzfile 0 2 piperidine_N_oxide_radical_initial.xyz
- [orca_input] job=pyridinium_N_oxide_cation_radical normal=True pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.inp:19 ::
L17: end
L18: 
L19: * xyzfile 1 2 pyridinium_N_oxide_cation_radical_initial.xyz

### E021 — Piperidine N-oxide final ⟨S²⟩ extraction and output provenance
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:5 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendat
...CONTENT_TRUNCATED...
retation boundary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized geometry |
L187
...CONTENT_TRUNCATED...
rogram references
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

### E022 — Pyridinium N-oxide final ⟨S²⟩ extraction and output provenance
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:6 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendat
...CONTENT_TRUNCATED...
retation boundary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized geometry |
L187
...CONTENT_TRUNCATED...
rogram references
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

### E023 — Chemical context and threshold rationale in spin-contamination interpretation
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: species
...CONTENT_TRUNCATED...
n boundary: the contaminat
...CONTENT_TRUNCATED...
ive spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized geometry
...CONTENT_TRUNCATED...
references
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

### E024 — Piperidine N-oxide SOMO visualization and interpretation evidence
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:5 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recomm
...CONTENT_TRUNCATED...
ion boundary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized geometry |
...CONTENT_TRUNCATED...
m references
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

### E025 — Piperidine N-oxide spin-density distribution and interpretation evidence
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: species | final
...CONTENT_TRUNCATED...
pretation boundary: the contaminated UHF result re
...CONTENT_TRUNCATED...
diagnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized geometry |
L187:
...CONTENT_TRUNCATED...
program references
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

### E026 — Pyridinium N-oxide SOMO visualization and interpretation evidence
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:6 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation
...CONTENT_TRUNCATED...
erpretation boundary: the contaminated UHF result remai
...CONTENT_TRUNCATED...
gnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized geometry |
L187: |
...CONTENT_TRUNCATED...
0 program references
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

### E027 — Pyridinium N-oxide spin-density distribution and interpretation evidence
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3: species | final
...CONTENT_TRUNCATED...
pretation boundary: the contaminated UHF result re
...CONTENT_TRUNCATED...
diagnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:190 ::
L185: | `piperidine_spindens.png` | Spin density visualization |
L186: | `pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.xyz` | Optimized geometry |
L187:
...CONTENT_TRUNCATED...
program references
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

### E028 — Computed-density comparison of N–O localization and aromatic-ring delocalization
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:5 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document ad
...CONTENT_TRUNCATED...
the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:188 ::
L183: | `piperidine_N_oxide_radical/somo.cube` | SOMO cube file |
L184: | `piperidine_somo.png` | SOMO visualization |
L185: | `piperidine_spindens.png` | Spin
...CONTENT_TRUNCATED...
198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

### E029 — Spin contamination, wavefunction reliability, and limits on radical-stability conclusions
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:7 ::
L1: Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds
...CONTENT_TRUNCATED...
y: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:202 ::
L197: - ORCA 6.0 program references
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

### E030 — Species-specific cube, GBW, and output provenance for orbital and density interpretations
- [structured] job=piperidine/pyridinium UHF diagnostics normal=True generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1:8 ::
L2: For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
L3:
...CONTENT_TRUNCATED...
ary: t
...CONTENT_TRUNCATED...
as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
- [derived] job= final_report/N_oxide_radical_analysis_report.md:186 ::
L181: | `piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.xyz` | Optimized geometry |
L182: | `piperidine_N_oxide_radical/spindens.cube` | Spin density cub
...CONTENT_TRUNCATED...
ces
L198: - Literature on nitroxide radical stability and spin density
L199: 
L200: ---
L201: 
L202: *Report generated using UHF/cc-pVDZ calculations with ORCA 6.0*

## Agent-delivered final report excerpt
No assistant report text was found.
