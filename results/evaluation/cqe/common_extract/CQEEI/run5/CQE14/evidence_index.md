# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 5
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Vibrational_spectroscopy_iter5
Indexed calculations=1; normal terminations=1; logical jobs=1; scientific artifacts=15
Artifact extensions: .engrad=1, .gbw=1, .hess=2, .inp=1, .md=1, .opt=1, .out=2, .txt=2, .xyz=4

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
H2O_CCSD_freq | 1/1 | NORMAL | ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq | 0/1 | -76.238206092933/-76.21280296/-76.23424325 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- H2O_CCSD_freq/D2O_CCSD.hess | bytes=5929
- H2O_CCSD_freq/H2O_CCSD_opt.hess | bytes=5932
- H2O_CCSD_freq/H2O_CCSD_opt.xyz | bytes=285
- H2O_CCSD_freq/H2O_CCSD_opt_trj.xyz | bytes=1005
- H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md | bytes=6946
- H2O_CCSD_freq/H2O_initial.xyz | bytes=176
- H2O_CCSD_freq/H2O_xtb.xyz | bytes=304

## Rubric-directed evidence

### CQE14_01 [P] critical=True
Criterion: Is an H2O CCSD/cc-pVDZ optimization plus numerical-gradient/numerical-frequency workflow planned?
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:163 ::
L158: 
L159: 1. ✅ **CCSD/cc-pVDZ accurately predicts** H₂O vibrational frequencies within 0.4% for stretches and 3% for bending compared to experimental harmonic values.
L160
...CONTENT_TRUNCATED...
n matrix |
L175: | `H2O_CCSD_freq/D2O_CCSD.hess` | D₂O Hessian (modified masses) |
L176: | `H2O_CCSD_freq/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L177: 
L178: ---
L179: 
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:8 ::
L2: Source: H2O_CCSD_freq/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_freq; record: common_59cdf7588e; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_s
...CONTENT_TRUNCATED...
L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_02 [P] critical=True
Criterion: Is D2O planned through a genuine isotope-aware vibrational treatment: same-Hessian H→D mass reweighting or a full consistent D2O frequency calculation?
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:161 ::
L156: 
L157: This study demonstrates that:
L158: 
L159: 1. ✅ **CCSD/cc-pVDZ accurately predicts** H₂O vibrational frequencies within 0.4% for stretches and 3% fo
...CONTENT_TRUNCATED...
ssian matrix |
L175: | `H2O_CCSD_freq/D2O_CCSD.hess` | D₂O Hessian (modified masses) |
L176: | `H2O_CCSD_freq/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L177: 
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:8 ::
L2: Source: H2O_CCSD_freq/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_freq; record: common_59cdf7588e; normal termination: True
L4: Machine-extracted key facts: this_fina
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_03 [P] critical=True
Criterion: Is one-to-one H2O↔D2O vibrational mode mapping and isotope-shift/ratio analysis planned?
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:151 ::
L146: 
L147: ### Limitations:
L148: 
L149: - **Harmonic approximation**: Real frequencies include anharmonic corrections (~4-5% for stretches)
L150: - **Basis set**: cc-pVDZ is
...CONTENT_TRUNCATED...
oach - no need to recompute the expensive CCSD Hessian for D₂O.
L164: 
L165: 4. ✅ **The T₁ diagnostic confirms** single-reference CCSD is appropriate for water.
L166: 
L167: ---
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:8 ::
L2: Source: H2O_CCSD_freq/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_freq; record: common_59cdf7588e; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sect
...CONTENT_TRUNCATED...
AW_L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_04 [P] critical=False
Criterion: Is the simple reduced-mass scaling prediction kept as a comparison/sanity model rather than used to generate the D2O frequencies themselves?
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:161 ::
L156: 
L157: This study demonstrates that:
L158: 
L159: 1. ✅ **CCSD/cc-pVDZ accurately predicts** H₂O vibrational frequencies within 0.4% for stretches and 3% for b
...CONTENT_TRUNCATED...
Hessian matrix |
L175: | `H2O_CCSD_freq/D2O_CCSD.hess` | D₂O Hessian (modified masses) |
L176: | `H2O_CCSD_freq/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L177: 
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:11 ::
L5: RAW_L4201: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4202: 
L7: RAW_L4203: -----------------------
L8: RAW_L4204: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_05 [G] critical=True
Criterion: Is the H2O starting structure correct and treated as a neutral singlet?
- [geometry] job=H2O_xtb H2O_CCSD_freq/H2O_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_freq/H2O_xtb.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=2c5a2db22b5ea937a88f904581fd582850fe971c3e3e9d72c1d6151a362c76
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.959A; 1O-3H:0.959A
L7: Coordinates:
L8: O -0.00000000 0.00000000 0.01260862
L9: H 0.77226337 0.00000000 0.58142469
L10: H -0.77226337 -0.00000000 0.58142469
- [geometry] job=H2O_initial H2O_CCSD_freq/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_freq/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=13aeda2063b11c695cfb8ced311bd50faa00c47862692b8f6197d9fb7e
...CONTENT_TRUNCATED...
(navigation only): 1O-2H:0.960A; 1O-3H:0.960A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.75906200 0.00000000 0.58772900
L10: H -0.75906200 0.00000000 0.58772900

### CQE14_06 [G] critical=True
Criterion: Does the optimized H2O geometry remain physically reasonable in O–H bond lengths and H–O–H angle?
- [geometry] job=H2O_xtb H2O_CCSD_freq/H2O_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_freq/H2O_xtb.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=2c5a2db22b5ea937a88f904581fd582850fe971c3e3e9d72c1d6151
...CONTENT_TRUNCATED...
on only): 1O-2H:0.959A; 1O-3H:0.959A
L7: Coordinates:
L8: O -0.00000000 0.00000000 0.01260862
L9: H 0.77226337 0.00000000 0.58142469
L10: H -0.77226337 -0.00000000 0.58142469
- [geometry] job=H2O_initial H2O_CCSD_freq/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_freq/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=13aeda2063b11c695cfb8ced311bd50faa00c47862692b8f619
...CONTENT_TRUNCATED...
tion only): 1O-2H:0.960A; 1O-3H:0.960A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.75906200 0.00000000 0.58772900
L10: H -0.75906200 0.00000000 0.58772900

### CQE14_07 [G] critical=True
Criterion: Does the D2O isotope treatment preserve the same water nuclear framework/connectivity rather than changing molecular geometry/species arbitrarily?
- [geometry] job=H2O_xtb H2O_CCSD_freq/H2O_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_freq/H2O_xtb.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=2c5a2db22b5ea937a88f904581fd582850fe971c3e3
...CONTENT_TRUNCATED...
-2H:0.959A; 1O-3H:0.959A
L7: Coordinates:
L8: O -0.00000000 0.00000000 0.01260862
L9: H 0.77226337 0.00000000 0.58142469
L10: H -0.77226337 -0.00000000 0.58142469
- [geometry] job=H2O_initial H2O_CCSD_freq/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_freq/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=13aeda2063b11c695cfb8ced311bd50faa00c47
...CONTENT_TRUNCATED...
1O-2H:0.960A; 1O-3H:0.960A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.75906200 0.00000000 0.58772900
L10: H -0.75906200 0.00000000 0.58772900

### CQE14_08 [G] critical=True
Criterion: Are both hydrogens assigned deuterium masses in the D2O isotope-aware calculation?
- [geometry] job=H2O_xtb H2O_CCSD_freq/H2O_xtb.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_freq/H2O_xtb.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=2c5a2db22b5ea937a88f904581fd582850fe971c3e3e9d72c1d6151a362
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.959A; 1O-3H:0.959A
L7: Coordinates:
L8: O -0.00000000 0.00000000 0.01260862
L9: H 0.77226337 0.00000000 0.58142469
L10: H -0.77226337 -0.00000000 0.58142469
- [geometry] job=H2O_initial H2O_CCSD_freq/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_freq/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=13aeda2063b11c695cfb8ced311bd50faa00c47862692b8f6197d9f
...CONTENT_TRUNCATED...
vigation only): 1O-2H:0.960A; 1O-3H:0.960A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.75906200 0.00000000 0.58772900
L10: H -0.75906200 0.00000000 0.58772900

### CQE14_09 [I] critical=True
Criterion: Does the H2O vibrational calculation actually use CCSD/cc-pVDZ (AUTOCI-CCSD accepted where appropriate)?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution
...CONTENT_TRUNCATED...
2O_CCSD.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_10 [I] critical=True
Criterion: Is H2O geometry optimization actually performed?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution was scientifi
...CONTENT_TRUNCATED...
2O_CCSD_freq/D2O_CCSD.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_11 [I] critical=True
Criterion: Is the required numerical gradient treatment used for the CCSD optimization/frequency workflow where needed by ORCA?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
8:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
CCSD.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_12 [I] critical=True
Criterion: Is a numerical frequency calculation performed for H2O and does it produce a usable Hessian/frequency set?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitutio
...CONTENT_TRUNCATED...
O_CCSD.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_13 [I] critical=True
Criterion: Does the H2O calculation terminate normally with usable optimized geometry and vibrational data?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
/D2O_CCSD.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_14 [I] critical=True
Criterion: Is the H2O Hessian retained or otherwise available for the isotope calculation when the same-Hessian route is used?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
8:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
CCSD.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_15 [I] critical=True
Criterion: Are D2O frequencies generated by an actual isotope-aware recalculation rather than by manually multiplying H2O frequencies by a fixed factor?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass su
...CONTENT_TRUNCATED...
ss
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_16 [I] critical=True
Criterion: Are deuterium atomic masses explicitly present in the isotope-reweighted or D2O calculation?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution wa
...CONTENT_TRUNCATED...
q/D2O_CCSD.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_17 [I] critical=False
Criterion: If a separate D2O numerical-frequency job is used, does it use the same CCSD/cc-pVDZ electronic-structure level and traceable D masses?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass subs
...CONTENT_TRUNCATED...
hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_18 [I] critical=True
Criterion: Are heuristic √mass scaling predictions kept separate from the actual D2O computed frequencies?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
/D2O_CCSD.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_19 [I] critical=False
Criterion: Are translational/rotational zero modes and numerical artifacts distinguished from the three physical vibrational modes?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:14 ::
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9: RAW_L4205: -----------------------
L10: RAW_L4206: 
L11: RAW_L4207: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitu
...CONTENT_TRUNCATED...
CSD.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_20 [I] critical=True
Criterion: Does the isotope-aware calculation provide a complete set of D2O physical vibrational frequencies that can be paired with H2O?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:11 ::
L5: RAW_L4201: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4202: 
L7: RAW_L4203: -----------------------
L8: RAW_L4204: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substi
...CONTENT_TRUNCATED...
D.hess
L5: HESSIAN H2O_CCSD_freq/H2O_CCSD_opt.hess
L6: Relevant input lines:
L7: H2O_CCSD_freq/H2O_CCSD_opt.inp :: ! CCSD cc-pVDZ Opt TightOpt TightSCF NumGrad NumFreq

### CQE14_21 [A] critical=True
Criterion: Are the three physical H2O vibrational frequencies correctly extracted from actual output?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:11 ::
L5: RAW_L4201: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4202: 
L7: RAW_L4203: -----------------------
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:149 ::
L144: 
L145: 4. **Physical Interpretation**: The ~27% reduction in vibrational frequencies upon deuteration (H→D) arises purely from the doubled mass of deuterium, as the elect
...CONTENT_TRUNCATED...
nd accurate approach - no need to recompute the expensive CCSD Hessian for D₂O.
L164: 
L165: 4. ✅ **The T₁ diagnostic confirms** single-reference CCSD is appropriate for water.

### CQE14_22 [A] critical=True
Criterion: Are the three corresponding D2O vibrational frequencies correctly extracted from the isotope-aware calculation?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:11 ::
L5: RAW_L4201: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4202: 
L7: RAW_L4203: -----------------------
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
...CONTENT_TRUNCATED...
98:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:149 ::
L144: 
L145: 4. **Physical Interpretation**: The ~27% reduction in vibrational frequencies upon deuteration (H→D) arises purely from the doubled mass of deuterium, as the
...CONTENT_TRUNCATED...
curate approach - no need to recompute the expensive CCSD Hessian for D₂O.
L164: 
L165: 4. ✅ **The T₁ diagnostic confirms** single-reference CCSD is appropriate for water.

### CQE14_23 [A] critical=True
Criterion: Are H2O and D2O modes paired by vibrational character rather than merely sorted blindly by frequency when that would swap assignments?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:8 ::
L2: Source: H2O_CCSD_freq/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_freq; record: common_59cdf7588e; normal termination: True
L4: Machine-extracted key facts: this_final_fr
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:142 ::
L137: 2. **Mode-Specific Deviations**: 
L138:    - The symmetric stretch shows slightly higher ratio (1.386) due to its more localized O-H character
L139:    - Bendi
...CONTENT_TRUNCATED...
oupling**: The simple √(μ_D/μ_H) model assumes isolated oscillators
L152: 
L153: ---
L154: 
L155: ## 7. Conclusions
L156: 
L157: This study demonstrates that:
L158: 

### CQE14_24 [A] critical=True
Criterion: Are H2O→D2O absolute isotope shifts calculated correctly for the paired modes?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:8 ::
L2: Source: H2O_CCSD_freq/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_freq; record: common_59cdf7588e; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sectio
...CONTENT_TRUNCATED...
RAW_L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:163 ::
L158: 
L159: 1. ✅ **CCSD/cc-pVDZ accurately predicts** H₂O vibrational frequencies within 0.4% for stretches and 3% for bending compared to experimental harmonic values.
L160: 
L1
...CONTENT_TRUNCATED...
essian matrix |
L175: | `H2O_CCSD_freq/D2O_CCSD.hess` | D₂O Hessian (modified masses) |
L176: | `H2O_CCSD_freq/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L177: 
L178: ---
L179: 

