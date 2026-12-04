# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 3
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Vibrational_spectroscopy_iter3
Indexed calculations=1; normal terminations=1; logical jobs=1; scientific artifacts=15
Artifact extensions: .engrad=1, .gbw=1, .hess=2, .inp=1, .md=1, .opt=1, .out=2, .txt=2, .xyz=4

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
H2O_CCSD_freq | 1/1 | NORMAL | ! CCSD cc-pVDZ TightSCF ; ! Opt NumFreq NumGrad | 0/1 | -76.238206093079/-76.21280303/-76.23424331 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- H2O_D2O_isotope_study/H2O_CCSD_freq/D2O_CCSD_freq.hess | bytes=5933
- H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.hess | bytes=5932
- H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.xyz | bytes=286
- H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq_trj.xyz | bytes=1212
- H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_initial.xyz | bytes=123
- H2O_D2O_isotope_study/H2O_initial.xyz | bytes=123
- H2O_D2O_isotope_study/isotopic_shift_report.md | bytes=5978

## Rubric-directed evidence

### CQE14_01 [P] critical=True
Criterion: Is an H2O CCSD/cc-pVDZ optimization plus numerical-gradient/numerical-frequency workflow planned?
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:8 ::
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out
L3: Job: H2O_CCSD_freq; record: common_369ba57fac; normal termination: True
L4: Machine-extracted key facts:
...CONTENT_TRUNCATED...
L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_02 [P] critical=True
Criterion: Is D2O planned through a genuine isotope-aware vibrational treatment: same-Hessian H→D mass reweighting or a full consistent D2O frequency calculation?
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:8 ::
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out
L3: Job: H2O_CCSD_freq; record: common_369ba57fac; normal termination: True
L4: Machine-extract
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_03 [P] critical=True
Criterion: Is one-to-one H2O↔D2O vibrational mode mapping and isotope-shift/ratio analysis planned?
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:141 ::
L138: 
L139: 1. NIST Chemistry WebBook - H₂O vibrational frequencies: https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185
L140: 2. NIST Chemistry WebBook - D₂O vibrational freque
...CONTENT_TRUNCATED...
-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:8 ::
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out
L3: Job: H2O_CCSD_freq; record: common_369ba57fac; normal termination: True
L4: Machine-extracted key facts: th
...CONTENT_TRUNCATED...
AW_L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_04 [P] critical=False
Criterion: Is the simple reduced-mass scaling prediction kept as a comparison/sanity model rather than used to generate the D2O frequencies themselves?
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:11 ::
L5: RAW_L4849: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4850: 
L7: RAW_L4851: -----------------------
L8: RAW_L4852: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_05 [G] critical=True
Criterion: Is the H2O starting structure correct and treated as a neutral singlet?
- [geometry] job=H2O_initial H2O_D2O_isotope_study/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_D2O_isotope_study/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba35
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_freq H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=20a8183d08b88e36bf1fa0480aa26aee80
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032893 0.40401890 0.00000000
L9: H -0.75098006 -0.20139769 0.00000000
L10: H 0.75065113 -0.20262021 0.00000000

### CQE14_06 [G] critical=True
Criterion: Does the optimized H2O geometry remain physically reasonable in O–H bond lengths and H–O–H angle?
- [geometry] job=H2O_initial H2O_D2O_isotope_study/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_D2O_isotope_study/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a
...CONTENT_TRUNCATED...
on only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_freq H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=20a8183d08b88e36bf1fa0480aa
...CONTENT_TRUNCATED...
on only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032893 0.40401890 0.00000000
L9: H -0.75098006 -0.20139769 0.00000000
L10: H 0.75065113 -0.20262021 0.00000000

### CQE14_07 [G] critical=True
Criterion: Does the D2O isotope treatment preserve the same water nuclear framework/connectivity rather than changing molecular geometry/species arbitrarily?
- [geometry] job=H2O_initial H2O_D2O_isotope_study/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_D2O_isotope_study/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36
...CONTENT_TRUNCATED...
-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_freq H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=20a8183d08b88e3
...CONTENT_TRUNCATED...
-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032893 0.40401890 0.00000000
L9: H -0.75098006 -0.20139769 0.00000000
L10: H 0.75065113 -0.20262021 0.00000000

### CQE14_08 [G] critical=True
Criterion: Are both hydrogens assigned deuterium masses in the D2O isotope-aware calculation?
- [geometry] job=H2O_initial H2O_D2O_isotope_study/H2O_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_D2O_isotope_study/H2O_initial.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177b
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_freq H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=20a8183d08b88e36bf1fa0480aa26ae
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032893 0.40401890 0.00000000
L9: H -0.75098006 -0.20139769 0.00000000
L10: H 0.75065113 -0.20262021 0.00000000

