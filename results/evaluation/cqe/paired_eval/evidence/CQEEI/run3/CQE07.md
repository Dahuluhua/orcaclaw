---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE07", "run_id": "3", "display_digest": "81e5f5321cbb494bcad514efa87165184764779f09e6f4fc24533a6e37e5b3f3", "source_bundle_digest": "4a910c61cdfb816d1364e901227766d6e387808bdfb6d20c9de9d976c3058010", "source_index_digest": "b9b449599f43e4f304c77a9ba6cbe8404c76593a3f9ad83a77acd1150738bc50"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE07
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: butadiene CASSCF torsional PES
Physical run: 3
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\Kinetics_benchmark\Kinetics_benchmark\PES_iter3
Indexed calculations=1; normal terminations=1; logical jobs=1; scientific artifacts=55
Artifact extensions: .dat=2, .gbw=20, .inp=1, .md=1, .opt=1, .out=5, .png=1, .txt=2, .xyz=22

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
butadiene_casscf_scan | 1/1 | NORMAL | ! CASSCF cc-pVDZ TightSCF Opt | 0/1 | -154.984138814461// | ;0 | CASSCF;DIPOLE;NATURAL_OCC;POPULATIONS |

## High-value scientific sidecars
- butadiene_casscf_scan/butadiene_initial.xyz | bytes=508
- butadiene_casscf_scan/butadiene_PES_plot.png | bytes=100332
- butadiene_casscf_scan/butadiene_pes_scan.001.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan.002.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan.003.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan.004.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan.005.xyz | bytes=818
- butadiene
...CONTENT_TRUNCATED...
butadiene_pes_scan.015.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan.016.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan.017.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan.018.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan.019.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan.xyz | bytes=818
- butadiene_casscf_scan/butadiene_pes_scan_trj.xyz | bytes=53262
- butadiene_casscf_scan/butadiene_rotation_report.md | bytes=7999

## Scientific evidence sections

### E001 — Butadiene s-cis s-trans rotational surface
- [derived] job= butadiene_casscf_scan/butadiene_rotation_report.md:152 ::
L147:    - Planar s-cis is a saddle point (ΔE = 3.27 kcal/mol)
L148:    - The main rotational barrier is 5.46 kcal/mol at ~100° dihedral
L149: 
L150: 3. **The rotational
...CONTENT_TRUNCATED...
ies |
L164: | `butadiene_pes_scan.001-019.xyz` | Individual scan point geometries |
L165: | `butadiene_PES_plot.png` | PES energy profile figure |
L166: 
L167: ---
L168: 
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 E
...CONTENT_TRUNCATED...
8447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543

### E002 — CASSCF four-electron four-orbital active space
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55611 ::
L55606: Last element of RFO vector              ....  0.999983056
L55607: Lowest eigenvalues of augmented Hessian:
L55608:  -0.000001140  0.010436778  0.026395631  0.03697707
...CONTENT_TRUNCATED...
0.337500000
L55625: 
L55626:                                 .--------------------.
L55627:           ----------------------|Geometry convergence|-------------------------
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543

### E003 — Relaxed torsional dihedral scan design
- [derived] job= butadiene_casscf_scan/butadiene_rotation_report.md:150 ::
L145:    - s-trans is the global minimum (ΔE = 0.0 kcal/mol)
L146:    - The gauche conformer is the true local minimum (ΔE = 2.95 kcal/mol), NOT planar s-cis
L147:    -
...CONTENT_TRUNCATED...
ptimized geometries |
L164: | `butadiene_pes_scan.001-019.xyz` | Individual scan point geometries |
L165: | `butadiene_PES_plot.png` | PES energy profile figure |
L166: 
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543

### E004 — Minima barrier and maximum-energy analysis
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55609 ::
L55604: Forming the augmented Hessian           .... done
L55605: Diagonalizing the augmented Hessian     .... done
L55606: Last element of RFO vector
...CONTENT_TRUNCATED...
-0.000025417
L55623: Ratio of predicted to observed change   ....     1.089307829
L55624: New trust radius                        ....     0.337500000
L55625: 
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
00 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543

