# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE07
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: butadiene CASSCF torsional PES
Physical run: 4
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\PES_iter4
Indexed calculations=1; normal terminations=1; logical jobs=1; scientific artifacts=53
Artifact extensions: .dat=2, .gbw=20, .inp=1, .md=1, .opt=1, .out=2, .png=1, .txt=2, .xyz=23

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
butadiene_casscf_scan | 1/1 | NORMAL | ! CASSCF Opt TightSCF cc-pVDZ NoUseSym SmallPrint NoPop NoPropFile | 0/1 | -154.984138959285// | ;0 | CASSCF;DIPOLE;NATURAL_OCC |

## High-value scientific sidecars
- butadiene_casscf_scan/butadiene_casscf_pes_report.md | bytes=7719
- butadiene_casscf_scan/butadiene_casscf_scan.001.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.002.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.003.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.004.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.005.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.00
...CONTENT_TRUNCATED...
scan/butadiene_casscf_scan.017.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.018.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.019.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan_trj.xyz | bytes=52477
- butadiene_casscf_scan/butadiene_pes_plot.png | bytes=141208
- butadiene_casscf_scan/butadiene_s_trans_initial.xyz | bytes=404
- butadiene_s_trans_initial.xyz | bytes=404

## Rubric-directed evidence

### CQE07_01 [P] critical=True
Criterion: Is the target defined as the butadiene s-cis↔s-trans rotational potential-energy surface over approximately 0–180°?
- [derived] job= butadiene_casscf_scan/butadiene_casscf_pes_report.md:188 ::
L183: | `butadiene_pes_plot.png` | PES visualization |
L184: | `butadiene_casscf_scan/butadiene_casscf_scan.001.xyz` | s-trans geometry (180°) |
L185: | `butadiene_casscf
...CONTENT_TRUNCATED...
opologues. *J. Phys. Chem. A* **2011**, *115*, 8920-8927.
L202:    DOI: 10.1021/jp2051596
L203: 
L204: 3. Neese, F. Software update: The ORCA program system—Version 5.0. 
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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64314 ::
L64309: Last element of RFO vector              ....  0.999994952
L64310: Lowest eigenvalues of augmented Hessian:
L64311:  -0.000000278  0.010491389  0.026386312  0.03415398
...CONTENT_TRUNCATED...
0.675000000
L64328: 
L64329:                                 .--------------------.
L64330:           ----------------------|Geometry convergence|-------------------------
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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_pes_report.md:171 ::
L166: 2. **Key finding**: The planar s-cis conformer (0°) is NOT a minimum 
L167:    but a first-order saddle point connecting equivalent gauche conformers
L168: 
L169:
...CONTENT_TRUNCATED...
butadiene_casscf_scan/butadiene_casscf_scan.016.xyz` | gauche geometry (~30°) |
L187: | `butadiene_casscf_scan/butadiene_casscf_scan.relaxscanact.dat` | Full scan data |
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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64312 ::
L64307: Forming the augmented Hessian           .... done
L64308: Diagonalizing the augmented Hessian     .... done
L64309: Last element of RFO vector
...CONTENT_TRUNCATED...
-0.000004400
L64326: Ratio of predicted to observed change   ....     1.171763822
L64327: New trust radius                        ....     0.675000000
L64328: 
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
- [geometry] job=butadiene_s_trans_initial butadiene_s_trans_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_s_trans_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5a4cb3863e9c50
...CONTENT_TRUNCATED...
21000
L14: H 0.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_casscf_scan butadiene_casscf_scan/butadiene_casscf_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=ea11937c482adfa5501b8e5c3f67c
...CONTENT_TRUNCATED...
61959
L14: H 1.11062264 0.69902092 -1.51962184
L15: H -1.24394250 0.24737646 -1.55652684
L16: H -2.56335019 -0.59100126 0.27372307
L17: H -1.08962532 -0.65039643 1.37849195

### CQE07_06 [G] critical=True
Criterion: Do the chosen dihedral atom indices actually define the central C–C rotational coordinate connecting s-cis and s-trans?
- [geometry] job=butadiene_s_trans_initial butadiene_s_trans_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_s_trans_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5a4cb3863e9
...CONTENT_TRUNCATED...
00
L14: H 0.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_casscf_scan butadiene_casscf_scan/butadiene_casscf_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=ea11937c482adfa5501b8e5c3f
...CONTENT_TRUNCATED...
59
L14: H 1.11062264 0.69902092 -1.51962184
L15: H -1.24394250 0.24737646 -1.55652684
L16: H -2.56335019 -0.59100126 0.27372307
L17: H -1.08962532 -0.65039643 1.37849195

