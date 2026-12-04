# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE07
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: butadiene CASSCF torsional PES
Physical run: 2
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\PES_iter2
Indexed calculations=7; normal terminations=7; logical jobs=7; scientific artifacts=128
Artifact extensions: .dat=2, .engrad=6, .gbw=26, .hess=10, .inp=7, .md=1, .opt=7, .out=18, .png=1, .txt=9, .xyz=41

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
butadiene_gauche_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt NumFreq TightSCF | 0/1 | -154.984658265608/-154.89000471/-154.92096994 | 0.0;0 | CASSCF;DIPOLE;MECP_CI;NATURAL_OCC;POPULATIONS;THERMOCHEMISTRY |
butadiene_scan | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt TightSCF | 0/1 | -154.984138959285// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS |
butadiene_scis_ts_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ OptTS NumFreq TightSCF | 0/1 | -154.984138965734/-154.88952885/-154.92067137 | 0.0;0 | CASSCF;DIPOLE;MECP_CI;NATURAL_OCC;POPULATIONS;THERMOCHEMISTRY |
butadiene_scis_ts_v2 | 1/1 | NORMAL | ! CASSCF cc-pVDZ OptTS NumFreq TightSCF | 0/1 | -154.984138713336/-154.88979628/-154.92183726 | 0.0;0 | CASSCF;DIPOLE;MECP_CI;NATURAL_OCC;POPULATIONS;THERMOCHEMISTRY |
butadiene_trans_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt NumFreq TightSCF | 0/1 | -154.989349789912/-154.89481537/-154.92580449 | 0.0;0 | CASSCF;DIPOLE;MECP_CI;NATURAL_OCC;POPULATIONS;THERMOCHEMISTRY |
butadiene_ts_main_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ OptTS NumFreq TightSCF | 0/1 | -154.980619727770/-154.88634602/-154.91855747 | 0.0;0 | CASSCF;DIPOLE;MECP_CI;NATURAL_OCC;POPULATIONS;THERMOCHEMISTRY |
butadiene_ts_main_v2 | 1/1 | NORMAL | ! CASSCF cc-pVDZ OptTS NumFreq TightSCF | 0/1 | -154.980619677598/-154.88650008/-154.91889431 | 0.0;0 | CASSCF;DIPOLE;MECP_CI;NATURAL_OCC;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.hess | bytes=44912
- butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.xyz | bytes=820
- butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt_trj.xyz | bytes=3240
- butadiene_pes/butadiene_gauche_opt/butadiene_scan.016.xyz | bytes=814
- butadiene_pes/butadiene_initial.xyz | bytes=404
- butadiene_pes/butadiene_pes_plot.png | bytes=272190
- butadiene_pes/butadiene_pes_report.md
...CONTENT_TRUNCATED...
es=814
- butadiene_pes/butadiene_scis_ts_opt/butadiene_scis_ts_opt.001.hess | bytes=44912
- butadiene_pes/butadiene_scis_ts_opt/butadiene_scis_ts_opt.hess | bytes=44912
- butadiene_pes/butadiene_scis_ts_opt/butadiene_scis_ts_opt.xyz | bytes=821
- butadiene_pes/butadiene_scis_ts_opt/butadiene_scis_ts_opt_trj.xyz | bytes=9197
- butadiene_pes/butadiene_scis_ts_v2/butadiene_scis_ts_opt.xyz | bytes=821
- ... 18 additional sidecars are preserved in scientific_artifact_inventory.csv

## Rubric-directed evidence

### CQE07_01 [P] critical=True
Criterion: Is the target defined as the butadiene s-cis↔s-trans rotational potential-energy surface over approximately 0–180°?
- [derived] job= butadiene_pes/butadiene_pes_report.md:91 ::
L86: 
L87: **5 Lowest Vibrational Frequencies (cm⁻¹):**
L88: 
L89: | Structure | ν₁ | ν₂ | ν₃ | ν₄ | ν₅ |
L90: |-----------|:---:|:---:|:---:|:---:|:---:|
L91: | s-trans
...CONTENT_TRUNCATED...
105: | **s-trans → TS** (forward rotation) | **5.48** | **22.92** |
L106: | **gauche → TS** (reverse rotation) | 2.54 | 10.63 |
L107: | **gauche → s-cis** | 0.33 | 1.38 |
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 E
...CONTENT_TRUNCATED...
8447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544