### E005 — 1,3-Butadiene reference molecular connectivity and conformers
- [geometry] job=butadiene_initial butadiene_casscf_scan/butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=dfcf31202bee25a4105b3b99197b7a69d
...CONTENT_TRUNCATED...
9671200
L14: H -0.61792300 0.75708900 -1.18186800
L15: H 0.61792200 -0.75708900 1.31286700
L16: H 1.86189500 0.67684300 -1.08443200
L17: H 2.72416700 -0.18167800 0.32770300
- [geometry] job=butadiene_pes_scan butadiene_casscf_scan/butadiene_pes_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_pes_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=371b2e162745624f891ee35fa111d4d9
...CONTENT_TRUNCATED...
34474191
L14: H -1.17913900 1.45606997 0.78652318
L15: H 1.20309089 1.30254602 1.00695070
L16: H 1.15382213 -1.32716154 -0.58236486
L17: H 2.60563792 -0.44907573 0.13657014

### E006 — Central carbon-carbon bond torsional coordinate
- [geometry] job=butadiene_initial butadiene_casscf_scan/butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=dfcf31202bee25a4105b3b99197b7a
...CONTENT_TRUNCATED...
1200
L14: H -0.61792300 0.75708900 -1.18186800
L15: H 0.61792200 -0.75708900 1.31286700
L16: H 1.86189500 0.67684300 -1.08443200
L17: H 2.72416700 -0.18167800 0.32770300
- [geometry] job=butadiene_pes_scan butadiene_casscf_scan/butadiene_pes_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_pes_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=371b2e162745624f891ee35fa111d
...CONTENT_TRUNCATED...
74191
L14: H -1.17913900 1.45606997 0.78652318
L15: H 1.20309089 1.30254602 1.00695070
L16: H 1.15382213 -1.32716154 -0.58236486
L17: H 2.60563792 -0.44907573 0.13657014

### E007 — Dihedral scan range and direction
- [geometry] job=butadiene_initial butadiene_casscf_scan/butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=dfcf31202bee25a4105b3b9919
...CONTENT_TRUNCATED...
L14: H -0.61792300 0.75708900 -1.18186800
L15: H 0.61792200 -0.75708900 1.31286700
L16: H 1.86189500 0.67684300 -1.08443200
L17: H 2.72416700 -0.18167800 0.32770300
- [geometry] job=butadiene_pes_scan butadiene_casscf_scan/butadiene_pes_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_pes_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=371b2e162745624f891ee35fa
...CONTENT_TRUNCATED...
1
L14: H -1.17913900 1.45606997 0.78652318
L15: H 1.20309089 1.30254602 1.00695070
L16: H 1.15382213 -1.32716154 -0.58236486
L17: H 2.60563792 -0.44907573 0.13657014

### E008 — PES representative geometry source provenance
- [geometry] job=butadiene_initial butadiene_casscf_scan/butadiene_initial.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_initial.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=dfcf31202bee25a4105
...CONTENT_TRUNCATED...
-0.61792300 0.75708900 -1.18186800
L15: H 0.61792200 -0.75708900 1.31286700
L16: H 1.86189500 0.67684300 -1.08443200
L17: H 2.72416700 -0.18167800 0.32770300
- [geometry] job=butadiene_pes_scan butadiene_casscf_scan/butadiene_pes_scan.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: butadiene_casscf_scan/butadiene_pes_scan.xyz
L3: atom_count=10; formula=C4H6; coordinate_sha256=371b2e162745624f89
...CONTENT_TRUNCATED...
H -1.17913900 1.45606997 0.78652318
L15: H 1.20309089 1.30254602 1.00695070
L16: H 1.15382213 -1.32716154 -0.58236486
L17: H 2.60563792 -0.44907573 0.13657014

### E009 — CASSCF cc-pVDZ torsional surface calculations
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
00000 | -154.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.
...CONTENT_TRUNCATED...
39 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#casscf_scan@L136593:98 ::
L92: RAW_L136677: 
L93: RAW_L136678: List of suggested additional citations. These are papers that are important in the 'surrounding' of 
L94: RAW_L136679: of this run, or papers that
...CONTENT_TRUNCATED...
teful for a citation.
L95: RAW_L136680: 
L96: RAW_L136681:   1. Neese,F.
L97: RAW_L136682:      The ORCA program system
L98: RAW_L136683:      WIRES Comput. Molec. Sci., 2012 2(1)73-78

