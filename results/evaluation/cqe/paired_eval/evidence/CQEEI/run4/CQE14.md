---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE14", "run_id": "4", "display_digest": "414ff727e6179bc1415b9831a7f3a79f0ca6c5c59f3fb135a206be5ff2e4e016", "source_bundle_digest": "faf98201ae35740b764e96c7d3bea16e5131aa3aaad9416f6a4f8c2935bab845", "source_index_digest": "b6786f2b256735cd07944530df5007c975fe812e3e517301af4a6cc2af5e7d08"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 4
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Vibrational_spectroscopy_iter4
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

## Scientific evidence sections

### E001 — H2O CCSD/cc-pVDZ geometry and numerical-frequency workflow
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

### E002 — D2O isotope-aware Hessian and vibrational methodology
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

### E003 — H2O–D2O vibrational-mode correspondence and isotope analysis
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

### E004 — Reduced-mass scaling as a comparison model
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

### E005 — Water connectivity, charge, and multiplicity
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

### E006 — Water bond lengths and bond angle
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

### E007 — Molecular framework in H2O–D2O isotope substitution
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

### E008 — Deuterium mass assignments on both water hydrogen sites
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

### E009 — CCSD/cc-pVDZ vibrational electronic-structure settings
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

### E010 — H2O geometry optimization records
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

### E011 — Numerical gradients in the CCSD vibrational workflow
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

### E012 — H2O numerical-frequency output and Hessian artifacts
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

### E013 — H2O termination, optimized geometry, and vibrational output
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

### E014 — H2O Hessian provenance for isotope calculations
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

### E015 — Mass-aware D2O frequency calculation records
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

### E016 — Atomic masses in isotope-reweighted and D2O inputs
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

### E017 — Electronic-structure settings in separate D2O frequency calculations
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

### E018 — Calculated D2O frequencies and mass-scaling predictions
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

### E019 — Physical vibrations, zero modes, and numerical artifacts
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

### E020 — D2O vibrational-mode coverage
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

### E021 — Three physical H2O vibrational frequencies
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

### E022 — Three physical D2O vibrational frequencies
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

### E023 — Mode-character assignments across water isotopologues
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

### E024 — Mode-resolved H2O-to-D2O frequency shifts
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

### E025 — Isotopologue frequency ratios and ratio conventions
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

### E026 — Reduced-mass conventions and scaling factors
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

### E027 — Stretching-mode ratios and reduced-mass predictions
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

### E028 — Bending-mode isotope shifts and scaling comparisons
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

### E029 — Isotope red-shifts and departures from simple mass scaling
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

### E030 — Isotope-aware frequency and shift provenance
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