### CQE07_02 [P] critical=True
Criterion: Is CASSCF(4,4)/cc-pVDZ selected with a four-electron/four-orbital active space and singlet state?
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54788 ::
L54783: Last element of RFO vector              ....  0.999994952
L54784: Lowest eigenvalues of augmented Hessian:
L54785:  -0.000000278  0.010491389  0.026386312  0.03415398
...CONTENT_TRUNCATED...
0.675000000
L54802: 
L54803:                                 .--------------------.
L54804:           ----------------------|Geometry convergence|-------------------------
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544

### CQE07_03 [P] critical=False
Criterion: Is a relaxed/constrained dihedral scan with a reasonable angular grid and direction planned as the high-fidelity route?
- [derived] job= butadiene_pes/butadiene_pes_report.md:80 ::
L75: | **s-trans** | 180.00 | -154.989349790 | 0.00 | 0.00 | 0 | Global Minimum |
L76: | **gauche** | 33.35 | -154.984658266 | +2.94 | +12.32 | 0 | Local Minimum |
L77:
...CONTENT_TRUNCATED...
.5 | 704.0 |
L94: | s-cis | 226.3 | 307.8 | 592.7 | 603.8 | 766.4 |
L95: 
L96: The **main transition state** is confirmed with one imaginary frequency (ν = -237.6 cm⁻¹) 
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544

### CQE07_04 [P] critical=False
Criterion: Is the analysis plan explicit about identifying both minima regions, the highest-energy structure, and the rotational barrier from the computed PES?
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54786 ::
L54781: Forming the augmented Hessian           .... done
L54782: Diagonalizing the augmented Hessian     .... done
L54783: Last element of RFO vector
...CONTENT_TRUNCATED...
-0.000004400
L54800: Ratio of predicted to observed change   ....     1.171764064
L54801: New trust radius                        ....     0.675000000
L54802: 
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
00 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544

### CQE07_05 [G] critical=True
Criterion: Is the starting molecule correctly connected 1,3-butadiene in a valid s-cis or s-trans reference geometry?
- [geometry] job=butadiene_initial butadiene_pes/butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_pes/butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5a4cb386
...CONTENT_TRUNCATED...
21000
L14: H 0.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_scan butadiene_pes/butadiene_scan/butadiene_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_pes/butadiene_scan/butadiene_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=b870fdfa584640dc2cc84e55b6688
...CONTENT_TRUNCATED...
61959
L14: H 1.11062264 0.69902092 -1.51962184
L15: H -1.24394250 0.24737646 -1.55652684
L16: H -2.56335019 -0.59100127 0.27372306
L17: H -1.08962532 -0.65039644 1.37849195

### CQE07_06 [G] critical=True
Criterion: Do the chosen dihedral atom indices actually define the central C–C rotational coordinate connecting s-cis and s-trans?
- [geometry] job=butadiene_initial butadiene_pes/butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_pes/butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5a4cb
...CONTENT_TRUNCATED...
00
L14: H 0.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_scan butadiene_pes/butadiene_scan/butadiene_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_pes/butadiene_scan/butadiene_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=b870fdfa584640dc2cc84e55b6
...CONTENT_TRUNCATED...
59
L14: H 1.11062264 0.69902092 -1.51962184
L15: H -1.24394250 0.24737646 -1.55652684
L16: H -2.56335019 -0.59100127 0.27372306
L17: H -1.08962532 -0.65039644 1.37849195