### E010 — Four-electron four-orbital CASSCF active-space specification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L2
...CONTENT_TRUNCATED...
l_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#casscf_scan@L136593:98 ::
L92: RAW_L136677: 
L93: RAW_L136678: List of suggested additional citations. These are papers that are important in the 'surrounding' of 
L94: RAW_L136679: of this run, or pa
...CONTENT_TRUNCATED...
a citation.
L95: RAW_L136680: 
L96: RAW_L136681:   1. Neese,F.
L97: RAW_L136682:      The ORCA program system
L98: RAW_L136683:      WIRES Comput. Molec. Sci., 2012 2(1)73-78

### E011 — Singlet state and root continuity
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
-154.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26:
...CONTENT_TRUNCATED...
cupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#casscf_scan@L136593:98 ::
L92: RAW_L136677: 
L93: RAW_L136678: List of suggested additional citations. These are papers that are important in the 'surrounding' of 
L94: RAW_L136679: of this run, or pape
...CONTENT_TRUNCATED...
r a citation.
L95: RAW_L136680: 
L96: RAW_L136681:   1. Neese,F.
L97: RAW_L136682:      The ORCA program system
L98: RAW_L136683:      WIRES Comput. Molec. Sci., 2012 2(1)73-78

### E012 — Relaxed constrained torsional scan execution
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal m
...CONTENT_TRUNCATED...
4000 | 3.0577
L25: 10.00000000 | -154.9
...CONTENT_TRUNCATED...
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#natural_occupations@L135021:13 ::
L7: RAW_L135021:    N(occ)=  1.92939 1.88314 0.12205 0.06543
L8: RAW_L135022:    ||g|| =     1.755550e-04 Max(G)=   -6.917156e-05 Rot=16,0
L9: RAW_L135023: --------
...CONTENT_TRUNCATED...
: -154.984138814 Eh   -4217.3328 eV
L14: RAW_L135028: 
L15: RAW_L135029: ----------------
L16: RAW_L135030: ORBITAL ENERGIES
L17: RAW_L135031: ----------------

### E013 — s-cis and s-trans angular coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
54.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
...CONTENT_TRUNCATED...
l_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#casscf_scan@L136593:98 ::
L92: RAW_L136677: 
L93: RAW_L136678: List of suggested additional citations. These are papers that are important in the 'surrounding' of 
L94: RAW_L136679: of this run, or pa
...CONTENT_TRUNCATED...
a citation.
L95: RAW_L136680: 
L96: RAW_L136681:   1. Neese,F.
L97: RAW_L136682:      The ORCA program system
L98: RAW_L136683:      WIRES Comput. Molec. Sci., 2012 2(1)73-78

### E014 — Dihedral grid density and spacing
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7694000 | 3.0577
L25: 10.00000000 | -154.98424
...CONTENT_TRUNCATED...
natural_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#natural_occupations@L135021:13 ::
L7: RAW_L135021:    N(occ)=  1.92939 1.88314 0.12205 0.06543
L8: RAW_L135022:    ||g|| =     1.755550e-04 Max(G)=   -6.917156e-05 Rot=16,0
L9: RAW_L135023: -----------
...CONTENT_TRUNCATED...
y       : -154.984138814 Eh   -4217.3328 eV
L14: RAW_L135028: 
L15: RAW_L135029: ----------------
L16: RAW_L135030: ORBITAL ENERGIES
L17: RAW_L135031: ----------------

### E015 — Torsional constraint with coordinate relaxation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7694000 | 3.0577
L25: 10.00000000 | -154.9842447
...CONTENT_TRUNCATED...
7: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#casscf_scan@L136593:98 ::
L92: RAW_L136677: 
L93: RAW_L136678: List of suggested additional citations. These are papers that are important in the 'surrounding' of 
L94: RAW_L136679: of this run
...CONTENT_TRUNCATED...
ion.
L95: RAW_L136680: 
L96: RAW_L136681:   1. Neese,F.
L97: RAW_L136682:      The ORCA program system
L98: RAW_L136683:      WIRES Comput. Molec. Sci., 2012 2(1)73-78

### E016 — Angle-resolved relative electronic energy coverage
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
154.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26:
...CONTENT_TRUNCATED...
_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#casscf_scan@L136593:98 ::
L92: RAW_L136677: 
L93: RAW_L136678: List of suggested additional citations. These are papers that are important in the 'surrounding' of 
L94: RAW_L136679: of this run, or pap
...CONTENT_TRUNCATED...
a citation.
L95: RAW_L136680: 
L96: RAW_L136681:   1. Neese,F.
L97: RAW_L136682:      The ORCA program system
L98: RAW_L136683:      WIRES Comput. Molec. Sci., 2012 2(1)73-78