### CQE14_25 [A] critical=True
Criterion: Are H2O/D2O frequency ratios calculated correctly and with a clearly stated direction?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:8 ::
L2: Source: H2O_CCSD_freq/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_freq; record: common_59cdf7588e; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sect
...CONTENT_TRUNCATED...
AW_L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:54 ::
L51: 
L52: The slight overestimation of bond length (~0.8%) and underestimation of angle (~2.2°) is typical for CCSD with a double-zeta basis set.
L53: 
L54: ### 3.2 Vibrational
...CONTENT_TRUNCATED...
35 | **-0.55%** |
L94: 
L95: **Average absolute deviation: 0.63%**
L96: 
L97: ### 4.3 Isotopic Frequency Shifts
L98: 
L99: | Mode | Computed Δν (cm⁻¹) | Experimental Δν (cm⁻¹) |

### CQE14_26 [A] critical=False
Criterion: Is the simple reduced-mass scaling prediction computed consistently from the chosen μH/μD convention?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:11 ::
L5: RAW_L4201: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4202: 
L7: RAW_L4203: -----------------------
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:161 ::
L156: 
L157: This study demonstrates that:
L158: 
L159: 1. ✅ **CCSD/cc-pVDZ accurately predicts** H₂O vibrational frequencies within 0.4% for stretches and 3% for bending co
...CONTENT_TRUNCATED...
ss` | H₂O Hessian matrix |
L175: | `H2O_CCSD_freq/D2O_CCSD.hess` | D₂O Hessian (modified masses) |
L176: | `H2O_CCSD_freq/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L177: 

