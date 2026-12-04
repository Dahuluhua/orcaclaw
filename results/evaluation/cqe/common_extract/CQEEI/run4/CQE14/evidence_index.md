# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 4
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Vibrational_spectroscopy_iter4
Indexed calculations=1; normal terminations=1; logical jobs=1; scientific artifacts=15
Artifact extensions: .engrad=1, .gbw=1, .hess=2, .inp=1, .md=1, .opt=1, .out=2, .png=1, .txt=2, .xyz=3

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
H2O_opt | 1/1 | NORMAL | ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq | 0/1 | -76.238206093078/-76.21280303/-76.23424331 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- H2O_opt/D2O.hess | bytes=5931
- H2O_opt/H2O.xyz | bytes=123
- H2O_opt/H2O_D2O_isotopic_shift_report.md | bytes=6654
- H2O_opt/H2O_opt.hess | bytes=5932
- H2O_opt/H2O_opt.xyz | bytes=280
- H2O_opt/H2O_opt_trj.xyz | bytes=1176
- H2O_opt/isotopic_shift_analysis.png | bytes=213306

## Rubric-directed evidence

### CQE14_01 [P] critical=True
Criterion: Is an H2O CCSD/cc-pVDZ optimization plus numerical-gradient/numerical-frequency workflow planned?
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H2O_opt/D2O.
...CONTENT_TRUNCATED...
007 (1989)
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:8 ::
L2: Source: H2O_opt/H2O_opt.out
L3: Job: H2O_opt; record: common_3b6b0cb044; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_section_count=9 |
...CONTENT_TRUNCATED...
L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_02 [P] critical=True
Criterion: Is D2O planned through a genuine isotope-aware vibrational treatment: same-Hessian H→D mass reweighting or a full consistent D2O frequency calculation?
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: |
...CONTENT_TRUNCATED...
63: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:8 ::
L2: Source: H2O_opt/H2O_opt.out
L3: Job: H2O_opt; record: common_3b6b0cb044; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_secti
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_03 [P] critical=True
Criterion: Is one-to-one H2O↔D2O vibrational mode mapping and isotope-shift/ratio analysis planned?
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H2O_opt/D2O.hes
...CONTENT_TRUNCATED...
, 1007 (1989)
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:8 ::
L2: Source: H2O_opt/H2O_opt.out
L3: Job: H2O_opt; record: common_3b6b0cb044; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_section_count=9 | fre
...CONTENT_TRUNCATED...
AW_L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_04 [P] critical=False
Criterion: Is the simple reduced-mass scaling prediction kept as a comparison/sanity model rather than used to generate the D2O frequencies themselves?
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:145 ::
L140: 
L141: 4. **The small deviation from experiment** (~1.2% in isotopic ratios) indicates anharmonic effects play a minor but measurable role in H₂O/D₂O isotope
...CONTENT_TRUNCATED...
://webbook.nist.gov)
L160: 2. Shimanouchi, T. "Tables of Molecular Vibrational Frequencies" NSRDS-NBS 39
L161: 3. ORCA 6.0 Manual - Numerical frequency calculations
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:11 ::
L5: RAW_L4839: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4840: 
L7: RAW_L4841: -----------------------
L8: RAW_L4842: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### CQE14_05 [G] critical=True
Criterion: Is the H2O starting structure correct and treated as a neutral singlet?
- [geometry] job=H2O H2O_opt/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_opt/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=2b65119ee1002fe3b963ae618486faa45228a60788a5114b597adb39b77f3042
L4: com
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00893500 0.40402200 0.00000000
L9: H -0.78731300 -0.18469900 0.00000000
L10: H 0.77837800 -0.21932300 0.00000000
- [geometry] job=H2O_opt H2O_opt/H2O_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_opt/H2O_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=127e5d8a5edd51ab272af0e22b2e6a924f7fb690f4cb3e859438a39dba8e1953
L4:
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00893257 0.40391997 0.00000000
L9: H -0.75509860 -0.18536029 0.00000000
L10: H 0.74616603 -0.21855968 0.00000000

### CQE14_06 [G] critical=True
Criterion: Does the optimized H2O geometry remain physically reasonable in O–H bond lengths and H–O–H angle?
- [geometry] job=H2O H2O_opt/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_opt/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=2b65119ee1002fe3b963ae618486faa45228a60788a5114b597adb39b77f3042
...CONTENT_TRUNCATED...
on only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00893500 0.40402200 0.00000000
L9: H -0.78731300 -0.18469900 0.00000000
L10: H 0.77837800 -0.21932300 0.00000000
- [geometry] job=H2O_opt H2O_opt/H2O_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_opt/H2O_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=127e5d8a5edd51ab272af0e22b2e6a924f7fb690f4cb3e859438a39dba8e1
...CONTENT_TRUNCATED...
on only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00893257 0.40391997 0.00000000
L9: H -0.75509860 -0.18536029 0.00000000
L10: H 0.74616603 -0.21855968 0.00000000