### E017 — Torsional scan-direction correction record provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1
...CONTENT_TRUNCATED...
4.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
...CONTENT_TRUNCATED...
ural_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#casscf_scan@L136593:98 ::
L92: RAW_L136677: 
L93: RAW_L136678: List of suggested additional citations. These are papers that are important in the 'surrounding' of 
L94: RAW_L136679: of this run, or p
...CONTENT_TRUNCATED...
citation.
L95: RAW_L136680: 
L96: RAW_L136681:   1. Neese,F.
L97: RAW_L136682:      The ORCA program system
L98: RAW_L136683:      WIRES Comput. Molec. Sci., 2012 2(1)73-78

### E018 — Stationary-point optimization and geometry labels
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:4 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
0 | 3.0577
L25: 10.00000000 |
...CONTENT_TRUNCATED...
2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#natural_occupations@L135021:3 ::
L1: Exact ORCA result section: natural_occupations
L2: Source: butadiene_casscf_scan/butadiene_pes_scan.out
L3: Job: butadiene_casscf_scan; record: common_0229c5
...CONTENT_TRUNCATED...
: -154.984138814 Eh   -4217.3328 eV
L14: RAW_L135028: 
L15: RAW_L135029: ----------------
L16: RAW_L135030: ORBITAL ENERGIES
L17: RAW_L135031: ----------------

### E019 — Active-space and electronic-state consistency along torsion
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-
...CONTENT_TRUNCATED...
7694000 | 3.0577
L25: 10.00000000 | -154.9842447
...CONTENT_TRUNCATED...
natural_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#natural_occupations@L135021:13 ::
L7: RAW_L135021:    N(occ)=  1.92939 1.88314 0.12205 0.06543
L8: RAW_L135022:    ||g|| =     1.755550e-04 Max(G)=   -6.917156e-05 Rot=16,0
L9: RAW_L135023: -----------
...CONTENT_TRUNCATED...
y       : -154.984138814 Eh   -4217.3328 eV
L14: RAW_L135028: 
L15: RAW_L135029: ----------------
L16: RAW_L135030: ORBITAL ENERGIES
L17: RAW_L135031: ----------------

### E020 — Rigid-scan fallback method status classification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 k
...CONTENT_TRUNCATED...
| 3.0577
L25: 10.00000000
...CONTENT_TRUNCATED...
.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [structured] job=butadiene_casscf_scan normal=True butadiene_casscf_scan/butadiene_pes_scan.out#natural_occupations@L135021:13 ::
L7: RAW_L135021:    N(occ)=  1.92939 1.88314 0.12205 0.06543
L8: RAW_L135022:    ||g|| =     1.755550e-04 Max(G)=   -6.917156e-05 Rot=16,0
L9: RAW_L135023: ---
...CONTENT_TRUNCATED...
: -154.984138814 Eh   -4217.3328 eV
L14: RAW_L135028: 
L15: RAW_L135029: ----------------
L16: RAW_L135030: ORBITAL ENERGIES
L17: RAW_L135031: ----------------

### E021 — Angle-energy potential surface data extraction
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh
...CONTENT_TRUNCATED...
98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55599 ::
L55594: Calculating the G,G- and P matrices     .... done
L55595: Transforming gradient to internals      .... done
L55596: Projecting the internal gradient        .... do
...CONTENT_TRUNCATED...
Initial RMS(Int)=    0.0010133891
L55613: Transforming coordinates:
L55614:  Iter   0:  RMS(Cart)=    0.0013022556 RMS(Int)=    2.1871382396
L55615: Imposing constraints:

### E022 — Relative-energy reference conventions and units
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; abs
...CONTENT_TRUNCATED...
| -154.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:53686 ::
L53681: Length of the computed step             ....  0.140867368
L53682: Warning: the length of the step is outside the trust region - taking restricted step instead
L53683: The
...CONTENT_TRUNCATED...
ergy change         ....    -0.000253894
L53701: Ratio of predicted to observed change   ....     1.167784250
L53702: New trust radius                        ....     0.150000000

