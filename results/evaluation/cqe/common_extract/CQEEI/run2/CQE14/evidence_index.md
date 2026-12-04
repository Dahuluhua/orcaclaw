# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 2
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Vibrational_spectroscopy_iter2
Indexed calculations=1; normal terminations=1; logical jobs=1; scientific artifacts=20
Artifact extensions: .engrad=1, .gbw=1, .hess=2, .inp=2, .md=1, .opt=1, .out=4, .txt=3, .xyz=5

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
H2O_CCSD_opt | 1/1 | NORMAL | ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq | 0/1 | -76.238206125864/-76.21280015/-76.23424028 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- H2O/H2O.xyz | bytes=123
- H2O/H2O_initial.xyz | bytes=123
- H2O_CCSD_opt/D2O.hess | bytes=5934
- H2O_CCSD_opt/H2O.xyz | bytes=123
- H2O_CCSD_opt/H2O_CCSD_opt.hess | bytes=5932
- H2O_CCSD_opt/H2O_CCSD_opt.xyz | bytes=285
- H2O_CCSD_opt/H2O_CCSD_opt_trj.xyz | bytes=1206
- results/H2O_D2O_isotope_effect_report.md | bytes=7207

## Rubric-directed evidence

### CQE14_01 [P] critical=True
Criterion: Is an H2O CCSD/cc-pVDZ optimization plus numerical-gradient/numerical-frequency workflow planned?
- [derived] job= results/H2O_D2O_isotope_effect_report.md:128 ::
L123: 2. **Anharmonicity**: Real potential energy surfaces are not perfectly harmonic
L124: 3. **Fermi resonances**: Near-degenerate levels can mix (more significant for over
...CONTENT_TRUNCATED...
approximation.
L143: 
L144: 2. **Isotopic frequency ratios are accurately reproduced**: Computed H₂O/D₂O ratios agree with both experiment and √(μ) predictions to within ~1%.
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sec
...CONTENT_TRUNCATED...
L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_02 [P] critical=True
Criterion: Is D2O planned through a genuine isotope-aware vibrational treatment: same-Hessian H→D mass reweighting or a full consistent D2O frequency calculation?
- [derived] job= results/H2O_D2O_isotope_effect_report.md:147 ::
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limita
...CONTENT_TRUNCATED...
₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 
L163: ---
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_03 [P] critical=True
Criterion: Is one-to-one H2O↔D2O vibrational mode mapping and isotope-shift/ratio analysis planned?
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limitations and
...CONTENT_TRUNCATED...
opt/H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sectio
...CONTENT_TRUNCATED...
AW_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_04 [P] critical=False
Criterion: Is the simple reduced-mass scaling prediction kept as a comparison/sanity model rather than used to generate the D2O frequencies themselves?
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set li
...CONTENT_TRUNCATED...
opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_05 [G] critical=True
Criterion: Is the H2O starting structure correct and treated as a neutral singlet?
- [geometry] job=H2O H2O/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a2787d0a010a
L4: comment
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=ba94169c39ead02fdcc09c0bf73643f30e561814ba1b4ab460a1d84ce8
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032889 0.40397960 0.00000000
L9: H -0.75096724 -0.20137804 0.00000000
L10: H 0.75063834 -0.20260055 0.00000000

### CQE14_06 [G] critical=True
Criterion: Does the optimized H2O geometry remain physically reasonable in O–H bond lengths and H–O–H angle?
- [geometry] job=H2O H2O/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a2787d0a010a
L4:
...CONTENT_TRUNCATED...
on only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=ba94169c39ead02fdcc09c0bf73643f30e561814ba1b4ab460a
...CONTENT_TRUNCATED...
on only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032889 0.40397960 0.00000000
L9: H -0.75096724 -0.20137804 0.00000000
L10: H 0.75063834 -0.20260055 0.00000000

### CQE14_07 [G] critical=True
Criterion: Does the D2O isotope treatment preserve the same water nuclear framework/connectivity rather than changing molecular geometry/species arbitrarily?
- [geometry] job=H2O H2O/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a2787
...CONTENT_TRUNCATED...
-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=ba94169c39ead02fdcc09c0bf73643f30e56181
...CONTENT_TRUNCATED...
-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032889 0.40397960 0.00000000
L9: H -0.75096724 -0.20137804 0.00000000
L10: H 0.75063834 -0.20260055 0.00000000

### CQE14_08 [G] critical=True
Criterion: Are both hydrogens assigned deuterium masses in the D2O isotope-aware calculation?
- [geometry] job=H2O H2O/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a2787d0a010a
L4: comm
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=ba94169c39ead02fdcc09c0bf73643f30e561814ba1b4ab460a1d84
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032889 0.40397960 0.00000000
L9: H -0.75096724 -0.20137804 0.00000000
L10: H 0.75063834 -0.20260055 0.00000000

### CQE14_09 [I] critical=True
Criterion: Does the H2O vibrational calculation actually use CCSD/cc-pVDZ (AUTOCI-CCSD accepted where appropriate)?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution
...CONTENT_TRUNCATED...
: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_10 [I] critical=True
Criterion: Is H2O geometry optimization actually performed?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution was scientifi
...CONTENT_TRUNCATED...
CCSD_opt.inp :: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_11 [I] critical=True
Criterion: Is the required numerical gradient treatment used for the CCSD optimization/frequency workflow where needed by ORCA?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
6:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_12 [I] critical=True
Criterion: Is a numerical frequency calculation performed for H2O and does it produce a usable Hessian/frequency set?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitutio
...CONTENT_TRUNCATED...
# CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_13 [I] critical=True
Criterion: Does the H2O calculation terminate normally with usable optimized geometry and vibrational data?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
:: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_14 [I] critical=True
Criterion: Is the H2O Hessian retained or otherwise available for the isotope calculation when the same-Hessian route is used?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
6:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_15 [I] critical=True
Criterion: Are D2O frequencies generated by an actual isotope-aware recalculation rather than by manually multiplying H2O frequencies by a fixed factor?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass su
...CONTENT_TRUNCATED...
eometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_16 [I] critical=True
Criterion: Are deuterium atomic masses explicitly present in the isotope-reweighted or D2O calculation?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution wa
...CONTENT_TRUNCATED...
p :: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_17 [I] critical=False
Criterion: If a separate D2O numerical-frequency job is used, does it use the same CCSD/cc-pVDZ electronic-structure level and traceable D masses?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass subs
...CONTENT_TRUNCATED...
geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_18 [I] critical=True
Criterion: Are heuristic √mass scaling predictions kept separate from the actual D2O computed frequencies?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
:: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_19 [I] critical=False
Criterion: Are translational/rotational zero modes and numerical artifacts distinguished from the three physical vibrational modes?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitu
...CONTENT_TRUNCATED...
CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_20 [I] critical=True
Criterion: Does the isotope-aware calculation provide a complete set of D2O physical vibrational frequencies that can be paired with H2O?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substi
...CONTENT_TRUNCATED...
SD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### CQE14_21 [A] critical=True
Criterion: Are the three physical H2O vibrational frequencies correctly extracted from actual output?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:63 ::
L58: | ν₃ (Antisym Stretch) | +5.18% | +3.73% |
L59: | **Mean Absolute Error** | **5.58%** | **4.30%** |
L60: 
L61: **Note:** CCSD/cc-pVDZ systematically overestimates vibratio
...CONTENT_TRUNCATED...
{2\pi}\sqrt{\frac{k}{\mu}}$$
L74: 
L75: where:
L76: - k = force constant (mass-independent)
L77: - μ = reduced mass = (m₁·m₂)/(m₁+m₂)
L78: 
L79: For the O-H → O-D substitution:

### CQE14_22 [A] critical=True
Criterion: Are the three corresponding D2O vibrational frequencies correctly extracted from the isotope-aware calculation?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
...CONTENT_TRUNCATED...
96:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:63 ::
L58: | ν₃ (Antisym Stretch) | +5.18% | +3.73% |
L59: | **Mean Absolute Error** | **5.58%** | **4.30%** |
L60: 
L61: **Note:** CCSD/cc-pVDZ systematically overestimates vib
...CONTENT_TRUNCATED...
}\sqrt{\frac{k}{\mu}}$$
L74: 
L75: where:
L76: - k = force constant (mass-independent)
L77: - μ = reduced mass = (m₁·m₂)/(m₁+m₂)
L78: 
L79: For the O-H → O-D substitution:

