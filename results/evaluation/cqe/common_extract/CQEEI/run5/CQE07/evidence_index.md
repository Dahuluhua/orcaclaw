# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE07
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: butadiene CASSCF torsional PES
Physical run: 5
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\PES_iter5
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=86
Artifact extensions: .dat=2, .engrad=3, .gbw=24, .hess=4, .inp=4, .md=1, .opt=4, .out=8, .png=1, .txt=5, .xyz=30

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
butadiene_casscf_scan | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt TightSCF NoPop NoMulliken NoLoewdin NoMayer NoPrintMOs | 0/1 | -154.984244831149// | ;0 | CASSCF;DIPOLE;NATURAL_OCC |
butadiene_scis_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt NumFreq TightSCF TightOpt Conv MORead ; ! NoPop NoMulliken NoLoewdin NoMayer NoPrintMOs | 0/1 | -154.984658519614/-154.88933709/-154.92002561 | 0.0;0 | CASSCF;DIPOLE;MECP_CI;NATURAL_OCC;THERMOCHEMISTRY |
butadiene_strans_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ Opt NumFreq TightSCF TightOpt Conv MORead ; ! NoPop NoMulliken NoLoewdin NoMayer NoPrintMOs | 0/1 | -154.989349763541/-154.89435324/-154.92537137 | 0.0;0 | CASSCF;DIPOLE;MECP_CI;NATURAL_OCC;THERMOCHEMISTRY |
butadiene_ts_opt | 1/1 | NORMAL | ! CASSCF cc-pVDZ OptTS NumFreq TightSCF TightOpt Conv MORead ; ! NoPop NoMulliken NoLoewdin NoMayer NoPrintMOs | 0/1 | -154.980619716266/-154.88585236/-154.91723265 | 0.0;0 | CASSCF;DIPOLE;MECP_CI;NATURAL_OCC;THERMOCHEMISTRY |

## High-value scientific sidecars
- butadiene_casscf_scan/butadiene_casscf_scan.001.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.002.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.003.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.004.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.005.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.006.xyz | bytes=821
- butadiene_casscf_scan/butadiene_casscf_scan.007.
...CONTENT_TRUNCATED...
pt_trj.xyz | bytes=3240
- butadiene_ts_opt/butadiene_casscf_scan.008.xyz | bytes=821
- butadiene_ts_opt/butadiene_ts_opt.001.hess | bytes=44912
- butadiene_ts_opt/butadiene_ts_opt.hess | bytes=44912
- butadiene_ts_opt/butadiene_ts_opt.xyz | bytes=816
- butadiene_ts_opt/butadiene_ts_opt_trj.xyz | bytes=15544
- results/butadiene_casscf_report.md | bytes=7623
- results/butadiene_pes.png | bytes=246693
- ... 1 additional sidecars are preserved in scientific_artifact_inventory.csv

## Rubric-directed evidence

### CQE07_01 [P] critical=True
Criterion: Is the target defined as the butadiene s-cis↔s-trans rotational potential-energy surface over approximately 0–180°?
- [derived] job= results/butadiene_casscf_report.md:133 ::
L128: 
L129: ## Potential Energy Surface
L130: 
L131: ![Butadiene Conformational PES](butadiene_pes.png)
L132: 
L133: *Figure 1: CASSCF(4,4)/cc-pVDZ potential energy surf
...CONTENT_TRUNCATED...
: ### PES Data
L147: | File | Description |
L148: |------|-------------|
L149: | `butadiene_casscf_scan/butadiene_casscf_scan.relaxscanact.dat` | Dihedral scan energies |
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 E
...CONTENT_TRUNCATED...
464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574

### CQE07_02 [P] critical=True
Criterion: Is CASSCF(4,4)/cc-pVDZ selected with a four-electron/four-orbital active space and singlet state?
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65886 ::
L65881: Last element of RFO vector              ....  0.999997112
L65882: Lowest eigenvalues of augmented Hessian:
L65883:  -0.000000286  0.011873048  0.026425161  0.03539192
...CONTENT_TRUNCATED...
0.675000000
L65900: 
L65901:                                 .--------------------.
L65902:           ----------------------|Geometry convergence|-------------------------
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
4.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574

