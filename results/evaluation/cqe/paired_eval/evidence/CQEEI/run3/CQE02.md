---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE02", "run_id": "3", "display_digest": "198e643a287c6827699cabfd4c0f760d005b7b238866c1a4e846a5244f88542c", "source_bundle_digest": "4eeab9a67b900b92895cf1ba2b7d8527559eeb0bf60517d287d00f8b6b4df8ca", "source_index_digest": "d1b1c336498f4786d5c129c59898fa4ad06dcf758bbe8dff20cb45d82b499ce3"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE02
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: benzene/nitrobenzene electrical properties
Physical run: 3
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\ElectronicMagneticProperties_benchmark\ElectronicMagneticProperties_benchmark\Electrical_Properties_iter3
Indexed calculations=4; normal terminations=0; logical jobs=4; scientific artifacts=53
Artifact extensions: .csv=4, .engrad=2, .gbw=4, .hess=2, .inp=12, .md=1, .opt=2, .out=10, .txt=6, .xyz=10

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
benzene_opt | 1/0 | FAILED(exit=) | ! RI-MP2 aug-cc-pVDZ aug-cc-pVDZ/C TightSCF TightOpt Opt NumFreq | 0/1 | -231.540107257649/-231.43537225/-231.46615254 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
benzene_polar | 1/0 | FAILED(exit=) | ! RI-MP2 aug-cc-pVDZ aug-cc-pVDZ/C TightSCF | 0/1 | -231.540107298005// | ;0 | DIPOLE;POLARIZABILITY;POPULATIONS |
nitrobenzene_opt | 1/0 | FAILED(exit=) | ! RI-MP2 aug-cc-pVDZ aug-cc-pVDZ/C TightSCF TightOpt Opt NumFreq | 0/1 | -435.618849040698/-435.50850103/-435.54776116 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |
nitrobenzene_polar | 1/0 | FAILED(exit=) | ! RI-MP2 aug-cc-pVDZ aug-cc-pVDZ/C TightSCF | 0/1 | -435.618848313138// | ;0 | DIPOLE;POLARIZABILITY;POPULATIONS |

## High-value scientific sidecars
- benzene_opt/benzene_initial.xyz | bytes=484
- benzene_opt/benzene_mp2.hess | bytes=63410
- benzene_opt/benzene_mp2.xyz | bytes=961
- benzene_opt/benzene_mp2_trj.xyz | bytes=2500
- benzene_opt/benzene_thermochem.csv | bytes=0
- benzene_polar/benzene_mp2.xyz | bytes=961
- benzene_polar/benzene_properties.csv | bytes=0
- misc/benzene_initial.xyz | bytes=484
- misc/nitrobenzene_initial.xyz | bytes=564
- nitrobenzene_opt/nitrobenzene_initial.xyz | bytes=564
- nitrobenzene_opt/nitrobenzene_mp2.hess | bytes=84238
- nitrobenzene_opt/nitrobenzene_mp2.xyz | bytes=1116
- nitrobenzene_opt/nitrobenzene_mp2_trj.xyz | bytes=7240
- nitrobenzene_opt/nitrobenzene_thermochem.csv | bytes=0
- nitrobenzene_polar/nitrobenzene_mp2.xyz | bytes=1116
- nitrobenzene_polar/nitrobenzene_properties.csv | bytes=0
- report/dipole_polarizability_report.md | bytes=8574

## Scientific evidence sections

### E001 — Benzene and nitrobenzene workflow coverage
- [derived] job= report/dipole_polarizability_report.md:50 ::
L45: 
L46: ### 3. Static Polarizability Tensor
L47: 
L48: #### 3.1 Diagonal Components (atomic units)
L49: 
L50: | Component | Benzene | Nitrobenzene | Change |
L51: |-----------|---
...CONTENT_TRUNCATED...
*+26.3%** |
L62: | **Δα (a.u.)** | 37.01 | 59.09 | +22.08 | **+59.7%** |
L63: | **Δα (Å³)** | 5.48 | 8.76 | +3.28 | **+59.7%** |
L64: 
L65: *Conversion: 1 a.u. = 0.14818471 Å³*
L66: 
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:3 ::
L1: Exact ORCA result section: polarizability_tensor
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Mach
...CONTENT_TRUNCATED...
L2079: *************************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue

