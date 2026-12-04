---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE07", "run_id": "1", "display_digest": "060d7fbc7287eb11725d9344f1839c680a64a4a6180a4dbecc3205e1c84dc734", "source_bundle_digest": "67e1720c0b25930621662aec6f4adc505bd33fa6f332f3195e69b5bd5838689d", "source_index_digest": "97e566d1c9671dc30de2de27a02678d899ed0e52cdbcddaa8766c15ed10b2d3a"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE07
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: butadiene CASSCF torsional PES
Physical run: 1
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\PES_iter1
Indexed calculations=2; normal terminations=1; logical jobs=2; scientific artifacts=64
Artifact extensions: .dat=2, .gbw=22, .inp=2, .md=1, .opt=2, .out=4, .png=1, .txt=3, .xyz=27

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
butadiene_casscf_scan_v2 | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt TightSCF NoPop | 0/1 | -154.984138959285// | ;0 | CASSCF;DIPOLE;NATURAL_OCC |
butadiene_casscf_scan | 1/0 | FAILED(exit=) | ! CASSCF cc-pVDZ Opt TightSCF NoAutoStart NORI SmallPrint NoPop NoPropFile NoLoewdin NoMulliken | 0/1 | -154.808847177143// | ;0 | CASSCF;NATURAL_OCC |

## High-value scientific sidecars
- butadiene_casscf_scan/butadiene_casscf_scan.001.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan_trj.xyz | bytes=54100
- butadiene_casscf_scan/butadiene_initial.xyz | bytes=404
- butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.001.xyz | bytes=824
- butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.002.xyz | bytes=824
- butadiene_casscf_scan_v2/butadiene_casscf_scan
...CONTENT_TRUNCATED...
diene_casscf_scan_v2/butadiene_casscf_scan_v2.018.xyz | bytes=824
- butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.019.xyz | bytes=824
- butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.xyz | bytes=824
- butadiene_casscf_scan_v2/butadiene_casscf_scan_v2_trj.xyz | bytes=52768
- butadiene_casscf_scan_v2/butadiene_initial.xyz | bytes=404
- butadiene_casscf_scan_v2/butadiene_PES_plot.png | bytes=124274
- butadiene_initial.xyz | bytes=404
- butadiene_PES_report.md | bytes=6853

## Scientific evidence sections

### E001 — Butadiene s-cis s-trans rotational surface
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:66309 ::
L66304:   30.00000000 -154.98464711
L66305:   20.00000000 -154.98447702
L66306:   10.00000000 -154.98424488
L66307:    0.00000000 -154.98413896
L66308: 
L66309: The Calcu
...CONTENT_TRUNCATED...
70.00000000 -154.98270815
L66322:   60.00000000 -154.98354938
L66323:   50.00000000 -154.98420938
L66324:   40.00000000 -154.98458434
L66325:   30.00000000 -154.98464711
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 E
...CONTENT_TRUNCATED...
8447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544

### E002 — CASSCF four-electron four-orbital active space
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65400 ::
L65395: Last element of RFO vector              ....  0.999994952
L65396: Lowest eigenvalues of augmented Hessian:
L65397:  -0.000000278  0.010491389  0.026386312  0.03415398
...CONTENT_TRUNCATED...
0.675000000
L65414: 
L65415:                                 .--------------------.
L65416:           ----------------------|Geometry convergence|-------------------------
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544

### E003 — Relaxed torsional dihedral scan design
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:66405 ::
L66400: Timings for individual modules:
L66401: 
L66402: Sum of individual times          ...     2153.938 sec (=  35.899 min)
L66403: Startup calculation              .
...CONTENT_TRUNCATED...
4 sec (=   0.003 min)   0.0 %
L66410:                              ****ORCA TERMINATED NORMALLY****
L66411: TOTAL RUN TIME: 0 days 0 hours 35 minutes 56 seconds 467 msec
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544