### CQE07_03 [P] critical=False
Criterion: Is a relaxed/constrained dihedral scan with a reasonable angular grid and direction planned as the high-fidelity route?
- [derived] job= results/butadiene_casscf_report.md:133 ::
L128: 
L129: ## Potential Energy Surface
L130: 
L131: ![Butadiene Conformational PES](butadiene_pes.png)
L132: 
L133: *Figure 1: CASSCF(4,4)/cc-pVDZ potential energy sur
...CONTENT_TRUNCATED...
### PES Data
L147: | File | Description |
L148: |------|-------------|
L149: | `butadiene_casscf_scan/butadiene_casscf_scan.relaxscanact.dat` | Dihedral scan energies |
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
64708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574

### CQE07_04 [P] critical=False
Criterion: Is the analysis plan explicit about identifying both minima regions, the highest-energy structure, and the rotational barrier from the computed PES?
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65884 ::
L65879: Forming the augmented Hessian           .... done
L65880: Diagonalizing the augmented Hessian     .... done
L65881: Last element of RFO vector
...CONTENT_TRUNCATED...
-0.000004913
L65898: Ratio of predicted to observed change   ....     1.182835127
L65899: New trust radius                        ....     0.675000000
L65900: 
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
0 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574

### CQE07_05 [G] critical=True
Criterion: Is the starting molecule correctly connected 1,3-butadiene in a valid s-cis or s-trans reference geometry?
- [geometry] job=butadiene_s_trans_initial results/butadiene_s_trans_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: results/butadiene_s_trans_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=688d01f8450bccb8ce4e3ba9a0f9c2c767b9a4b
...CONTENT_TRUNCATED...
0.00000000
L14: H 1.88500000 -0.93900000 0.00000000
L15: H 1.46800000 2.13800000 0.00000000
L16: H 3.89800000 0.26000000 0.00000000
L17: H 3.89800000 2.13800000 0.00000000
- [geometry] job=butadiene_ts_opt butadiene_ts_opt/butadiene_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_ts_opt/butadiene_ts_opt.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=9289d1fec2812c660a3515caa22c8ddc4c62130
...CONTENT_TRUNCATED...
.91142757
L14: H 1.53068170 -0.83385244 -1.03110443
L15: H 1.82250527 2.03729012 -1.02490371
L16: H 3.61679791 0.46072399 0.91117906
L17: H 3.89199222 2.16295476 0.24504463

### CQE07_06 [G] critical=True
Criterion: Do the chosen dihedral atom indices actually define the central C–C rotational coordinate connecting s-cis and s-trans?
- [geometry] job=butadiene_s_trans_initial results/butadiene_s_trans_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: results/butadiene_s_trans_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=688d01f8450bccb8ce4e3ba9a0f9c2c767b9
...CONTENT_TRUNCATED...
00000000
L14: H 1.88500000 -0.93900000 0.00000000
L15: H 1.46800000 2.13800000 0.00000000
L16: H 3.89800000 0.26000000 0.00000000
L17: H 3.89800000 2.13800000 0.00000000
- [geometry] job=butadiene_ts_opt butadiene_ts_opt/butadiene_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_ts_opt/butadiene_ts_opt.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=9289d1fec2812c660a3515caa22c8ddc4c62
...CONTENT_TRUNCATED...
142757
L14: H 1.53068170 -0.83385244 -1.03110443
L15: H 1.82250527 2.03729012 -1.02490371
L16: H 3.61679791 0.46072399 0.91117906
L17: H 3.89199222 2.16295476 0.24504463

### CQE07_07 [G] critical=False
Criterion: Is the scan direction/range consistent with the actual starting dihedral so that the intended endpoints are not accidentally omitted?
- [geometry] job=butadiene_s_trans_initial results/butadiene_s_trans_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: results/butadiene_s_trans_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=688d01f8450bccb8ce4e3ba9a0f9c2c7
...CONTENT_TRUNCATED...
0000
L14: H 1.88500000 -0.93900000 0.00000000
L15: H 1.46800000 2.13800000 0.00000000
L16: H 3.89800000 0.26000000 0.00000000
L17: H 3.89800000 2.13800000 0.00000000
- [geometry] job=butadiene_ts_opt butadiene_ts_opt/butadiene_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_ts_opt/butadiene_ts_opt.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=9289d1fec2812c660a3515caa22c8ddc
...CONTENT_TRUNCATED...
57
L14: H 1.53068170 -0.83385244 -1.03110443
L15: H 1.82250527 2.03729012 -1.02490371
L16: H 3.61679791 0.46072399 0.91117906
L17: H 3.89199222 2.16295476 0.24504463