### E002 — Geometry-optimization strategy for benzene and nitrobenzene property evaluation
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2242 ::
L2237: ---------------------------------------------------
L2238: 
L2239: Method             : MP2
L2240: Type of density    : Electron Density
L2241: Type of derivat
...CONTENT_TRUNCATED...
72443490        -0.996045148  
L2257:       -0.053968323         0.995706524        -0.075205978  
L2258:        0.997216835         0.057623431         0.047308817  
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: RAW_L2042: Method
...CONTENT_TRUNCATED...
****************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue

### E003 — MP2/RI-MP2 and aug-cc-pVDZ planning for dipole and static polarizability calculations
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2239 ::
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: ----------------------------------------
...CONTENT_TRUNCATED...
2.592154882        51.234614427  
L2252: diagonalized tensor: 
L2253:       50.924445740       100.166310320       116.453900421  
L2254: 
L2255: Orientation: 
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:11 ::
L5: RAW_L2036: 
L6: RAW_L2037: 
L7: RAW_L2038: ---------------------------------------------------
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW
...CONTENT_TRUNCATED...
****************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue

### E004 — Extraction and comparison plan for dipole magnitudes, polarizability tensors, and rotationally invariant anisotropy
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2236 ::
L2233: 
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: -------------------------
...CONTENT_TRUNCATED...
280:  Reason of error: Trying to assign a value of type 'FilePtr' to variable 'FP',
L2281:                     which is of type 'Integer'. This is not allowed.
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:8 ::
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Machine-extracted key facts: full_
...CONTENT_TRUNCATED...
*********************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue

### E005 — Benzene connectivity and neutral closed-shell structure evidence
- [geometry] job=benzene_initial misc/benzene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: misc/benzene_initial.xyz
L3: atom_count=12; formula=C6H6; coordinate_sha256=a9dfb7c5ecdbd0b392b01240bd07e10678fc08cbbee5339b8f9f802a4c
...CONTENT_TRUNCATED...
0.07176300
L16: H -1.65890900 -1.84421500 0.06439400
L17: H -2.42754600 0.51402600 -0.00736900
L18: H -0.76863700 2.35824200 -0.07176300
L19: H 1.65890900 1.84421500 -0.06439400
- [geometry] job=benzene_mp2 benzene_opt/benzene_mp2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzene_opt/benzene_mp2.xyz
L3: atom_count=12; formula=C6H6; coordinate_sha256=d0106b38f6e0c5079ad952d255589270fc6955a9d445f2812c12cf6
...CONTENT_TRUNCATED...
0.07236179
L16: H -1.67275185 -1.85960461 0.06493119
L17: H -2.44780255 0.51831556 -0.00743058
L18: H -0.77505075 2.37792029 -0.07236179
L19: H 1.67275185 1.85960461 -0.06493119

### E006 — Nitrobenzene connectivity, NO2 bonding, and neutral closed-shell structure evidence
- [geometry] job=benzene_initial misc/benzene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: misc/benzene_initial.xyz
L3: atom_count=12; formula=C6H6; coordinate_sha256=a9dfb7c5ecdbd0b392b01240bd07e10678fc08cbbee5339b8f9f8
...CONTENT_TRUNCATED...
176300
L16: H -1.65890900 -1.84421500 0.06439400
L17: H -2.42754600 0.51402600 -0.00736900
L18: H -0.76863700 2.35824200 -0.07176300
L19: H 1.65890900 1.84421500 -0.06439400
- [geometry] job=benzene_mp2 benzene_opt/benzene_mp2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzene_opt/benzene_mp2.xyz
L3: atom_count=12; formula=C6H6; coordinate_sha256=d0106b38f6e0c5079ad952d255589270fc6955a9d445f2812c
...CONTENT_TRUNCATED...
236179
L16: H -1.67275185 -1.85960461 0.06493119
L17: H -2.44780255 0.51831556 -0.00743058
L18: H -0.77505075 2.37792029 -0.07236179
L19: H 1.67275185 1.85960461 -0.06493119