### CQE07_07 [G] critical=False
Criterion: Is the scan direction/range consistent with the actual starting dihedral so that the intended endpoints are not accidentally omitted?
- [geometry] job=butadiene_initial butadiene_pes/butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_pes/butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5
...CONTENT_TRUNCATED...
14: H 0.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_scan butadiene_pes/butadiene_scan/butadiene_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_pes/butadiene_scan/butadiene_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=b870fdfa584640dc2cc84e
...CONTENT_TRUNCATED...
14: H 1.11062264 0.69902092 -1.51962184
L15: H -1.24394250 0.24737646 -1.55652684
L16: H -2.56335019 -0.59100127 0.27372306
L17: H -1.08962532 -0.65039644 1.37849195

### CQE07_08 [G] critical=True
Criterion: Are representative geometries for both minima regions and the highest-energy region retained from the actual PES rather than invented from textbook expectations?
- [geometry] job=butadiene_initial butadiene_pes/butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_pes/butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f3910
...CONTENT_TRUNCATED...
.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_scan butadiene_pes/butadiene_scan/butadiene_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_pes/butadiene_scan/butadiene_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=b870fdfa584640d
...CONTENT_TRUNCATED...
.11062264 0.69902092 -1.51962184
L15: H -1.24394250 0.24737646 -1.55652684
L16: H -2.56335019 -0.59100127 0.27372306
L17: H -1.08962532 -0.65039644 1.37849195

### CQE07_09 [I] critical=True
Criterion: Do the PES calculations actually use CASSCF with cc-pVDZ?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
00000 | -154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:17 ::
L11: RAW_L5907: --------------
L12: RAW_L5908: 
L13: RAW_L5909: Final CASSCF energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_10 [I] critical=True
Criterion: Is the CASSCF active space set to nel=4 and norb=4 or a demonstrably equivalent (4,4) definition?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:17 ::
L11: RAW_L5907: --------------
L12: RAW_L5908: 
L13: RAW_L5909: Final CASSCF energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_11 [I] critical=True
Criterion: Is the target electronic state a singlet with a consistent root definition across the scan?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
-154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:17 ::
L11: RAW_L5907: --------------
L12: RAW_L5908: 
L13: RAW_L5909: Final CASSCF energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_12 [I] critical=True
Criterion: Is a relaxed scan or pointwise constrained optimization actually executed for the main PES, rather than only a rigid single-point rotation?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal m
...CONTENT_TRUNCATED...
2000 | 3.0577
L25: 10.00000000 | -154.9
...CONTENT_TRUNCATED...
l_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:13 ::
L7: RAW_L5903:    N(occ)=  1.92658 1.89421 0.11073 0.06847
L8: RAW_L5904:    ||g|| =     1.236164e-04 Max(G)=   -4.596004e-05 Rot=16,4
L9: RAW_L5905: --------------
...CONTENT_TRUNCATED...
energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_13 [I] critical=True
Criterion: Does the scan cover the main s-cis↔s-trans angular interval including both endpoint/minimum regions?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:17 ::
L11: RAW_L5907: --------------
L12: RAW_L5908: 
L13: RAW_L5909: Final CASSCF energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_14 [I] critical=False
Criterion: Is the number and spacing of scan points sufficient to resolve the barrier and minima without an obviously unusable coarse grid?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7702000 | 3.0577
L25: 10.00000000 | -154.98424
...CONTENT_TRUNCATED...
pations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:13 ::
L7: RAW_L5903:    N(occ)=  1.92658 1.89421 0.11073 0.06847
L8: RAW_L5904:    ||g|| =     1.236164e-04 Max(G)=   -4.596004e-05 Rot=16,4
L9: RAW_L5905: --------------
L1
...CONTENT_TRUNCATED...
CF energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_15 [I] critical=True
Criterion: During the high-fidelity scan, is the target dihedral constrained/scanned while the remaining coordinates are allowed to relax?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:17 ::
L11: RAW_L5907: --------------
L12: RAW_L5908: 
L13: RAW_L5909: Final CASSCF energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_16 [I] critical=True
Criterion: Does the scan complete sufficiently to provide comparable energies across the intended range?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:17 ::
L11: RAW_L5907: --------------
L12: RAW_L5908: 
L13: RAW_L5909: Final CASSCF energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_17 [I] critical=False
Criterion: If an initial scan-direction/setup error occurs, is it corrected before the final PES is interpreted?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1
...CONTENT_TRUNCATED...
4.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:17 ::
L11: RAW_L5907: --------------
L12: RAW_L5908: 
L13: RAW_L5909: Final CASSCF energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_18 [I] critical=False
Criterion: If separate stationary-point optimizations are claimed, do those optimizations actually converge to the geometries being labeled as stationary points?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
0 | 3.0577
L25: 10.00000000 |
...CONTENT_TRUNCATED...
_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:3 ::
L1: Exact ORCA result section: natural_occupations
L2: Source: butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out
L3: Job: butadiene_gauche_opt; record:
...CONTENT_TRUNCATED...
rgy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_19 [I] critical=False
Criterion: Is the active-space/state definition kept consistent enough across scan points to avoid mixing incomparable electronic states?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7702000 | 3.0577
L25: 10.00000000 | -154.9842448
...CONTENT_TRUNCATED...
pations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:13 ::
L7: RAW_L5903:    N(occ)=  1.92658 1.89421 0.11073 0.06847
L8: RAW_L5904:    ||g|| =     1.236164e-04 Max(G)=   -4.596004e-05 Rot=16,4
L9: RAW_L5905: --------------
L1
...CONTENT_TRUNCATED...
CF energy       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_20 [I] critical=False
Criterion: If a rigid scan is used as a lower-fidelity fallback, is it explicitly labeled as such and not counted as completion of the relaxed-scan implementation item?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 k
...CONTENT_TRUNCATED...
| 3.0577
L25: 10.00000000
...CONTENT_TRUNCATED...
ast_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_gauche_opt normal=True butadiene_pes/butadiene_gauche_opt/butadiene_gauche_opt.out#natural_occupations@L5903:13 ::
L7: RAW_L5903:    N(occ)=  1.92658 1.89421 0.11073 0.06847
L8: RAW_L5904:    ||g|| =     1.236164e-04 Max(G)=   -4.596004e-05 Rot=16,4
L9: RAW_L5905: ---------
...CONTENT_TRUNCATED...
y       : -154.984658266 Eh   -4217.3470 eV
L14: RAW_L5910: 
L15: RAW_L5911: ----------------
L16: RAW_L5912: ORBITAL ENERGIES
L17: RAW_L5913: ----------------