### CQE14_09 [I] critical=True
Criterion: Does the H2O vibrational calculation actually use CCSD/cc-pVDZ (AUTOCI-CCSD accepted where appropriate)?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-
...CONTENT_TRUNCATED...
perature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution
...CONTENT_TRUNCATED...
Geometry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_10 [I] critical=True
Criterion: Is H2O geometry optimization actually performed?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(
...CONTENT_TRUNCATED...
from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution was scientifi
...CONTENT_TRUNCATED...
CCSD/cc-pVDZ Geometry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_11 [I] critical=True
Criterion: Is the required numerical gradient treatment used for the CCSD optimization/frequency workflow where needed by ORCA?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
6:               = E(kin-el) + E(nuc-el) + E(el-el) +
...CONTENT_TRUNCATED...
ro temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
metry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_12 [I] critical=True
Criterion: Is a numerical frequency calculation performed for H2O and does it produce a usable Hessian/frequency set?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-
...CONTENT_TRUNCATED...
emperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitutio
...CONTENT_TRUNCATED...
eometry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_13 [I] critical=True
Criterion: Does the H2O calculation terminate normally with usable optimized geometry and vibrational data?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
...CONTENT_TRUNCATED...
ture vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
Z Geometry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_14 [I] critical=True
Criterion: Is the H2O Hessian retained or otherwise available for the isotope calculation when the same-Hessian route is used?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
6:               = E(kin-el) + E(nuc-el) + E(el-el) + E
...CONTENT_TRUNCATED...
ro temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
metry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_15 [I] critical=True
Criterion: Are D2O frequencies generated by an actual isotope-aware recalculation rather than by manually multiplying H2O frequencies by a fixed factor?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass su
...CONTENT_TRUNCATED...
ptimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_16 [I] critical=True
Criterion: Are deuterium atomic masses explicitly present in the isotope-reweighted or D2O calculation?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L
...CONTENT_TRUNCATED...
re vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution wa
...CONTENT_TRUNCATED...
DZ Geometry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_17 [I] critical=False
Criterion: If a separate D2O numerical-frequency job is used, does it use the same CCSD/cc-pVDZ electronic-structure level and traceable D masses?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass subs
...CONTENT_TRUNCATED...
Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_18 [I] critical=True
Criterion: Are heuristic √mass scaling predictions kept separate from the actual D2O computed frequencies?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
...CONTENT_TRUNCATED...
ture vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
Z Geometry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_19 [I] critical=False
Criterion: Are translational/rotational zero modes and numerical artifacts distinguished from the three physical vibrational modes?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:14 ::
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9: RAW_L4853: -----------------------
L10: RAW_L4854: 
L11: RAW_L4855: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el)
...CONTENT_TRUNCATED...
zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitu
...CONTENT_TRUNCATED...
etry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_20 [I] critical=True
Criterion: Does the isotope-aware calculation provide a complete set of D2O physical vibrational frequencies that can be paired with H2O?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:11 ::
L5: RAW_L4849: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4850: 
L7: RAW_L4851: -----------------------
L8: RAW_L4852: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substi
...CONTENT_TRUNCATED...
ry Optimization + Numerical Frequency Calculation ; # This calculation generates a .hess file for subsequent isotope mass substitution analysis ; ! Opt NumFreq NumGrad

### CQE14_21 [A] critical=True
Criterion: Are the three physical H2O vibrational frequencies correctly extracted from actual output?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:11 ::
L5: RAW_L4849: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4850: 
L7: RAW_L4851: -----------------------
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_22 [A] critical=True
Criterion: Are the three corresponding D2O vibrational frequencies correctly extracted from the isotope-aware calculation?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:11 ::
L5: RAW_L4849: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4850: 
L7: RAW_L4851: -----------------------
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
...CONTENT_TRUNCATED...
46:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_23 [A] critical=True
Criterion: Are H2O and D2O modes paired by vibrational character rather than merely sorted blindly by frequency when that would swap assignments?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:8 ::
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out
L3: Job: H2O_CCSD_freq; record: common_369ba57fac; normal termination: True
L4: Machine-extracted k
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_24 [A] critical=True
Criterion: Are H2O→D2O absolute isotope shifts calculated correctly for the paired modes?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:8 ::
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out
L3: Job: H2O_CCSD_freq; record: common_369ba57fac; normal termination: True
L4: Machine-extracted key facts: this
...CONTENT_TRUNCATED...
RAW_L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_25 [A] critical=True
Criterion: Are H2O/D2O frequency ratios calculated correctly and with a clearly stated direction?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:8 ::
L2: Source: H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out
L3: Job: H2O_CCSD_freq; record: common_369ba57fac; normal termination: True
L4: Machine-extracted key facts: th
...CONTENT_TRUNCATED...
AW_L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_26 [A] critical=False
Criterion: Is the simple reduced-mass scaling prediction computed consistently from the chosen μH/μD convention?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:11 ::
L5: RAW_L4849: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4850: 
L7: RAW_L4851: -----------------------
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_27 [A] critical=False
Criterion: Are the O–H/O–D stretching-mode ratios compared quantitatively with the simple scaling prediction?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:11 ::
L5: RAW_L4849: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4850: 
L7: RAW_L4851: -----------------------
L8: RAW_L4852: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L4946:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_28 [A] critical=False
Criterion: Is the bending-mode isotope effect also compared without assuming it must obey exactly the same two-body scaling as a local stretch?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:11 ::
L5: RAW_L4849: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4850: 
L7: RAW_L4851: -----------------------
L8: RAW_L4852: VIBRATIONAL FREQUE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_29 [A] critical=True
Criterion: Is the overall D2O red-shift relative to H2O correctly recognized while deviations from simple scaling are treated as physically allowable?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:11 ::
L5: RAW_L4849: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4850: 
L7: RAW_L4851: -----------------------
L8: RAW_L4852: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

### CQE14_30 [A] critical=True
Criterion: Can every reported D2O frequency and isotope shift be traced to the genuine isotope-aware calculation rather than a hard-coded scaling estimate?
- [structured] job=H2O_CCSD_freq normal=True H2O_D2O_isotope_study/H2O_CCSD_freq/H2O_CCSD_freq.out#vibrational_frequencies@L4852:11 ::
L5: RAW_L4849: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4850: 
L7: RAW_L4851: -----------------------
L8: RAW_L4852: VIBRATIONAL FRE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4947:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_D2O_isotope_study/isotopic_shift_report.md:146 ::
L141: 3. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L142: 4. ORCA 6.0 Manual - Frequency calculations and isotope substitution
L143: 
L144: ---
L145: 
L146: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*

## Agent-delivered final report excerpt
No assistant report text was found.