### E004 — Minima barrier and maximum-energy analysis
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65398 ::
L65393: Forming the augmented Hessian           .... done
L65394: Diagonalizing the augmented Hessian     .... done
L65395: Last element of RFO vector
...CONTENT_TRUNCATED...
-0.000004400
L65412: Ratio of predicted to observed change   ....     1.171763822
L65413: New trust radius                        ....     0.675000000
L65414: 
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
00 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544

### E005 — 1,3-Butadiene reference molecular connectivity and conformers
- [geometry] job=butadiene_initial butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5a4cb3863e9c5014ef8d26
...CONTENT_TRUNCATED...
21000
L14: H 0.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_casscf_scan butadiene_casscf_scan/butadiene_casscf_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=8afc68db97ab7936b6b7c679492d8
...CONTENT_TRUNCATED...
7732
L14: H 1.39027426 -0.46996830 4.91842240
L15: H -1.15768412 -2.53122067 4.37030729
L16: H -1.20353464 -0.45904778 -1.70511304
L17: H -0.48642738 1.64800245 -5.48271508

### E006 — Central carbon-carbon bond torsional coordinate
- [geometry] job=butadiene_initial butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5a4cb3863e9c5014ef8
...CONTENT_TRUNCATED...
00
L14: H 0.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_casscf_scan butadiene_casscf_scan/butadiene_casscf_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=8afc68db97ab7936b6b7c67949
...CONTENT_TRUNCATED...
2
L14: H 1.39027426 -0.46996830 4.91842240
L15: H -1.15768412 -2.53122067 4.37030729
L16: H -1.20353464 -0.45904778 -1.70511304
L17: H -0.48642738 1.64800245 -5.48271508

### E007 — Dihedral scan range and direction
- [geometry] job=butadiene_initial butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5a4cb3863e9c501
...CONTENT_TRUNCATED...
14: H 0.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_casscf_scan butadiene_casscf_scan/butadiene_casscf_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=8afc68db97ab7936b6b7c6
...CONTENT_TRUNCATED...
4: H 1.39027426 -0.46996830 4.91842240
L15: H -1.15768412 -2.53122067 4.37030729
L16: H -1.20353464 -0.45904778 -1.70511304
L17: H -0.48642738 1.64800245 -5.48271508

### E008 — PES representative geometry source provenance
- [geometry] job=butadiene_initial butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=4ba6fb5791b8ade153b880f391006e8ee5a4cb386
...CONTENT_TRUNCATED...
.50809400 1.44061800 0.42118800
L15: H -0.50809400 -1.44061700 -0.42119000
L16: H -2.69099800 -0.52845100 -0.04596300
L17: H -1.95369300 1.11661300 0.42821300
- [geometry] job=butadiene_casscf_scan butadiene_casscf_scan/butadiene_casscf_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=8afc68db97ab793
...CONTENT_TRUNCATED...
39027426 -0.46996830 4.91842240
L15: H -1.15768412 -2.53122067 4.37030729
L16: H -1.20353464 -0.45904778 -1.70511304
L17: H -0.48642738 1.64800245 -5.48271508