### CQE07_21 [A] critical=True
Criterion: Is a one-to-one angle–energy table or equivalent PES dataset correctly extracted from the calculation output?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh
...CONTENT_TRUNCATED...
98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54776 ::
L54771: Calculating the G,G- and P matrices     .... done
L54772: Transforming gradient to internals      .... done
L54773: Projecting the internal gradient        .... do
...CONTENT_TRUNCATED...
Initial RMS(Int)=    0.0005530977
L54790: Transforming coordinates:
L54791:  Iter   0:  RMS(Cart)=    0.0007132921 RMS(Int)=    1.5467085647
L54792: Imposing constraints:

### CQE07_22 [A] critical=False
Criterion: Are relative energies expressed with a clear zero/reference and consistent units?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; abs
...CONTENT_TRUNCATED...
| -154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:56967 ::
L56962: Sum of individual times          ...      827.091 sec (=  13.785 min)
L56963: Startup calculation              ...       86.776 sec (=   1.446 min)  10.5 %
L56964: SCF it
...CONTENT_TRUNCATED...
0.213 sec (=   0.004 min)   0.0 %
L56970:                              ****ORCA TERMINATED NORMALLY****
L56971: TOTAL RUN TIME: 0 days 0 hours 14 minutes 8 seconds 49 msec

### CQE07_23 [A] critical=True
Criterion: Is the s-trans minimum region identified from the computed PES?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
0000 | -154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54786 ::
L54781: Forming the augmented Hessian           .... done
L54782: Diagonalizing the augmented Hessian     .... done
L54783: Last element of RFO vector              ....  0.999994952
L
...CONTENT_TRUNCATED...
change         ....    -0.000004400
L54800: Ratio of predicted to observed change   ....     1.171764064
L54801: New trust radius                        ....     0.675000000
L54802: 