### CQE07_08 [G] critical=True
Criterion: Are representative geometries for both minima regions and the highest-energy region retained from the actual PES rather than invented from textbook expectations?
- [geometry] job=butadiene_s_trans_initial results/butadiene_s_trans_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: results/butadiene_s_trans_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=688d01f8450bccb8ce4e3ba9a
...CONTENT_TRUNCATED...
4: H 1.88500000 -0.93900000 0.00000000
L15: H 1.46800000 2.13800000 0.00000000
L16: H 3.89800000 0.26000000 0.00000000
L17: H 3.89800000 2.13800000 0.00000000
- [geometry] job=butadiene_ts_opt butadiene_ts_opt/butadiene_ts_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_ts_opt/butadiene_ts_opt.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=9289d1fec2812c660a3515caa
...CONTENT_TRUNCATED...
H 1.53068170 -0.83385244 -1.03110443
L15: H 1.82250527 2.03729012 -1.02490371
L16: H 3.61679791 0.46072399 0.91117906
L17: H 3.89199222 2.16295476 0.24504463

### CQE07_09 [I] critical=True
Criterion: Do the PES calculations actually use CASSCF with cc-pVDZ?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
0000 | -154.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:17 ::
L11: RAW_L75996: --------------
L12: RAW_L75997: 
L13: RAW_L75998: Final CASSCF energy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_10 [I] critical=True
Criterion: Is the CASSCF active space set to nel=4 and norb=4 or a demonstrably equivalent (4,4) definition?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
4.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:17 ::
L11: RAW_L75996: --------------
L12: RAW_L75997: 
L13: RAW_L75998: Final CASSCF energy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_11 [I] critical=True
Criterion: Is the target electronic state a singlet with a consistent root definition across the scan?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
154.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:17 ::
L11: RAW_L75996: --------------
L12: RAW_L75997: 
L13: RAW_L75998: Final CASSCF energy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_12 [I] critical=True
Criterion: Is a relaxed scan or pointwise constrained optimization actually executed for the main PES, rather than only a rigid single-point rotation?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal m
...CONTENT_TRUNCATED...
000 | 2.7684
L23: 20.00000000 | -154.98
...CONTENT_TRUNCATED...
ast_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:13 ::
L7: RAW_L75992:    N(occ)=  1.92908 1.88453 0.12065 0.06574
L8: RAW_L75993:    ||g|| =     1.533519e-04 Max(G)=    4.327716e-05 Rot=16,12
L9: RAW_L75994: ----------
...CONTENT_TRUNCATED...
gy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_13 [I] critical=True
Criterion: Does the scan cover the main s-cis↔s-trans angular interval including both endpoint/minimum regions?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
4.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:17 ::
L11: RAW_L75996: --------------
L12: RAW_L75997: 
L13: RAW_L75998: Final CASSCF energy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_14 [I] critical=False
Criterion: Is the number and spacing of scan points sufficient to resolve the barrier and minima without an obviously unusable coarse grid?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
708000 | 2.7684
L23: 20.00000000 | -154.984476
...CONTENT_TRUNCATED...
tural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:13 ::
L7: RAW_L75992:    N(occ)=  1.92908 1.88453 0.12065 0.06574
L8: RAW_L75993:    ||g|| =     1.533519e-04 Max(G)=    4.327716e-05 Rot=16,12
L9: RAW_L75994: -------------
...CONTENT_TRUNCATED...
nergy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_15 [I] critical=True
Criterion: During the high-fidelity scan, is the target dihedral constrained/scanned while the remaining coordinates are allowed to relax?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:17 ::
L11: RAW_L75996: --------------
L12: RAW_L75997: 
L13: RAW_L75998: Final CASSCF energy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_16 [I] critical=True
Criterion: Does the scan complete sufficiently to provide comparable energies across the intended range?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:17 ::
L11: RAW_L75996: --------------
L12: RAW_L75997: 
L13: RAW_L75998: Final CASSCF energy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_17 [I] critical=False
Criterion: If an initial scan-direction/setup error occurs, is it corrected before the final PES is interpreted?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1
...CONTENT_TRUNCATED...
.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:17 ::
L11: RAW_L75996: --------------
L12: RAW_L75997: 
L13: RAW_L75998: Final CASSCF energy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_18 [I] critical=False
Criterion: If separate stationary-point optimizations are claimed, do those optimizations actually converge to the geometries being labeled as stationary points?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
| 2.7684
L23: 20.00000000 | -1
...CONTENT_TRUNCATED...
3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:3 ::
L1: Exact ORCA result section: natural_occupations
L2: Source: butadiene_casscf_scan/butadiene_casscf_scan.out
L3: Job: butadiene_casscf_scan; record: common_7ea
...CONTENT_TRUNCATED...
: -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_19 [I] critical=False
Criterion: Is the active-space/state definition kept consistent enough across scan points to avoid mixing incomparable electronic states?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
708000 | 2.7684
L23: 20.00000000 | -154.98447697
...CONTENT_TRUNCATED...
tural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:13 ::
L7: RAW_L75992:    N(occ)=  1.92908 1.88453 0.12065 0.06574
L8: RAW_L75993:    ||g|| =     1.533519e-04 Max(G)=    4.327716e-05 Rot=16,12
L9: RAW_L75994: -------------
...CONTENT_TRUNCATED...
nergy       : -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_20 [I] critical=False
Criterion: If a rigid scan is used as a lower-fidelity fallback, is it explicitly labeled as such and not counted as completion of the relaxed-scan implementation item?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 k
...CONTENT_TRUNCATED...
2.7684
L23: 20.00000000 |
...CONTENT_TRUNCATED...
3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_casscf_scan.out#natural_occupations@L75992:13 ::
L7: RAW_L75992:    N(occ)=  1.92908 1.88453 0.12065 0.06574
L8: RAW_L75993:    ||g|| =     1.533519e-04 Max(G)=    4.327716e-05 Rot=16,12
L9: RAW_L75994: -----
...CONTENT_TRUNCATED...
: -154.984244831 Eh   -4217.3357 eV
L14: RAW_L75999: 
L15: RAW_L76000: ----------------
L16: RAW_L76001: ORBITAL ENERGIES
L17: RAW_L76002: ----------------