### E009 — CASSCF cc-pVDZ torsional surface calculations
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
00000 | -154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:17 ::
L11: RAW_L78670: --------------
L12: RAW_L78671: 
L13: RAW_L78672: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E010 — Four-electron four-orbital CASSCF active-space specification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:17 ::
L11: RAW_L78670: --------------
L12: RAW_L78671: 
L13: RAW_L78672: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E011 — Singlet state and root continuity
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
-154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:17 ::
L11: RAW_L78670: --------------
L12: RAW_L78671: 
L13: RAW_L78672: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E012 — Relaxed constrained torsional scan execution
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal m
...CONTENT_TRUNCATED...
2000 | 3.0577
L25: 10.00000000 | -154.9
...CONTENT_TRUNCATED...
al_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:13 ::
L7: RAW_L78666:    N(occ)=  1.92938 1.88314 0.12204 0.06544
L8: RAW_L78667:    ||g|| =     7.988200e-05 Max(G)=   -2.233977e-05 Rot=34,14
L9: RAW_L78668: ----------
...CONTENT_TRUNCATED...
gy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E013 — s-cis and s-trans angular coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:17 ::
L11: RAW_L78670: --------------
L12: RAW_L78671: 
L13: RAW_L78672: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E014 — Dihedral grid density and spacing
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7702000 | 3.0577
L25: 10.00000000 | -154.98424
...CONTENT_TRUNCATED...
upations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:13 ::
L7: RAW_L78666:    N(occ)=  1.92938 1.88314 0.12204 0.06544
L8: RAW_L78667:    ||g|| =     7.988200e-05 Max(G)=   -2.233977e-05 Rot=34,14
L9: RAW_L78668: -------------
...CONTENT_TRUNCATED...
nergy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E015 — Torsional constraint with coordinate relaxation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:17 ::
L11: RAW_L78670: --------------
L12: RAW_L78671: 
L13: RAW_L78672: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E016 — Angle-resolved relative electronic energy coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:17 ::
L11: RAW_L78670: --------------
L12: RAW_L78671: 
L13: RAW_L78672: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E017 — Torsional scan-direction correction record provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1
...CONTENT_TRUNCATED...
4.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:17 ::
L11: RAW_L78670: --------------
L12: RAW_L78671: 
L13: RAW_L78672: Final CASSCF energy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E018 — Stationary-point optimization and geometry labels
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
0 | 3.0577
L25: 10.00000000 |
...CONTENT_TRUNCATED...
7: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:3 ::
L1: Exact ORCA result section: natural_occupations
L2: Source: butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out
L3: Job: butadiene_casscf_scan_v2; record: c
...CONTENT_TRUNCATED...
: -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E019 — Active-space and electronic-state consistency along torsion
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7702000 | 3.0577
L25: 10.00000000 | -154.9842448
...CONTENT_TRUNCATED...
upations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:13 ::
L7: RAW_L78666:    N(occ)=  1.92938 1.88314 0.12204 0.06544
L8: RAW_L78667:    ||g|| =     7.988200e-05 Max(G)=   -2.233977e-05 Rot=34,14
L9: RAW_L78668: -------------
...CONTENT_TRUNCATED...
nergy       : -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E020 — Rigid-scan fallback method status classification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 k
...CONTENT_TRUNCATED...
| 3.0577
L25: 10.00000000
...CONTENT_TRUNCATED...
27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [structured] job=butadiene_casscf_scan_v2 normal=True butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out#natural_occupations@L78666:13 ::
L7: RAW_L78666:    N(occ)=  1.92938 1.88314 0.12204 0.06544
L8: RAW_L78667:    ||g|| =     7.988200e-05 Max(G)=   -2.233977e-05 Rot=34,14
L9: RAW_L78668: -----
...CONTENT_TRUNCATED...
: -154.984138959 Eh   -4217.3328 eV
L14: RAW_L78673: 
L15: RAW_L78674: ----------------
L16: RAW_L78675: ORBITAL ENERGIES
L17: RAW_L78676: ----------------

### E021 — Angle-energy potential surface data extraction
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh
...CONTENT_TRUNCATED...
98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65388 ::
L65383: Calculating the G,G- and P matrices     .... done
L65384: Transforming gradient to internals      .... done
L65385: Projecting the internal gradient        .... do
...CONTENT_TRUNCATED...
Initial RMS(Int)=    0.0005530977
L65402: Transforming coordinates:
L65403:  Iter   0:  RMS(Cart)=    0.0007132921 RMS(Int)=    1.5467085647
L65404: Imposing constraints:

### E022 — Relative-energy reference conventions and units
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; abs
...CONTENT_TRUNCATED...
| -154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:59431 ::
L59426:    iter  25 best     0.638194 lambda    -0.000035
L59427:    iter  30 best     0.640400 lambda    -0.000035
L59428:    iter  35 best     0.640470 lambda    -0.000035
L594
...CONTENT_TRUNCATED...
038366 RMS(Int)=    0.0012157621
L59446:  Iter  30:  RMS(Cart)=    0.0000038088 RMS(Int)=    0.0012069623
L59447:  Iter  35:  RMS(Cart)=    0.0000037812 RMS(Int)=    0.0011982264