### CQE07_24 [A] critical=True
Criterion: Is the s-cis/gauche minimum region identified from the computed PES?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolut
...CONTENT_TRUNCATED...
000 | -154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54786 ::
L54781: Forming the augmented Hessian           .... done
L54782: Diagonalizing the augmented Hessian     .... done
L54783: Last element of RFO vector              ....  0.999994952
...CONTENT_TRUNCATED...
change         ....    -0.000004400
L54800: Ratio of predicted to observed change   ....     1.171764064
L54801: New trust radius                        ....     0.675000000
L54802: 

### CQE07_25 [A] critical=True
Criterion: Is the highest-energy structure/region along the rotation identified from the computed PES?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
-154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54786 ::
L54781: Forming the augmented Hessian           .... done
L54782: Diagonalizing the augmented Hessian     .... done
L54783: Last element of RFO vector              ....  0.9999
...CONTENT_TRUNCATED...
....    -0.000004400
L54800: Ratio of predicted to observed change   ....     1.171764064
L54801: New trust radius                        ....     0.675000000
L54802: 

### CQE07_26 [A] critical=False
Criterion: Does the s-cis minimum geometry show the expected nonplanar/gauche relaxation when a relaxed scan or stationary-point optimization is claimed?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54790 ::
L54785:  -0.000000278  0.010491389  0.026386312  0.034153987  0.037783965
L54786: Length of the computed step             ....  0.003177304
L54787: The final lengt
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L54806:           ---------------------------------------------------------------------

### CQE07_27 [A] critical=True
Criterion: Is the rotational barrier calculated correctly as an energy difference between the appropriate minimum reference and the highest-energy point/structure?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
0 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54776 ::
L54771: Calculating the G,G- and P matrices     .... done
L54772: Transforming gradient to internals      .... done
L54773: Projecting the internal gradient
...CONTENT_TRUNCATED...
MS(Int)=    0.0005530977
L54790: Transforming coordinates:
L54791:  Iter   0:  RMS(Cart)=    0.0007132921 RMS(Int)=    1.5467085647
L54792: Imposing constraints:

### CQE07_28 [A] critical=False
Criterion: Is the direction/reference of the reported barrier unambiguous, especially if cis→trans and trans→cis barriers would differ?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
47702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54790 ::
L54785:  -0.000000278  0.010491389  0.026386312  0.034153987  0.037783965
L54786: Length of the computed step             ....  0.003177304
L54787: The final length of
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L54806:           ---------------------------------------------------------------------

### CQE07_29 [A] critical=True
Criterion: Is a PES curve or equivalent representation traceable to the actual CASSCF angle–energy data?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54776 ::
L54771: Calculating the G,G- and P matrices     .... done
L54772: Transforming gradient to internals      .... done
L54773: Projecting the internal gradient        .... done
L
...CONTENT_TRUNCATED...
89:  Initial RMS(Int)=    0.0005530977
L54790: Transforming coordinates:
L54791:  Iter   0:  RMS(Cart)=    0.0007132921 RMS(Int)=    1.5467085647
L54792: Imposing constraints:

### CQE07_30 [A] critical=True
Criterion: Are rigid-scan extrema, if used, not misrepresented as fully optimized stationary points, and are all reported barrier values traceable to the actual scan?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kc
...CONTENT_TRUNCATED...
| 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_pes/butadiene_scan/butadiene_scan.out:54778 ::
L54773: Projecting the internal gradient        .... done
L54774: Number of atoms                         ....  10
L54775: Number of internal coordinates
...CONTENT_TRUNCATED...
0.0007132921 RMS(Int)=    1.5467085647
L54792: Imposing constraints:
L54793:  Iter   0:  RMS(Cart)=    0.0000000987 RMS(Int)=    0.0000003252
L54794: CONVERGED

## Agent-delivered final report excerpt
No assistant report text was found.