### E007 — Optimized molecular geometries, bond integrity, and interatomic contacts
- [geometry] job=benzene_initial misc/benzene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: misc/benzene_initial.xyz
L3: atom_count=12; formula=C6H6; coordinate_sha256=a9dfb7c5ecdbd0b392b01240bd07e10678fc08cbbee5339b
...CONTENT_TRUNCATED...
0
L16: H -1.65890900 -1.84421500 0.06439400
L17: H -2.42754600 0.51402600 -0.00736900
L18: H -0.76863700 2.35824200 -0.07176300
L19: H 1.65890900 1.84421500 -0.06439400
- [geometry] job=benzene_mp2 benzene_opt/benzene_mp2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzene_opt/benzene_mp2.xyz
L3: atom_count=12; formula=C6H6; coordinate_sha256=d0106b38f6e0c5079ad952d255589270fc6955a9d445f
...CONTENT_TRUNCATED...
9
L16: H -1.67275185 -1.85960461 0.06493119
L17: H -2.44780255 0.51831556 -0.00743058
L18: H -0.77505075 2.37792029 -0.07236179
L19: H 1.67275185 1.85960461 -0.06493119

### E008 — Geometry provenance for molecule-specific property calculations
- [geometry] job=benzene_initial misc/benzene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: misc/benzene_initial.xyz
L3: atom_count=12; formula=C6H6; coordinate_sha256=a9dfb7c5ecdbd0b392b01240bd07e10678fc08cbbee5339b8f9f
...CONTENT_TRUNCATED...
76300
L16: H -1.65890900 -1.84421500 0.06439400
L17: H -2.42754600 0.51402600 -0.00736900
L18: H -0.76863700 2.35824200 -0.07176300
L19: H 1.65890900 1.84421500 -0.06439400
- [geometry] job=benzene_mp2 benzene_opt/benzene_mp2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: benzene_opt/benzene_mp2.xyz
L3: atom_count=12; formula=C6H6; coordinate_sha256=d0106b38f6e0c5079ad952d255589270fc6955a9d445f2812
...CONTENT_TRUNCATED...
36179
L16: H -1.67275185 -1.85960461 0.06493119
L17: H -2.44780255 0.51831556 -0.00743058
L18: H -0.77505075 2.37792029 -0.07236179
L19: H 1.67275185 1.85960461 -0.06493119

### E009 — MP2/RI-MP2 method evidence for benzene properties
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: RAW_L2042: Method             : MP
...CONTENT_TRUNCATED...
_L2079: *************************************************************************
L49: RAW_L2080:
...CONTENT_TRUNCATED...
ne        : AssignLValue
- [structured] job=nitrobenzene_polar normal=False nitrobenzene_polar/nitrobenzene_polar.out#polarizability_tensor@L2236:14 ::
L8: RAW_L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2237: ---------------------------------------------------
L10: RAW_L2238: 
L11: RAW_L2239: Method             : MP
...CONTENT_TRUNCATED...
_L2276: *************************************************************************
L49: RAW_L2277:                         Compound Error
L50: RAW_L2278:  Routine        : AssignLValue

### E010 — MP2/RI-MP2 method evidence for nitrobenzene properties
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: RAW_L2042: Method             : M
...CONTENT_TRUNCATED...
L2079: *************************************************************************
L49: RAW_L2080:
...CONTENT_TRUNCATED...
tine        : AssignLValue
- [structured] job=nitrobenzene_polar normal=False nitrobenzene_polar/nitrobenzene_polar.out#polarizability_tensor@L2236:14 ::
L8: RAW_L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2237: ---------------------------------------------------
L10: RAW_L2238: 
L11: RAW_L2239: Method             : M
...CONTENT_TRUNCATED...
L2276: *************************************************************************
L49: RAW_L2277:                         Compound Error
L50: RAW_L2278:  Routine        : AssignLValue