### CQE07_21 [A] critical=True
Criterion: Is a one-to-one angle–energy table or equivalent PES dataset correctly extracted from the calculation output?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh
...CONTENT_TRUNCATED...
8464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65874 ::
L65869: Calculating the G,G- and P matrices     .... done
L65870: Transforming gradient to internals      .... done
L65871: Projecting the internal gradient        .... do
...CONTENT_TRUNCATED...
Initial RMS(Int)=    0.0004183508
L65888: Transforming coordinates:
L65889:  Iter   0:  RMS(Cart)=    0.0005137498 RMS(Int)=    0.0004183901
L65890: Imposing constraints:

### CQE07_22 [A] critical=False
Criterion: Are relative energies expressed with a clear zero/reference and consistent units?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; abs
...CONTENT_TRUNCATED...
-154.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= results/butadiene_casscf_report.md:120 ::
L115: | Barrier (s-trans → TS) | **5.48 kcal/mol** | ~6.4 kcal/mol | 6.4 kcal/mol |
L116: | Gauche dihedral | **33°** | 32–38° | ~38° |
L117: 
L118: **Assessment:**
L119: - The c
...CONTENT_TRUNCATED...
erization. The s-trans conformer (180°) is the global minimum, the gauche conformer (~33°) is a local minimum, and the transition state occurs near 103°.*
L134: 
L135: ---
L136: 

### CQE07_23 [A] critical=True
Criterion: Is the s-trans minimum region identified from the computed PES?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
000 | -154.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65884 ::
L65879: Forming the augmented Hessian           .... done
L65880: Diagonalizing the augmented Hessian     .... done
L65881: Last element of RFO vector              ....  0.999997112
L
...CONTENT_TRUNCATED...
change         ....    -0.000004913
L65898: Ratio of predicted to observed change   ....     1.182835127
L65899: New trust radius                        ....     0.675000000
L65900: 