### CQE14_07 [G] critical=True
Criterion: Does the D2O isotope treatment preserve the same water nuclear framework/connectivity rather than changing molecular geometry/species arbitrarily?
- [geometry] job=H2O H2O_opt/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_opt/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=2b65119ee1002fe3b963ae618486faa45228a60788a5114b597ad
...CONTENT_TRUNCATED...
-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00893500 0.40402200 0.00000000
L9: H -0.78731300 -0.18469900 0.00000000
L10: H 0.77837800 -0.21932300 0.00000000
- [geometry] job=H2O_opt H2O_opt/H2O_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_opt/H2O_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=127e5d8a5edd51ab272af0e22b2e6a924f7fb690f4cb3e859
...CONTENT_TRUNCATED...
-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00893257 0.40391997 0.00000000
L9: H -0.75509860 -0.18536029 0.00000000
L10: H 0.74616603 -0.21855968 0.00000000

### CQE14_08 [G] critical=True
Criterion: Are both hydrogens assigned deuterium masses in the D2O isotope-aware calculation?
- [geometry] job=H2O H2O_opt/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_opt/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=2b65119ee1002fe3b963ae618486faa45228a60788a5114b597adb39b77f3042
L4:
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00893500 0.40402200 0.00000000
L9: H -0.78731300 -0.18469900 0.00000000
L10: H 0.77837800 -0.21932300 0.00000000
- [geometry] job=H2O_opt H2O_opt/H2O_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_opt/H2O_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=127e5d8a5edd51ab272af0e22b2e6a924f7fb690f4cb3e859438a39dba8e1953
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00893257 0.40391997 0.00000000
L9: H -0.75509860 -0.18536029 0.00000000
L10: H 0.74616603 -0.21855968 0.00000000

### CQE14_09 [I] critical=True
Criterion: Does the H2O vibrational calculation actually use CCSD/cc-pVDZ (AUTOCI-CCSD accepted where appropriate)?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution
...CONTENT_TRUNCATED...
mization with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_10 [I] critical=True
Criterion: Is H2O geometry optimization actually performed?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution was scientifi
...CONTENT_TRUNCATED...
und state optimization with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_11 [I] critical=True
Criterion: Is the required numerical gradient treatment used for the CCSD optimization/frequency workflow where needed by ORCA?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
6:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
ation with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_12 [I] critical=True
Criterion: Is a numerical frequency calculation performed for H2O and does it produce a usable Hessian/frequency set?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitutio
...CONTENT_TRUNCATED...
ization with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_13 [I] critical=True
Criterion: Does the H2O calculation terminate normally with usable optimized geometry and vibrational data?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
timization with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_14 [I] critical=True
Criterion: Is the H2O Hessian retained or otherwise available for the isotope calculation when the same-Hessian route is used?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
6:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
ation with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_15 [I] critical=True
Criterion: Are D2O frequencies generated by an actual isotope-aware recalculation rather than by manually multiplying H2O frequencies by a fixed factor?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass su
...CONTENT_TRUNCATED...
ith numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_16 [I] critical=True
Criterion: Are deuterium atomic masses explicitly present in the isotope-reweighted or D2O calculation?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution wa
...CONTENT_TRUNCATED...
ptimization with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_17 [I] critical=False
Criterion: If a separate D2O numerical-frequency job is used, does it use the same CCSD/cc-pVDZ electronic-structure level and traceable D masses?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass subs
...CONTENT_TRUNCATED...
with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_18 [I] critical=True
Criterion: Are heuristic √mass scaling predictions kept separate from the actual D2O computed frequencies?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
timization with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_19 [I] critical=False
Criterion: Are translational/rotational zero modes and numerical artifacts distinguished from the three physical vibrational modes?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:14 ::
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9: RAW_L4843: -----------------------
L10: RAW_L4844: 
L11: RAW_L4845: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitu
...CONTENT_TRUNCATED...
tion with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_20 [I] critical=True
Criterion: Does the isotope-aware calculation provide a complete set of D2O physical vibrational frequencies that can be paired with H2O?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:11 ::
L5: RAW_L4839: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4840: 
L7: RAW_L4841: -----------------------
L8: RAW_L4842: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substi
...CONTENT_TRUNCATED...
on with numerical gradients followed by frequency analysis ; # to verify true minimum (no imaginary frequencies) ; ! CCSD cc-pVDZ TightSCF TightOpt NumGrad Opt NumFreq

### CQE14_21 [A] critical=True
Criterion: Are the three physical H2O vibrational frequencies correctly extracted from actual output?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:11 ::
L5: RAW_L4839: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4840: 
L7: RAW_L4841: -----------------------
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H2O_opt/D2O.he
...CONTENT_TRUNCATED...
1007 (1989)
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)