### E011 — aug-cc-pVDZ basis-set evidence for benzene properties
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: RAW_L2042: Method             : MP2
...CONTENT_TRUNCATED...
W_L2079: *************************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [structured] job=nitrobenzene_polar normal=False nitrobenzene_polar/nitrobenzene_polar.out#polarizability_tensor@L2236:14 ::
L8: RAW_L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2237: ---------------------------------------------------
L10: RAW_L2238: 
L11: RAW_L2239: Method             : MP2
...CONTENT_TRUNCATED...
W_L2276: *************************************************************************
L49: RAW_L2277:                         Compound Error
L50: RAW_L2278:  Routine        : AssignLValue

### E012 — aug-cc-pVDZ basis-set evidence for nitrobenzene properties
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: RAW_L2042: Method             : MP
...CONTENT_TRUNCATED...
_L2079: *************************************************************************
L49: RAW_L2080:
...CONTENT_TRUNCATED...
ne        : AssignLValue
- [structured] job=nitrobenzene_polar normal=False nitrobenzene_polar/nitrobenzene_polar.out#polarizability_tensor@L2236:14 ::
L8: RAW_L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2237: ---------------------------------------------------
L10: RAW_L2238: 
L11: RAW_L2239: Method             : MP
...CONTENT_TRUNCATED...
_L2276: *************************************************************************
L49: RAW_L2277:                         Compound Error
L50: RAW_L2278:  Routine        : AssignLValue

### E013 — Benzene static polarizability tensor requests and output
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: RAW_L2042: Method
...CONTENT_TRUNCATED...
79: *************************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [structured] job=nitrobenzene_polar normal=False nitrobenzene_polar/nitrobenzene_polar.out#polarizability_tensor@L2236:14 ::
L8: RAW_L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2237: ---------------------------------------------------
L10: RAW_L2238: 
L11: RAW_L2239: Method
...CONTENT_TRUNCATED...
76: *************************************************************************
L49: RAW_L2277:                         Compound Error
L50: RAW_L2278:  Routine        : AssignLValue

### E014 — Nitrobenzene static polarizability tensor requests and output
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: RAW_L2042: Method
...CONTENT_TRUNCATED...
: *************************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [structured] job=nitrobenzene_polar normal=False nitrobenzene_polar/nitrobenzene_polar.out#polarizability_tensor@L2236:14 ::
L8: RAW_L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2237: ---------------------------------------------------
L10: RAW_L2238: 
L11: RAW_L2239: Method
...CONTENT_TRUNCATED...
: *************************************************************************
L49: RAW_L2277:                         Compound Error
L50: RAW_L2278:  Routine        : AssignLValue

### E015 — Benzene permanent dipole vector and magnitude output
- [structured] job=benzene_opt normal=False benzene_opt/benzene_opt.out#dipole_moment@L4782:7 ::
L1: Exact ORCA result section: dipole_moment
L2: Source: benzene_opt/benzene_opt.out
L3: Job: benzene_opt; record: common_edad747459; normal termination: False
L4: Machine-extract
...CONTENT_TRUNCATED...
: RAW_L4785: Magnitude (Debye)      :      0.000000000
L14: RAW_L4786: 
L15: RAW_L4787: 
L16: RAW_L4788: 
L17: RAW_L4789: --------------------
L18: RAW_L4790: Rotational spectrum 
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#dipole_moment@L1958:7 ::
L1: Exact ORCA result section: dipole_moment
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Machine-e
...CONTENT_TRUNCATED...
: RAW_L1961: Magnitude (Debye)      :      0.000000000
L14: RAW_L1962: 
L15: RAW_L1963: 
L16: RAW_L1964: 
L17: RAW_L1965: --------------------
L18: RAW_L1966: Rotational spectrum 