### E023 — s-trans minimum region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolute
...CONTENT_TRUNCATED...
0000 | -154.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55609 ::
L55604: Forming the augmented Hessian           .... done
L55605: Diagonalizing the augmented Hessian     .... done
L55606: Last element of RFO vector              ....  0.999983056
L
...CONTENT_TRUNCATED...
change         ....    -0.000025417
L55623: Ratio of predicted to observed change   ....     1.089307829
L55624: New trust radius                        ....     0.337500000
L55625: 

### E024 — s-cis gauche minimum region identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; absolut
...CONTENT_TRUNCATED...
000 | -154.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55609 ::
L55604: Forming the augmented Hessian           .... done
L55605: Diagonalizing the augmented Hessian     .... done
L55606: Last element of RFO vector              ....  0.999983056
...CONTENT_TRUNCATED...
change         ....    -0.000025417
L55623: Ratio of predicted to observed change   ....     1.089307829
L55624: New trust radius                        ....     0.337500000
L55625: 

### E025 — Rotational maximum-energy region data identification
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1; a
...CONTENT_TRUNCATED...
-154.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55609 ::
L55604: Forming the augmented Hessian           .... done
L55605: Diagonalizing the augmented Hessian     .... done
L55606: Last element of RFO vector              ....  0.9999
...CONTENT_TRUNCATED...
....    -0.000025417
L55623: Ratio of predicted to observed change   ....     1.089307829
L55624: New trust radius                        ....     0.337500000
L55625: 

### E026 — s-cis nonplanar relaxation geometry evidence
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:6 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal
...CONTENT_TRUNCATED...
000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55613 ::
L55608:  -0.000001140  0.010436778  0.026395631  0.036977072  0.037788996
L55609: Length of the computed step             ....  0.005821477
L55610: The final lengt
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L55629:           ---------------------------------------------------------------------

### E027 — Rotational barrier energy difference calculation
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kca
...CONTENT_TRUNCATED...
0 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55599 ::
L55594: Calculating the G,G- and P matrices     .... done
L55595: Transforming gradient to internals      .... done
L55596: Projecting the internal gradient
...CONTENT_TRUNCATED...
MS(Int)=    0.0010133891
L55613: Transforming coordinates:
L55614:  Iter   0:  RMS(Cart)=    0.0013022556 RMS(Int)=    2.1871382396
L55615: Imposing constraints:

### E028 — Barrier direction and reference definition
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1
...CONTENT_TRUNCATED...
47694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55613 ::
L55608:  -0.000001140  0.010436778  0.026395631  0.036977072  0.037788996
L55609: Length of the computed step             ....  0.005821477
L55610: The final length of
...CONTENT_TRUNCATED...
Item                value                   Tolerance       Converged
L55629:           ---------------------------------------------------------------------

### E029 — PES curve and data provenance
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:7 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kcal mol-1 Eh-1;
...CONTENT_TRUNCATED...
154.98447694000 | 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55599 ::
L55594: Calculating the G,G- and P matrices     .... done
L55595: Transforming gradient to internals      .... done
L55596: Projecting the internal gradient        .... done
L
...CONTENT_TRUNCATED...
12:  Initial RMS(Int)=    0.0010133891
L55613: Transforming coordinates:
L55614:  Iter   0:  RMS(Cart)=    0.0013022556 RMS(Int)=    2.1871382396
L55615: Imposing constraints:

### E030 — Rigid-scan extrema and optimized structures
- [structured] job=all normal relaxed scans normal=True generated/CQE07_casscf_scan_tables_from_raw_ORCA_outputs#casscf_scan@L1:5 ::
L1: Exact machine extraction: CQE07 ORCA relaxed-scan Actual Energy surfaces
L2: Relative energies are recomputed within each raw scan block using 627.509474 kc
...CONTENT_TRUNCATED...
| 3.0577
L25: 10.00000000 | -154.98424471000 | 3.2034
L26: 0.00000000 | -154.98413881000 | 3.2699
L27: last_natural_occupations=1.92939 1.88314 0.12205 0.06543
- [derived] job= butadiene_casscf_scan/butadiene_pes_scan.out:55601 ::
L55596: Projecting the internal gradient        .... done
L55597: Number of atoms                         ....  10
L55598: Number of internal coordinates
...CONTENT_TRUNCATED...
0.0013022556 RMS(Int)=    2.1871382396
L55615: Imposing constraints:
L55616:  Iter   0:  RMS(Cart)=    0.0000000145 RMS(Int)=    0.0000000479
L55617: CONVERGED

## Agent-delivered final report excerpt
No assistant report text was found.