### CQE14_22 [A] critical=True
Criterion: Are the three corresponding D2O vibrational frequencies correctly extracted from the isotope-aware calculation?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:11 ::
L5: RAW_L4839: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4840: 
L7: RAW_L4841: -----------------------
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
...CONTENT_TRUNCATED...
36:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H2O_opt/D
...CONTENT_TRUNCATED...
(1989)
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)

### CQE14_23 [A] critical=True
Criterion: Are H2O and D2O modes paired by vibrational character rather than merely sorted blindly by frequency when that would swap assignments?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:8 ::
L2: Source: H2O_opt/H2O_opt.out
L3: Job: H2O_opt; record: common_3b6b0cb044; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_section_c
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H2O
...CONTENT_TRUNCATED...
)
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)

### CQE14_24 [A] critical=True
Criterion: Are H2O→D2O absolute isotope shifts calculated correctly for the paired modes?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:8 ::
L2: Source: H2O_opt/H2O_opt.out
L3: Job: H2O_opt; record: common_3b6b0cb044; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_section_count=9 | frequ
...CONTENT_TRUNCATED...
RAW_L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H2O_opt/D2O.hess`
...CONTENT_TRUNCATED...
90, 1007 (1989)
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)

### CQE14_25 [A] critical=True
Criterion: Are H2O/D2O frequency ratios calculated correctly and with a clearly stated direction?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:8 ::
L2: Source: H2O_opt/H2O_opt.out
L3: Job: H2O_opt; record: common_3b6b0cb044; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_section_count=9 | fre
...CONTENT_TRUNCATED...
AW_L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H2O_opt/D2O.hes
...CONTENT_TRUNCATED...
, 1007 (1989)
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)

### CQE14_26 [A] critical=False
Criterion: Is the simple reduced-mass scaling prediction computed consistently from the chosen μH/μD convention?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:11 ::
L5: RAW_L4839: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4840: 
L7: RAW_L4841: -----------------------
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:17 ::
L12: 
L13: In the harmonic approximation, vibrational frequencies scale as:
L14: 
L15: $$\nu \propto \sqrt{\frac{k}{\mu}}$$
L16: 
L17: where $k$ is the force constant and $\
...CONTENT_TRUNCATED...
: Numerical Hessian (NumFreq) at the optimized geometry
L33: 3. **Isotopic Analysis**: D₂O frequencies computed from the same Hessian with modified masses (m_D = 2.0141 amu)

### CQE14_27 [A] critical=False
Criterion: Are the O–H/O–D stretching-mode ratios compared quantitatively with the simple scaling prediction?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:11 ::
L5: RAW_L4839: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4840: 
L7: RAW_L4841: -----------------------
L8: RAW_L4842: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L4936:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:17 ::
L12: 
L13: In the harmonic approximation, vibrational frequencies scale as:
L14: 
L15: $$\nu \propto \sqrt{\frac{k}{\mu}}$$
L16: 
L17: where $k$ is the force constant and $\m
...CONTENT_TRUNCATED...
*: Numerical Hessian (NumFreq) at the optimized geometry
L33: 3. **Isotopic Analysis**: D₂O frequencies computed from the same Hessian with modified masses (m_D = 2.0141 amu)

### CQE14_28 [A] critical=False
Criterion: Is the bending-mode isotope effect also compared without assuming it must obey exactly the same two-body scaling as a local stretch?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:11 ::
L5: RAW_L4839: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4840: 
L7: RAW_L4841: -----------------------
L8: RAW_L4842: VIBRATIONAL FREQUE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H2O_
...CONTENT_TRUNCATED...
9)
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)

### CQE14_29 [A] critical=True
Criterion: Is the overall D2O red-shift relative to H2O correctly recognized while deviations from simple scaling are treated as physically allowable?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:11 ::
L5: RAW_L4839: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4840: 
L7: RAW_L4841: -----------------------
L8: RAW_L4842: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H2
...CONTENT_TRUNCATED...
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)

### CQE14_30 [A] critical=True
Criterion: Can every reported D2O frequency and isotope shift be traced to the genuine isotope-aware calculation rather than a hard-coded scaling estimate?
- [structured] job=H2O_opt normal=True H2O_opt/H2O_opt.out#vibrational_frequencies@L4842:11 ::
L5: RAW_L4839: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4840: 
L7: RAW_L4841: -----------------------
L8: RAW_L4842: VIBRATIONAL FRE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4937:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= H2O_opt/H2O_D2O_isotopic_shift_report.md:153 ::
L148: |------|-------------|
L149: | `H2O_opt/H2O_opt.xyz` | Optimized H₂O geometry |
L150: | `H2O_opt/H2O_opt.hess` | Hessian file (mass-independent) |
L151: | `H
...CONTENT_TRUNCATED...
L163: 
L164: ---
L165: 
L166: *Report generated from CCSD/cc-pVDZ calculations using ORCA 6.0*
L167: 
L168: ![Isotopic Shift Analysis](isotopic_shift_analysis.png)

## Agent-delivered final report excerpt
No assistant report text was found.