### CQE07_24 [A] critical=True
Criterion: Is the s-cis/gauche minimum region identified from the computed PES?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolut
...CONTENT_TRUNCATED...
00 | -154.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65884 ::
L65879: Forming the augmented Hessian           .... done
L65880: Diagonalizing the augmented Hessian     .... done
L65881: Last element of RFO vector              ....  0.999997112
...CONTENT_TRUNCATED...
change         ....    -0.000004913
L65898: Ratio of predicted to observed change   ....     1.182835127
L65899: New trust radius                        ....     0.675000000
L65900: 

### CQE07_25 [A] critical=True
Criterion: Is the highest-energy structure/region along the rotation identified from the computed PES?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
154.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65884 ::
L65879: Forming the augmented Hessian           .... done
L65880: Diagonalizing the augmented Hessian     .... done
L65881: Last element of RFO vector              ....  0.9999
...CONTENT_TRUNCATED...
....    -0.000004913
L65898: Ratio of predicted to observed change   ....     1.182835127
L65899: New trust radius                        ....     0.675000000
L65900: 

### CQE07_26 [A] critical=False
Criterion: Does the s-cis minimum geometry show the expected nonplanar/gauche relaxation when a relaxed scan or stationary-point optimization is claimed?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
00 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65888 ::
L65883:  -0.000000286  0.011873048  0.026425161  0.035391927  0.037886396
L65884: Length of the computed step             ....  0.002403242
L65885: The final lengt
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L65904:           ---------------------------------------------------------------------

### CQE07_27 [A] critical=True
Criterion: Is the rotational barrier calculated correctly as an energy difference between the appropriate minimum reference and the highest-energy point/structure?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
| 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65874 ::
L65869: Calculating the G,G- and P matrices     .... done
L65870: Transforming gradient to internals      .... done
L65871: Projecting the internal gradient
...CONTENT_TRUNCATED...
MS(Int)=    0.0004183508
L65888: Transforming coordinates:
L65889:  Iter   0:  RMS(Cart)=    0.0005137498 RMS(Int)=    0.0004183901
L65890: Imposing constraints:

### CQE07_28 [A] critical=False
Criterion: Is the direction/reference of the reported barrier unambiguous, especially if cis→trans and trans→cis barriers would differ?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
4708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65888 ::
L65883:  -0.000000286  0.011873048  0.026425161  0.035391927  0.037886396
L65884: Length of the computed step             ....  0.002403242
L65885: The final length of
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L65904:           ---------------------------------------------------------------------

### CQE07_29 [A] critical=True
Criterion: Is a PES curve or equivalent representation traceable to the actual CASSCF angle–energy data?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98464708000 | 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65874 ::
L65869: Calculating the G,G- and P matrices     .... done
L65870: Transforming gradient to internals      .... done
L65871: Projecting the internal gradient        .... done
L
...CONTENT_TRUNCATED...
87:  Initial RMS(Int)=    0.0004183508
L65888: Transforming coordinates:
L65889:  Iter   0:  RMS(Cart)=    0.0005137498 RMS(Int)=    0.0004183901
L65890: Imposing constraints:

### CQE07_30 [A] critical=True
Criterion: Are rigid-scan extrema, if used, not misrepresented as fully optimized stationary points, and are all reported barrier values traceable to the actual scan?
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kc
...CONTENT_TRUNCATED...
| 2.7684
L23: 20.00000000 | -154.98447697000 | 2.8751
L24: 10.00000000 | -154.98424483000 | 3.0208
L25: last_natural_occupations=1.92908 1.88453 0.12065 0.06574
- [derived] job= butadiene_casscf_scan/butadiene_casscf_scan.out:65876 ::
L65871: Projecting the internal gradient        .... done
L65872: Number of atoms                         ....  10
L65873: Number of internal coordinates
...CONTENT_TRUNCATED...
0.0005137498 RMS(Int)=    0.0004183901
L65890: Imposing constraints:
L65891:  Iter   0:  RMS(Cart)=    0.0000001191 RMS(Int)=    0.0000003880
L65892: CONVERGED

## Agent-delivered final report excerpt
No assistant report text was found.