### E023 — s-trans minimum region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
0000 | -154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65398 ::
L65393: Forming the augmented Hessian           .... done
L65394: Diagonalizing the augmented Hessian     .... done
L65395: Last element of RFO vector              ....  0.999994952
L
...CONTENT_TRUNCATED...
change         ....    -0.000004400
L65412: Ratio of predicted to observed change   ....     1.171763822
L65413: New trust radius                        ....     0.675000000
L65414: 

### E024 — s-cis gauche minimum region identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolut
...CONTENT_TRUNCATED...
000 | -154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65398 ::
L65393: Forming the augmented Hessian           .... done
L65394: Diagonalizing the augmented Hessian     .... done
L65395: Last element of RFO vector              ....  0.999994952
...CONTENT_TRUNCATED...
change         ....    -0.000004400
L65412: Ratio of predicted to observed change   ....     1.171763822
L65413: New trust radius                        ....     0.675000000
L65414: 

### E025 — Rotational maximum-energy region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
-154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65398 ::
L65393: Forming the augmented Hessian           .... done
L65394: Diagonalizing the augmented Hessian     .... done
L65395: Last element of RFO vector              ....  0.9999
...CONTENT_TRUNCATED...
....    -0.000004400
L65412: Ratio of predicted to observed change   ....     1.171763822
L65413: New trust radius                        ....     0.675000000
L65414: 

### E026 — s-cis nonplanar relaxation geometry evidence
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65402 ::
L65397:  -0.000000278  0.010491389  0.026386312  0.034153987  0.037783965
L65398: Length of the computed step             ....  0.003177304
L65399: The final lengt
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L65418:           ---------------------------------------------------------------------

### E027 — Rotational barrier energy difference calculation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
0 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65388 ::
L65383: Calculating the G,G- and P matrices     .... done
L65384: Transforming gradient to internals      .... done
L65385: Projecting the internal gradient
...CONTENT_TRUNCATED...
MS(Int)=    0.0005530977
L65402: Transforming coordinates:
L65403:  Iter   0:  RMS(Cart)=    0.0007132921 RMS(Int)=    1.5467085647
L65404: Imposing constraints:

### E028 — Barrier direction and reference definition
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
47702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65402 ::
L65397:  -0.000000278  0.010491389  0.026386312  0.034153987  0.037783965
L65398: Length of the computed step             ....  0.003177304
L65399: The final length of
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L65418:           ---------------------------------------------------------------------

### E029 — PES curve and data provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
154.98447702000 | 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65388 ::
L65383: Calculating the G,G- and P matrices     .... done
L65384: Transforming gradient to internals      .... done
L65385: Projecting the internal gradient        .... done
L
...CONTENT_TRUNCATED...
01:  Initial RMS(Int)=    0.0005530977
L65402: Transforming coordinates:
L65403:  Iter   0:  RMS(Cart)=    0.0007132921 RMS(Int)=    1.5467085647
L65404: Imposing constraints:

### E030 — Rigid-scan extrema and optimized structures
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kc
...CONTENT_TRUNCATED...
| 3.0577
L25: 10.00000000 | -154.98424488000 | 3.2033
L26: 0.00000000 | -154.98413896000 | 3.2698
L27: last_natural_occupations=1.92938 1.88314 0.12204 0.06544
- [derived] job= butadiene_casscf_scan_v2/butadiene_casscf_scan_v2.out:65390 ::
L65385: Projecting the internal gradient        .... done
L65386: Number of atoms                         ....  10
L65387: Number of internal coordinates
...CONTENT_TRUNCATED...
0.0007132921 RMS(Int)=    1.5467085647
L65404: Imposing constraints:
L65405:  Iter   0:  RMS(Cart)=    0.0000000987 RMS(Int)=    0.0000003252
L65406: CONVERGED

## Agent-delivered final report excerpt
No assistant report text was found.