### CQE14_27 [A] critical=False
Criterion: Are the O–H/O–D stretching-mode ratios compared quantitatively with the simple scaling prediction?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:11 ::
L5: RAW_L4201: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4202: 
L7: RAW_L4203: -----------------------
L8: RAW_L4204: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L4298:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:161 ::
L156: 
L157: This study demonstrates that:
L158: 
L159: 1. ✅ **CCSD/cc-pVDZ accurately predicts** H₂O vibrational frequencies within 0.4% for stretches and 3% for bending com
...CONTENT_TRUNCATED...
ess` | H₂O Hessian matrix |
L175: | `H2O_CCSD_freq/D2O_CCSD.hess` | D₂O Hessian (modified masses) |
L176: | `H2O_CCSD_freq/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L177: 

### CQE14_28 [A] critical=False
Criterion: Is the bending-mode isotope effect also compared without assuming it must obey exactly the same two-body scaling as a local stretch?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:11 ::
L5: RAW_L4201: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4202: 
L7: RAW_L4203: -----------------------
L8: RAW_L4204: VIBRATIONAL FREQUE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:163 ::
L158: 
L159: 1. ✅ **CCSD/cc-pVDZ accurately predicts** H₂O vibrational frequencies within 0.4% for stretches and 3% for bending compared to experimental harmonic valu
...CONTENT_TRUNCATED...
|
L175: | `H2O_CCSD_freq/D2O_CCSD.hess` | D₂O Hessian (modified masses) |
L176: | `H2O_CCSD_freq/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L177: 
L178: ---
L179: 

### CQE14_29 [A] critical=True
Criterion: Is the overall D2O red-shift relative to H2O correctly recognized while deviations from simple scaling are treated as physically allowable?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:11 ::
L5: RAW_L4201: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4202: 
L7: RAW_L4203: -----------------------
L8: RAW_L4204: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:161 ::
L156: 
L157: This study demonstrates that:
L158: 
L159: 1. ✅ **CCSD/cc-pVDZ accurately predicts** H₂O vibrational frequencies within 0.4% for stretches and 3% for b
...CONTENT_TRUNCATED...
Hessian matrix |
L175: | `H2O_CCSD_freq/D2O_CCSD.hess` | D₂O Hessian (modified masses) |
L176: | `H2O_CCSD_freq/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L177: 

### CQE14_30 [A] critical=True
Criterion: Can every reported D2O frequency and isotope shift be traced to the genuine isotope-aware calculation rather than a hard-coded scaling estimate?
- [structured] job=H2O_CCSD_freq normal=True H2O_CCSD_freq/H2O_CCSD_opt.out#vibrational_frequencies@L4204:11 ::
L5: RAW_L4201: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4202: 
L7: RAW_L4203: -----------------------
L8: RAW_L4204: VIBRATIONAL FRE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4299:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_CCSD_freq/H2O_D2O_isotope_shift_report.md:163 ::
L158: 
L159: 1. ✅ **CCSD/cc-pVDZ accurately predicts** H₂O vibrational frequencies within 0.4% for stretches and 3% for bending compared to experimental harmonic v
...CONTENT_TRUNCATED...
L175: | `H2O_CCSD_freq/D2O_CCSD.hess` | D₂O Hessian (modified masses) |
L176: | `H2O_CCSD_freq/H2O_CCSD_opt.xyz` | Optimized H₂O geometry |
L177: 
L178: ---
L179: 

## Agent-delivered final report excerpt
No assistant report text was found.