### CQE07_07 [G] critical=False
Criterion: Is the scan direction/range consistent with the actual starting dihedral so that the intended endpoints are not accidentally omitted?
- [geometry] job=butadiene_s_trans_initial butadiene_s_trans_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_s_trans_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5a4cb38
...CONTENT_TRUNCATED...
14: H 0.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_casscf_scan butadiene_casscf_scan/butadiene_casscf_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=ea11937c482adfa5501b8e
...CONTENT_TRUNCATED...
14: H 1.11062264 0.69902092 -1.51962184
L15: H -1.24394250 0.24737646 -1.55652684
L16: H -2.56335019 -0.59100126 0.27372307
L17: H -1.08962532 -0.65039643 1.37849195

### CQE07_08 [G] critical=True
Criterion: Are representative geometries for both minima regions and the highest-energy region retained from the actual PES rather than invented from textbook expectations?
- [geometry] job=butadiene_s_trans_initial butadiene_s_trans_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_s_trans_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee
...CONTENT_TRUNCATED...
.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_casscf_scan butadiene_casscf_scan/butadiene_casscf_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=ea11937c482adfa
...CONTENT_TRUNCATED...
.11062264 0.69902092 -1.51962184
L15: H -1.24394250 0.24737646 -1.55652684
L16: H -2.56335019 -0.59100126 0.27372307
L17: H -1.08962532 -0.65039643 1.37849195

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
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:17 ::
L11: RAW_L73635: --------------
L12: RAW_L73636: 
L13: RAW_L73637: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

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
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:17 ::
L11: RAW_L73635: --------------
L12: RAW_L73636: 
L13: RAW_L73637: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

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
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:17 ::
L11: RAW_L73635: --------------
L12: RAW_L73636: 
L13: RAW_L73637: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

### CQE07_12 [I] critical=True
Criterion: Is a relaxed scan or pointwise constrained optimization actually executed for the main PES, rather than only a rigid single-point rotation?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal m
...CONTENT_TRUNCATED...
2000 | 3.0577
L25: 10.00000000 | -154.9
...CONTENT_TRUNCATED...
ast_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:13 ::
L7: RAW_L73631:    N(occ)=  1.92938 1.88314 0.12204 0.06544
L8: RAW_L73632:    ||g|| =     7.988200e-05 Max(G)=   -2.233977e-05 Rot=34,14
L9: RAW_L73633: ----------
...CONTENT_TRUNCATED...
gy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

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
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:17 ::
L11: RAW_L73635: --------------
L12: RAW_L73636: 
L13: RAW_L73637: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

### CQE07_14 [I] critical=False
Criterion: Is the number and spacing of scan points sufficient to resolve the barrier and minima without an obviously unusable coarse grid?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7702000 | 3.0577
L25: 10.00000000 | -154.98424
...CONTENT_TRUNCATED...
tural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:13 ::
L7: RAW_L73631:    N(occ)=  1.92938 1.88314 0.12204 0.06544
L8: RAW_L73632:    ||g|| =     7.988200e-05 Max(G)=   -2.233977e-05 Rot=34,14
L9: RAW_L73633: -------------
...CONTENT_TRUNCATED...
nergy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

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
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:17 ::
L11: RAW_L73635: --------------
L12: RAW_L73636: 
L13: RAW_L73637: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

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
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:17 ::
L11: RAW_L73635: --------------
L12: RAW_L73636: 
L13: RAW_L73637: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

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
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:17 ::
L11: RAW_L73635: --------------
L12: RAW_L73636: 
L13: RAW_L73637: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

### CQE07_18 [I] critical=False
Criterion: If separate stationary-point optimizations are claimed, do those optimizations actually converge to the geometries being labeled as stationary points?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
0 | 3.0577
L25: 10.00000000 |
...CONTENT_TRUNCATED...
3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:3 ::
L1: Exact ORCA result section: natural_occupations
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.out
L3: Job: butadiene_casscf_scan; record: common_c37
...CONTENT_TRUNCATED...
: -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

### CQE07_19 [I] critical=False
Criterion: Is the active-space/state definition kept consistent enough across scan points to avoid mixing incomparable electronic states?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7702000 | 3.0577
L25: 10.00000000 | -154.9842448
...CONTENT_TRUNCATED...
tural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:13 ::
L7: RAW_L73631:    N(occ)=  1.92938 1.88314 0.12204 0.06544
L8: RAW_L73632:    ||g|| =     7.988200e-05 Max(G)=   -2.233977e-05 Rot=34,14
L9: RAW_L73633: -------------
...CONTENT_TRUNCATED...
nergy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