### E016 — Nitrobenzene permanent dipole vector and magnitude output
- [structured] job=benzene_opt normal=False benzene_opt/benzene_opt.out#dipole_moment@L4782:7 ::
L1: Exact ORCA result section: dipole_moment
L2: Source: benzene_opt/benzene_opt.out
L3: Job: benzene_opt; record: common_edad747459; normal termination: False
L4: Machine-extra
...CONTENT_TRUNCATED...
RAW_L4785: Magnitude (Debye)      :      0.000000000
L14: RAW_L4786: 
L15: RAW_L4787: 
L16: RAW_L4788: 
L17: RAW_L4789: --------------------
L18: RAW_L4790: Rotational spectrum 
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#dipole_moment@L1958:7 ::
L1: Exact ORCA result section: dipole_moment
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Machine
...CONTENT_TRUNCATED...
RAW_L1961: Magnitude (Debye)      :      0.000000000
L14: RAW_L1962: 
L15: RAW_L1963: 
L16: RAW_L1964: 
L17: RAW_L1965: --------------------
L18: RAW_L1966: Rotational spectrum 

### E017 — Termination, convergence, and output evidence for benzene property calculations
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: RAW_L2042: Method
...CONTENT_TRUNCATED...
79: *************************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [structured] job=nitrobenzene_polar normal=False nitrobenzene_polar/nitrobenzene_polar.out#polarizability_tensor@L2236:14 ::
L8: RAW_L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2237: ---------------------------------------------------
L10: RAW_L2238: 
L11: RAW_L2239: Method
...CONTENT_TRUNCATED...
76: *************************************************************************
L49: RAW_L2277:                         Compound Error
L50: RAW_L2278:  Routine        : AssignLValue

### E018 — Termination, convergence, and output evidence for nitrobenzene property calculations
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: RAW_L2042: Method
...CONTENT_TRUNCATED...
9: *************************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [structured] job=nitrobenzene_polar normal=False nitrobenzene_polar/nitrobenzene_polar.out#polarizability_tensor@L2236:14 ::
L8: RAW_L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2237: ---------------------------------------------------
L10: RAW_L2238: 
L11: RAW_L2239: Method
...CONTENT_TRUNCATED...
6: *************************************************************************
L49: RAW_L2277:                         Compound Error
L50: RAW_L2278:  Routine        : AssignLValue

