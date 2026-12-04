---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE14", "run_id": "3", "display_digest": "816f972b9b40f532e7cbdf043323613981f6951422766e3a6bcfd659a324ed6c", "source_bundle_digest": "6562869fac14ac8577e8ee4214430edb1ee9f9fdd268371ea0f8b2f25e85b1b6", "source_index_digest": "c9c64716292a429ade3212467990213a0bd891353e9473078d39ce9a58b7737f"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 3
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Vibrational_spectroscopy_iter3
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

## Scientific evidence sections

### E001 — H2O CCSD/cc-pVDZ geometry and numerical-frequency workflow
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

### E002 — D2O isotope-aware Hessian and vibrational methodology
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

### E003 — H2O–D2O vibrational-mode correspondence and isotope analysis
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

### E004 — Reduced-mass scaling as a comparison model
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

### E005 — Water connectivity, charge, and multiplicity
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

### E006 — Water bond lengths and bond angle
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

### E007 — Molecular framework in H2O–D2O isotope substitution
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

### E008 — Deuterium mass assignments on both water hydrogen sites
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

### E009 — CCSD/cc-pVDZ vibrational electronic-structure settings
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

### E010 — H2O geometry optimization records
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

### E011 — Numerical gradients in the CCSD vibrational workflow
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

### E012 — H2O numerical-frequency output and Hessian artifacts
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

### E013 — H2O termination, optimized geometry, and vibrational output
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

### E014 — H2O Hessian provenance for isotope calculations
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

### E015 — Mass-aware D2O frequency calculation records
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

### E016 — Atomic masses in isotope-reweighted and D2O inputs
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

### E017 — Electronic-structure settings in separate D2O frequency calculations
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

### E018 — Calculated D2O frequencies and mass-scaling predictions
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

### E019 — Physical vibrations, zero modes, and numerical artifacts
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

### E020 — D2O vibrational-mode coverage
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

### E021 — Three physical H2O vibrational frequencies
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

### E022 — Three physical D2O vibrational frequencies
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

### E023 — Mode-character assignments across water isotopologues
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

### E024 — Mode-resolved H2O-to-D2O frequency shifts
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

### E025 — Isotopologue frequency ratios and ratio conventions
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

### E026 — Reduced-mass conventions and scaling factors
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

### E027 — Stretching-mode ratios and reduced-mass predictions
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

### E028 — Bending-mode isotope shifts and scaling comparisons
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

### E029 — Isotope red-shifts and departures from simple mass scaling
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

### E030 — Isotope-aware frequency and shift provenance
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