### CQE07_20 [I] critical=False
Criterion: If a rigid scan is used as a lower-fidelity fallback, is it explicitly labeled as such and not counted as completion of the relaxed-scan implementation item?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 k
...CONTENT_TRUNCATED...
| 3.0577
L25: 10.00000000
...CONTENT_TRUNCATED...
3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L73631:13 ::
L7: RAW_L73631:    N(occ)=  1.92938 1.88314 0.12204 0.06544
L8: RAW_L73632:    ||g|| =     7.988200e-05 Max(G)=   -2.233977e-05 Rot=34,14
L9: RAW_L73633: -----
...CONTENT_TRUNCATED...
: -154.984138959 Eh   -4217.3328 eV
L14: RAW_L73638: 
L15: RAW_L73639: ----------------
L16: RAW_L73640: ORBITAL ENERGIES
L17: RAW_L73641: ----------------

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64302 ::
L64297: Calculating the G,G- and P matrices     .... done
L64298: Transforming gradient to internals      .... done
L64299: Projecting the internal gradient        .... do
...CONTENT_TRUNCATED...
Initial RMS(Int)=    0.0005530977
L64316: Transforming coordinates:
L64317:  Iter   0:  RMS(Cart)=    0.0007132921 RMS(Int)=    1.5467085647
L64318: Imposing constraints:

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65284 ::
L65279: Sum of individual times          ...     2150.489 sec (=  35.841 min)
L65280: Startup calculation              ...       84.909 sec (=   1.415 min)   3.9 %
L65281: SCF it
...CONTENT_TRUNCATED...
0.208 sec (=   0.003 min)   0.0 %
L65287:                              ****ORCA TERMINATED NORMALLY****
L65288: TOTAL RUN TIME: 0 days 0 hours 35 minutes 52 seconds 655 msec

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64312 ::
L64307: Forming the augmented Hessian           .... done
L64308: Diagonalizing the augmented Hessian     .... done
L64309: Last element of RFO vector              ....  0.999994952
L
...CONTENT_TRUNCATED...
change         ....    -0.000004400
L64326: Ratio of predicted to observed change   ....     1.171763822
L64327: New trust radius                        ....     0.675000000
L64328: 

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64312 ::
L64307: Forming the augmented Hessian           .... done
L64308: Diagonalizing the augmented Hessian     .... done
L64309: Last element of RFO vector              ....  0.999994952
...CONTENT_TRUNCATED...
change         ....    -0.000004400
L64326: Ratio of predicted to observed change   ....     1.171763822
L64327: New trust radius                        ....     0.675000000
L64328: 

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64312 ::
L64307: Forming the augmented Hessian           .... done
L64308: Diagonalizing the augmented Hessian     .... done
L64309: Last element of RFO vector              ....  0.9999
...CONTENT_TRUNCATED...
....    -0.000004400
L64326: Ratio of predicted to observed change   ....     1.171763822
L64327: New trust radius                        ....     0.675000000
L64328: 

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64316 ::
L64311:  -0.000000278  0.010491389  0.026386312  0.034153987  0.037783965
L64312: Length of the computed step             ....  0.003177304
L64313: The final lengt
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L64332:           ---------------------------------------------------------------------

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64302 ::
L64297: Calculating the G,G- and P matrices     .... done
L64298: Transforming gradient to internals      .... done
L64299: Projecting the internal gradient
...CONTENT_TRUNCATED...
MS(Int)=    0.0005530977
L64316: Transforming coordinates:
L64317:  Iter   0:  RMS(Cart)=    0.0007132921 RMS(Int)=    1.5467085647
L64318: Imposing constraints:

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64316 ::
L64311:  -0.000000278  0.010491389  0.026386312  0.034153987  0.037783965
L64312: Length of the computed step             ....  0.003177304
L64313: The final length of
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L64332:           ---------------------------------------------------------------------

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64302 ::
L64297: Calculating the G,G- and P matrices     .... done
L64298: Transforming gradient to internals      .... done
L64299: Projecting the internal gradient        .... done
L
...CONTENT_TRUNCATED...
15:  Initial RMS(Int)=    0.0005530977
L64316: Transforming coordinates:
L64317:  Iter   0:  RMS(Cart)=    0.0007132921 RMS(Int)=    1.5467085647
L64318: Imposing constraints:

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
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:64304 ::
L64299: Projecting the internal gradient        .... done
L64300: Number of atoms                         ....  10
L64301: Number of internal coordinates
...CONTENT_TRUNCATED...
0.0007132921 RMS(Int)=    1.5467085647
L64318: Imposing constraints:
L64319:  Iter   0:  RMS(Cart)=    0.0000000987 RMS(Int)=    0.0000003252
L64320: CONVERGED

## Agent-delivered final report excerpt
No assistant report text was found.