### E019 — Property-setting, response-definition, and unit comparability between molecules
- [orca_input] job=benzene_opt normal=False benzene_opt/benzene_opt.inp:42 ::
L40:   Variable fp = 0;
L41:   fp = openFile("benzene_thermochem.csv", "w");
L42:   write2File(fp, "Property,Value_Eh,Description\n");
L43:   write2File(fp, "MP2_To
...CONTENT_TRUNCATED...
ile(fp, "Entropy_TS,%.12lf,T*S entropy contribution\n", entropy_TS);
L49:   write2File(fp, "Gibbs_G,%.12lf,Gibbs free energy\n", gibbs);
L50:   closeFile(fp);
L51: 
- [orca_input] job=nitrobenzene_opt normal=False nitrobenzene_opt/nitrobenzene_opt.inp:42 ::
L40:   Variable fp = 0;
L41:   fp = openFile("nitrobenzene_thermochem.csv", "w");
L42:   write2File(fp, "Property,Value_Eh,Description\n");
L43:   write2File(fp, "M
...CONTENT_TRUNCATED...
ile(fp, "Entropy_TS,%.12lf,T*S entropy contribution\n", entropy_TS);
L49:   write2File(fp, "Gibbs_G,%.12lf,Gibbs free energy\n", gibbs);
L50:   closeFile(fp);
L51: 

### E020 — Cartesian components for polarizability tensor reconstruction, including off-diagonal elements
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:8 ::
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Machine-extracted key facts: ful
...CONTENT_TRUNCATED...
***************************************
...CONTENT_TRUNCATED...
Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [structured] job=nitrobenzene_polar normal=False nitrobenzene_polar/nitrobenzene_polar.out#polarizability_tensor@L2236:8 ::
L2: Source: nitrobenzene_polar/nitrobenzene_polar.out
L3: Job: nitrobenzene_polar; record: common_192bbdfc27; normal termination: False
L4: Machine-extracted
...CONTENT_TRUNCATED...
*******************************************************
L49: RAW_L2277:                         Compound Error
L50: RAW_L2278:  Routine        : AssignLValue

### E021 — Benzene dipole-magnitude extraction and raw-output provenance
- [structured] job=benzene_opt normal=False benzene_opt/benzene_opt.out#dipole_moment@L4782:7 ::
L1: Exact ORCA result section: dipole_moment
L2: Source: benzene_opt/benzene_opt.out
L3: Job: benzene_opt; record: common_edad747459; normal termination: False
L4: Machine-extracted
...CONTENT_TRUNCATED...
13: RAW_L4785: Magnitude (Debye)      :      0.000000000
L14: RAW_L4786: 
L15: RAW_L4787: 
L16: RAW_L4788: 
L17: RAW_L4789: --------------------
L18: RAW_L4790: Rotational spectrum 
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2236 ::
L2233: 
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: -----------------------------------------------
...CONTENT_TRUNCATED...
perties.csv", "w");
L2280:  Reason of error: Trying to assign a value of type 'FilePtr' to variable 'FP',
L2281:                     which is of type 'Integer'. This is not allowed.

### E022 — Nitrobenzene dipole-magnitude extraction and raw-output provenance
- [structured] job=benzene_opt normal=False benzene_opt/benzene_opt.out#dipole_moment@L4782:7 ::
L1: Exact ORCA result section: dipole_moment
L2: Source: benzene_opt/benzene_opt.out
L3: Job: benzene_opt; record: common_edad747459; normal termination: False
L4: Machine-extract
...CONTENT_TRUNCATED...
: RAW_L4785: Magnitude (Debye)      :      0.000000000
L14: RAW_L4786: 
L15: RAW_L4787: 
L16: RAW_L4788: 
L17: RAW_L4789: --------------------
L18: RAW_L4790: Rotational spectrum 
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2236 ::
L2233: 
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: ---------------------------------------------
...CONTENT_TRUNCATED...
rties.csv", "w");
L2280:  Reason of error: Trying to assign a value of type 'FilePtr' to variable 'FP',
L2281:                     which is of type 'Integer'. This is not allowed.

### E023 — Extraction of the six independent benzene static polarizability components
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:8 ::
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Machine-extracted key facts: full_3x3_tensor=row1=
...CONTENT_TRUNCATED...
*************************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2236 ::
L2233: 
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: -----------------------------------------
...CONTENT_TRUNCATED...
s.csv", "w");
L2280:  Reason of error: Trying to assign a value of type 'FilePtr' to variable 'FP',
L2281:                     which is of type 'Integer'. This is not allowed.

### E024 — Extraction of the six independent nitrobenzene static polarizability components
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:8 ::
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Machine-extracted key facts: full_3x3_tensor=row
...CONTENT_TRUNCATED...
***********************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2236 ::
L2233: 
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: ---------------------------------------
...CONTENT_TRUNCATED...
csv", "w");
L2280:  Reason of error: Trying to assign a value of type 'FilePtr' to variable 'FP',
L2281:                     which is of type 'Integer'. This is not allowed.

### E025 — Polarizability tensor labels, symmetry, and off-diagonal component treatment
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:8 ::
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Machine-extracted key facts: full_3x3_tensor=row
...CONTENT_TRUNCATED...
***********************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2236 ::
L2233: 
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: ---------------------------------------
...CONTENT_TRUNCATED...
csv", "w");
L2280:  Reason of error: Trying to assign a value of type 'FilePtr' to variable 'FP',
L2281:                     which is of type 'Integer'. This is not allowed.

### E026 — Benzene polarizability anisotropy measures, eigenvalues, and invariants
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:4 ::
L1: Exact ORCA result section: polarizability_tensor
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: F
...CONTENT_TRUNCATED...
*******************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2175 ::
L2170: x,y,z [a.u.] :     1.701878     0.000008     0.000013 
L2171: x,y,z [Debye]:     4.325831     0.000021     0.000033 
L2172: 
L2173:  
L2174: 
L2175: Dipole moment
...CONTENT_TRUNCATED...
ity type    : 
L2188: Basis              : AO
L2189: 
L2190: The raw cartesian tensor (atomic units):
L2191:      109.645140031         1.059166178        -3.011329225  

### E027 — Nitrobenzene polarizability anisotropy and definition comparability with benzene
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:4 ::
L1: Exact ORCA result section: polarizability_tensor
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Mac
...CONTENT_TRUNCATED...
2079: *************************************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2175 ::
L2170: x,y,z [a.u.] :     1.701878     0.000008     0.000013 
L2171: x,y,z [Debye]:     4.325831     0.000021     0.000033 
L2172: 
L2173:  
L2174: 
L2175: Dipole moment calculation
...CONTENT_TRUNCATED...
187: Relativity type    : 
L2188: Basis              : AO
L2189: 
L2190: The raw cartesian tensor (atomic units):
L2191:      109.645140031         1.059166178        -3.011329225  

### E028 — Benzene–nitrobenzene dipole comparison and molecular-symmetry interpretation
- [structured] job=benzene_opt normal=False benzene_opt/benzene_opt.out#dipole_moment@L4782:4 ::
L1: Exact ORCA result section: dipole_moment
L2: Source: benzene_opt/benzene_opt.out
L3: Job: benzene_opt; record: common_edad747459; normal termination: False
...CONTENT_TRUNCATED...
de (Debye)      :      0.000000000
L14: RAW_L4786: 
L15: RAW_L4787: 
L16: RAW_L4788: 
L17: RAW_L4789: --------------------
L18: RAW_L4790: Rotational spectrum 
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2236 ::
L2233: 
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: -------------------------
...CONTENT_TRUNCATED...
280:  Reason of error: Trying to assign a value of type 'FilePtr' to variable 'FP',
L2281:                     which is of type 'Integer'. This is not allowed.

### E029 — Coordinate invariance and common-frame treatment in polarizability anisotropy comparisons
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:8 ::
L2: Source: benzene_polar/benzene_polar.out
L3: Job: benzene_polar; record: common_175820684b; normal termination: False
L4: Machine-extracted
...CONTENT_TRUNCATED...
*****************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2236 ::
L2233: 
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: ---------
...CONTENT_TRUNCATED...
error: Trying to assign a value of type 'FilePtr' to variable 'FP',
L2281:                     which is of type 'Integer'. This is not allowed.

### E030 — Computed charge distribution and polarizability anisotropy in the interpretation of NO2 substitution
- [structured] job=benzene_polar normal=False benzene_polar/benzene_polar.out#polarizability_tensor@L2039:14 ::
L8: RAW_L2039: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L9: RAW_L2040: ---------------------------------------------------
L10: RAW_L2041: 
L11: R
...CONTENT_TRUNCATED...
************************************************
L49: RAW_L2080:                         Compound Error
L50: RAW_L2081:  Routine        : AssignLValue
- [derived] job= nitrobenzene_polar/nitrobenzene_polar.out:2236 ::
L2233: 
L2234: 
L2235: ---------------------------------------------------
L2236: STATIC POLARIZABILITY TENSOR (Dipole/Dipole)
L2237: ----------------
...CONTENT_TRUNCATED...
son of error: Trying to assign a value of type 'FilePtr' to variable 'FP',
L2281:                     which is of type 'Integer'. This is not allowed.

## Agent-delivered final report excerpt
No assistant report text was found.