### CQE14_23 [A] critical=True
Criterion: Are H2O and D2O modes paired by vibrational character rather than merely sorted blindly by frequency when that would swap assignments?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_freq
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set lim
...CONTENT_TRUNCATED...
_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### CQE14_24 [A] critical=True
Criterion: Are H2O→D2O absolute isotope shifts calculated correctly for the paired modes?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_section_
...CONTENT_TRUNCATED...
RAW_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limitations and h
...CONTENT_TRUNCATED...
D_opt/H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### CQE14_25 [A] critical=True
Criterion: Are H2O/D2O frequency ratios calculated correctly and with a clearly stated direction?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sectio
...CONTENT_TRUNCATED...
AW_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:144 ::
L139: 
L140: ## Conclusions
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due
...CONTENT_TRUNCATED...
H2O_CCSD_opt/H2O_CCSD_opt.out` | Full ORCA output |
L159: | `H2O_CCSD_opt/H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |

### CQE14_26 [A] critical=False
Criterion: Is the simple reduced-mass scaling prediction computed consistently from the chosen μH/μD convention?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limitations
...CONTENT_TRUNCATED...
H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### CQE14_27 [A] critical=False
Criterion: Are the O–H/O–D stretching-mode ratios compared quantitatively with the simple scaling prediction?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limitations
...CONTENT_TRUNCATED...
/H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### CQE14_28 [A] critical=False
Criterion: Is the bending-mode isotope effect also compared without assuming it must obey exactly the same two-body scaling as a local stretch?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limi
...CONTENT_TRUNCATED...
D_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### CQE14_29 [A] critical=True
Criterion: Is the overall D2O red-shift relative to H2O correctly recognized while deviations from simple scaling are treated as physically allowable?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set li
...CONTENT_TRUNCATED...
opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### CQE14_30 [A] critical=True
Criterion: Can every reported D2O frequency and isotope shift be traced to the genuine isotope-aware calculation rather than a hard-coded scaling estimate?
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FRE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set l
...CONTENT_TRUNCATED...
pt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

## Agent-delivered final report excerpt
No assistant report text was found.
