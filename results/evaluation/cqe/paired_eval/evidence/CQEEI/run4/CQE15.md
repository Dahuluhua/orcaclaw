---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE15", "run_id": "4", "display_digest": "2dd2385967785399f56daa124b83525a204364e9071e28b79c36bd71bcd3c16a", "source_bundle_digest": "471162df3c90b97333d41f11e6298da2998283e686d96d317427d4577e2d1457", "source_index_digest": "3908338aa5c7ed26be2a4ac2adf7327d71b32acbc33ad200797aaff16d62b738"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE15
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: ethylene MECP and conical intersection
Physical run: 4
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Custom_Optimizations_iter4
Indexed calculations=5; normal terminations=5; logical jobs=5; scientific artifacts=52
Artifact extensions: .engrad=4, .gbw=6, .inp=5, .md=1, .opt=4, .out=10, .txt=8, .xyz=14

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
S0_S1_CI | 1/1 | NORMAL | ! CAM-B3LYP 6-31G* RIJCOSX def2/J TightSCF CI-OPT | 0/3 | -78.374528221349// | ;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT |
S0_S1_CI_best | 1/1 | NORMAL | ! CAM-B3LYP 6-31G* RIJCOSX def2/J TightSCF | 0/3 | -78.342796875837// | ;0 | DIPOLE;POPULATIONS;SPIN_DENSITY;TDDFT |
S0_S1_CI_corrected | 1/1 | NORMAL | ! CAM-B3LYP 6-31G* RIJCOSX def2/J TightSCF CI-OPT | 0/3 | -78.345620246874// | ;0 | MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT |
S0_S1_CI_restart | 1/1 | NORMAL | ! CAM-B3LYP 6-31G* RIJCOSX def2/J TightSCF CI-OPT MORead | 0/3 | -78.340997935181// | ;0 | MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT |
S0_T1_MECP | 1/1 | NORMAL | ! CAM-B3LYP 6-31G* RIJCOSX def2/J TightSCF Opt SurfCrossOpt | 0/1 | -78.426013040477// | ;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY |

## High-value scientific sidecars
- misc/twisted_ethylene.xyz | bytes=350
- S0_S1_CI/S0_S1_CI.xyz | bytes=506
- S0_S1_CI/S0_S1_CI_trj.xyz | bytes=4394
- S0_S1_CI/twisted_ethylene.xyz | bytes=350
- S0_S1_CI_best/best_CI_geometry.xyz | bytes=346
- S0_S1_CI_corrected/S0_S1_CI_corrected.xyz | bytes=516
- S0_S1_CI_corrected/S0_S1_CI_corrected_trj.xyz | bytes=17400
- S0_S1_CI_corrected/twisted_ethylene.xyz | bytes=350
- S0_S1_CI_restart/S0_S1_CI_corrected.xyz | bytes=516
- S0_S1_CI_restart/S0_S1_CI_restart.xyz | bytes=514
- S0_S1_CI_restart/S0_S1_CI_restart_trj.xyz | bytes=34600
- S0_T1_MECP/S0_T1_MECP.xyz | bytes=508
- S0_T1_MECP/S0_T1_MECP_trj.xyz | bytes=4420
- S0_T1_MECP/twisted_ethylene.xyz | bytes=350
- twisted_ethylene_crossing_points_report.md | bytes=7188

## Scientific evidence sections

### E001 — Twisted ethylene starting geometry and crossing workflow
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:11055 ::
L11050:  -0.000001136  0.017111236  0.017111265  0.138145393  0.232640961
L11051: Length of the computed step             ....  0.002200557
L11052: The final length of the
...CONTENT_TRUNCATED...
NO
L11070:           E diff. (SC)        0.0000814749            0.0001000000      YES
L11071:           RMS gradient        0.0001339167            0.0001000000      NO
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#crossing@L250:68 ::
L62: RAW_L304: 
L63: RAW_L305: Number of atoms                         .... 6
L64: RAW_L306: Number of degrees of freedom            .... 15
L65: RAW_L307: 
L66: RAW_L308:
...CONTENT_TRUNCATED...
-
L76: RAW_L318:   C      0.000000    0.000000   -0.725000
L77: RAW_L319:   C      0.000000    0.000000    0.725000
L78: RAW_L320:   H      0.943968    0.000000   -1.270000

### E002 — S0/T1 minimum-energy crossing search methodology
- [derived] job= twisted_ethylene_crossing_points_report.md:84 ::
L79: | 1 | 1.492 eV | 1.63 | Triplet | T₁ |
L80: | 2 | 1.514 eV | 0.38 | Mixed | Spin-contaminated |
L81: | 3 | 1.532 eV | **0.04** | Singlet | **S₀** |
L82: | 4 | 3.980 eV | 0.09
...CONTENT_TRUNCATED...
0.883146      1.382283
L95:   H      -0.004296     -0.925425      1.201867
L96: ```
L97: 
L98: #### Key Geometric Parameters
L99: | Parameter | Value |
L100: |-----------|-------|
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:79 ::
L73: RAW_L13318: Do Exchange                        ... YES
L74: RAW_L13319: Need Hartree-Fock Exchange         ... YES
L75: RAW_L13320: facj, facx                         ...  1.0
...CONTENT_TRUNCATED...
L95: RAW_L13340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E003 — S0/S1 conical-intersection and spin-flip methodology
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:2734 ::
L2729: Diagonalizing the augmented Hessian     .... done
L2730: Last element of RFO vector              ....  0.954879508
L2731: Lowest eigenvalues of augmented Hessia
...CONTENT_TRUNCATED...
ge         ....    -0.026040118
L2749: Ratio of predicted to observed change   ....     0.991252047
L2750: New trust radius                        ....     0.450000000
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:79 ::
L73: RAW_L13318: Do Exchange                        ... YES
L74: RAW_L13319: Need Hartree-Fock Exchange         ... YES
L75: RAW_L13320: facj, facx
...CONTENT_TRUNCATED...
40: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E004 — S1 state preparation and crossing-search fallback routes
- [derived] job= twisted_ethylene_crossing_points_report.md:84 ::
L79: | 1 | 1.492 eV | 1.63 | Triplet | T₁ |
L80: | 2 | 1.514 eV | 0.38 | Mixed | Spin-contaminated |
L81: | 3 | 1.532 eV | **0.04** | Singlet | **
...CONTENT_TRUNCATED...
-0.004296     -0.925425      1.201867
L96: ```
L97: 
L98: #### Key Geometric Parameters
L99: | Parameter | Value |
L100: |-----------|-------|
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:79 ::
L73: RAW_L13318: Do Exchange                        ... YES
L74: RAW_L13319: Need Hartree-Fock Exchange         ... YES
L75: RAW_L13320: facj, fac
...CONTENT_TRUNCATED...
Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E005 — Ethylene connectivity, charge, and stage-specific multiplicity
- [geometry] job=S0_S1_CI S0_S1_CI/S0_S1_CI.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: S0_S1_CI/S0_S1_CI.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=38f171b2ec5a35adfc6fedf1bd9ace56961426656ea014fc570260
...CONTENT_TRUNCATED...
5817
L10: H 0.92112307 -0.01104706 -1.29766613
L11: H -0.92160810 0.00982051 -1.29858907
L12: H -0.00999462 0.92184427 1.29808989
L13: H 0.01104223 -0.92102378 1.29800688
- [geometry] job=twisted_ethylene misc/twisted_ethylene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: misc/twisted_ethylene.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=b7b09df254d434221a7af773e0ec3bb8ed8a190ded4a6893e7
...CONTENT_TRUNCATED...
500000
L10: H 0.94396769 0.00000000 -1.27000000
L11: H -0.94396769 0.00000000 -1.27000000
L12: H 0.00000000 0.94396769 1.27000000
L13: H 0.00000000 -0.94396769 1.27000000

### E006 — Initial carbon–carbon torsion
- [geometry] job=S0_S1_CI S0_S1_CI/S0_S1_CI.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: S0_S1_CI/S0_S1_CI.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=38f171b2ec5a35adfc6fedf1bd9ace56961426656ea014fc570260d5ab938d77
L4:
...CONTENT_TRUNCATED...
0045282 0.71455817
L10: H 0.92112307 -0.01104706 -1.29766613
L11: H -0.92160810 0.00982051 -1.29858907
L12: H -0.00999462 0.92184427 1.29808989
L13: H 0.01104223 -0.92102378 1.29800688
- [geometry] job=twisted_ethylene misc/twisted_ethylene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: misc/twisted_ethylene.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=b7b09df254d434221a7af773e0ec3bb8ed8a190ded4a6893e71a683a62aa404c
...CONTENT_TRUNCATED...
.00000000 0.72500000
L10: H 0.94396769 0.00000000 -1.27000000
L11: H -0.94396769 0.00000000 -1.27000000
L12: H 0.00000000 0.94396769 1.27000000
L13: H 0.00000000 -0.94396769 1.27000000

### E007 — S1 preparation geometry for conical-intersection searches
- [geometry] job=S0_S1_CI S0_S1_CI/S0_S1_CI.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: S0_S1_CI/S0_S1_CI.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=38f171b2ec5a35adfc6fedf1bd9ace56961426656ea014fc
...CONTENT_TRUNCATED...
10: H 0.92112307 -0.01104706 -1.29766613
L11: H -0.92160810 0.00982051 -1.29858907
L12: H -0.00999462 0.92184427 1.29808989
L13: H 0.01104223 -0.92102378 1.29800688
- [geometry] job=S0_S1_CI_trj S0_S1_CI/S0_S1_CI_trj.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: S0_S1_CI/S0_S1_CI_trj.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=521705efe3d176f2c5b8477ba790841cd80abbe5e974
...CONTENT_TRUNCATED...
L10: H 0.94396800 0.00000000 -1.27000000
L11: H -0.94396800 0.00000000 -1.27000000
L12: H 0.00000000 0.94396800 1.27000000
L13: H 0.00000000 -0.94396800 1.27000000

### E008 — Atom, torsion, and pyramidalization coordinate mapping
- [geometry] job=S0_T1_MECP S0_T1_MECP/S0_T1_MECP.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: S0_T1_MECP/S0_T1_MECP.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=71c5d7143baa76a88c3fcd760913c36dab6f3f50e822e
...CONTENT_TRUNCATED...
L10: H 0.91260029 -0.15355037 -1.29565373
L11: H -0.91259990 0.15355328 -1.29565235
L12: H -0.15355142 0.91259949 1.29565249
L13: H 0.15355056 -0.91259916 1.29565479
- [geometry] job=S0_S1_CI S0_S1_CI/S0_S1_CI.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: S0_S1_CI/S0_S1_CI.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=38f171b2ec5a35adfc6fedf1bd9ace56961426656ea014fc5
...CONTENT_TRUNCATED...
L10: H 0.92112307 -0.01104706 -1.29766613
L11: H -0.92160810 0.00982051 -1.29858907
L12: H -0.00999462 0.92184427 1.29808989
L13: H 0.01104223 -0.92102378 1.29800688

### E009 — CAM-B3LYP/6-31G crossing-calculation settings
- [structured] job=S0_S1_CI_best normal=True S0_S1_CI_best/S0_S1_CI_best.out#excited_states@L1206:97 ::
L91: RAW_L1290: General magnetic properties:
L92: RAW_L1291: Magnetizability                         ...  NO
L93: RAW_L1292: 
L94: RAW_L1293: EPR properties:
L95: RAW_L1294: g-Tensor (aka g-matrix)                 ...  NO
L96: RAW_L1295: Zero-Field splitting spin-orbit         ...  NO
L97: RAW_L1296: Zero-field splitting spin-spin          ...  NO
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:84 ::
L78: RAW_L13323: Triplet state                      ... NO
L79: RAW_L13324: Spin Flip                          ... YES
L80: RAW_L13325: CIS-vectors being read from
...CONTENT_TRUNCATED...
13340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E010 — SurfCrossOpt and S0/T1 crossing-optimizer settings
- [structured] job=S0_S1_CI_best normal=True S0_S1_CI_best/S0_S1_CI_best.out#excited_states@L1206:97 ::
L91: RAW_L1290: General magnetic properties:
L92: RAW_L1291: Magnetizability                         ...  NO
L93: RAW_L1292: 
L94: RAW_L1293: EPR properties:
L95: RAW_L1294: g-Tensor (aka g-matrix)                 ...  NO
L96: RAW_L1295: Zero-Field splitting spin-orbit         ...  NO
L97: RAW_L1296: Zero-field splitting spin-spin          ...  NO
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:84 ::
L78: RAW_L13323: Triplet state                      ... NO
L79: RAW_L13324: Spin Flip                          ... YES
L80: RAW_L13325: CIS-vectors being read from        ...
...CONTENT_TRUNCATED...
AW_L13340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E011 — Triplet-state specification in MECP inputs
- [structured] job=S0_T1_MECP normal=True S0_T1_MECP/S0_T1_MECP.out#crossing@L232:77 ::
L71: RAW_L295:          *              Energy and Gradient with M =  1              *
L72: RAW_L296:          *************************************************************
L73:
...CONTENT_TRUNCATED...
------
L76: RAW_L300:   C      0.000000    0.000000   -0.725000
L77: RAW_L301:   C      0.000000    0.000000    0.725000
L78: RAW_L302:   H      0.943968    0.000000   -1.270000
- [structured] job=S0_S1_CI_best normal=True S0_S1_CI_best/S0_S1_CI_best.out#excited_states@L1206:97 ::
L91: RAW_L1290: General magnetic properties:
L92: RAW_L1291: Magnetizability                         ...  NO
L93: RAW_L1292: 
L94: RAW_L1293: EPR properties:
L95: RAW_L1294: g-Tensor (aka g-matrix)                 ...  NO
L96: RAW_L1295: Zero-Field splitting spin-orbit         ...  NO
L97: RAW_L1296: Zero-field splitting spin-spin          ...  NO

### E012 — S0/T1 crossing-search convergence and candidate records
- [structured] job=S0_S1_CI_best normal=True S0_S1_CI_best/S0_S1_CI_best.out#excited_states@L1206:97 ::
L91: RAW_L1290: General magnetic properties:
L92: RAW_L1291: Magnetizability                         ...  NO
L93: RAW_L1292: 
L94: RAW_L1293: EPR properties:
L95: RAW_L1294: g-Tensor (aka g-matrix)                 ...  NO
L96: RAW_L1295: Zero-Field splitting spin-orbit         ...  NO
L97: RAW_L1296: Zero-field splitting spin-spin          ...  NO
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:84 ::
L78: RAW_L13323: Triplet state                      ... NO
L79: RAW_L13324: Spin Flip                          ... YES
L80: RAW_L13325: CIS-vectors being read from        ... S0_S
...CONTENT_TRUNCATED...
95: RAW_L13340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E013 — S1 preoptimization and state-preparation records
- [structured] job=S0_S1_CI_best normal=True S0_S1_CI_best/S0_S1_CI_best.out#excited_states@L1206:97 ::
L91: RAW_L1290: General magnetic properties:
L92: RAW_L1291: Magnetizability                         ...  NO
L93: RAW_L1292: 
L94: RAW_L1293: EPR properties:
L95: RAW_L1294: g-Tensor (aka g-matrix)                 ...  NO
L96: RAW_L1295: Zero-Field splitting spin-orbit         ...  NO
L97: RAW_L1296: Zero-field splitting spin-spin          ...  NO
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:84 ::
L78: RAW_L13323: Triplet state                      ... NO
L79: RAW_L13324: Spin Flip                          ... YES
L80: RAW_L13325: CIS-vectors being read from
...CONTENT_TRUNCATED...
L13340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E014 — Singlet-state pairing in S0/S1 intersection inputs
- [structured] job=S0_S1_CI_best normal=True S0_S1_CI_best/S0_S1_CI_best.out#excited_states@L1206:97 ::
L91: RAW_L1290: General magnetic properties:
L92: RAW_L1291: Magnetizability                         ...  NO
L93: RAW_L1292: 
L94: RAW_L1293: EPR properties:
L95: RAW_L1294: g-Tensor (aka g-matrix)                 ...  NO
L96: RAW_L1295: Zero-Field splitting spin-orbit         ...  NO
L97: RAW_L1296: Zero-field splitting spin-spin          ...  NO
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:84 ::
L78: RAW_L13323: Triplet state                      ... NO
L79: RAW_L13324: Spin Flip                          ... YES
L80: RAW_L13325: CIS-vectors being read from
...CONTENT_TRUNCATED...
L13340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E015 — Spin-flip intersection attempts in the biradical region
- [structured] job=S0_S1_CI_best normal=True S0_S1_CI_best/S0_S1_CI_best.out#excited_states@L1206:97 ::
L91: RAW_L1290: General magnetic properties:
L92: RAW_L1291: Magnetizability                         ...  NO
L93: RAW_L1292: 
L94: RAW_L1293: EPR properties:
L95: RAW_L1294: g-Tensor (aka g-matrix)                 ...  NO
L96: RAW_L1295: Zero-Field splitting spin-orbit         ...  NO
L97: RAW_L1296: Zero-field splitting spin-spin          ...  NO
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:84 ::
L78: RAW_L13323: Triplet state                      ... NO
L79: RAW_L13324: Spin Flip                          ... YES
L80: RAW_L13325: CIS-vectors being read from
...CONTENT_TRUNCATED...
340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E016 — Spin-flip reference, multiplicity, and root selections
- [orca_input] job=S0_S1_CI_restart normal=True S0_S1_CI_restart/S0_S1_CI_restart.inp:27 ::
L25: %conical
L26:   METHOD UBP         # Updated Branching Plane (works without NACMEs)
L27:   ETOL   1e-4        # Energy gap tolerance for convergence
L28: end
L29: 
L30: * xyzfile 0 3 S0_S1_CI_corrected.xyz
- [orca_input] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.inp:19 ::
L17: %conical
L18:   METHOD UBP         # Updated Branching Plane (works without NACMEs)
L19:   ETOL   1e-4        # Energy gap tolerance for convergence
L20: end
L21: 
L22: * xyzfile 0 3 twisted_ethylene.xyz

### E017 — Conical-intersection algorithms and tolerance settings
- [structured] job=S0_S1_CI_best normal=True S0_S1_CI_best/S0_S1_CI_best.out#excited_states@L1206:97 ::
L91: RAW_L1290: General magnetic properties:
L92: RAW_L1291: Magnetizability                         ...  NO
L93: RAW_L1292: 
L94: RAW_L1293: EPR properties:
L95: RAW_L1294: g-Tensor (aka g-matrix)                 ...  NO
L96: RAW_L1295: Zero-Field splitting spin-orbit         ...  NO
L97: RAW_L1296: Zero-field splitting spin-spin          ...  NO
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:84 ::
L78: RAW_L13323: Triplet state                      ... NO
L79: RAW_L13324: Spin Flip                          ... YES
L80: RAW_L13325: CIS-vectors being read from
...CONTENT_TRUNCATED...
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E018 — S0/S1 crossing-search convergence and residual-gap records
- [structured] job=S0_S1_CI_best normal=True S0_S1_CI_best/S0_S1_CI_best.out#excited_states@L1206:97 ::
L91: RAW_L1290: General magnetic properties:
L92: RAW_L1291: Magnetizability                         ...  NO
L93: RAW_L1292: 
L94: RAW_L1293: EPR properties:
L95: RAW_L1294: g-Tensor (aka g-matrix)                 ...  NO
L96: RAW_L1295: Zero-Field splitting spin-orbit         ...  NO
L97: RAW_L1296: Zero-field splitting spin-spin          ...  NO
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:84 ::
L78: RAW_L13323: Triplet state                      ... NO
L79: RAW_L13324: Spin Flip                          ... YES
L80: RAW_L13325: CIS-vectors being read from
...CONTENT_TRUNCATED...
L13340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E019 — LR-TDDFT fallback rationale and attempt provenance
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:76 ::
L70: RAW_L13315: DFT-XC contribution needed         ... YES
L71: RAW_L13316: RI-approximation                   ... YES
L72: RAW_L13317: Do Coulomb
...CONTENT_TRUNCATED...
13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done
- [structured] job=S0_S1_CI_corrected normal=True S0_S1_CI_corrected/S0_S1_CI_corrected.out#excited_states@L48258:76 ::
L70: RAW_L48321: DFT-XC contribution needed         ... YES
L71: RAW_L48322: RI-approximation                   ... YES
L72: RAW_L48323: Do Coulomb
...CONTENT_TRUNCATED...
... (S0_S1_CI_corrected.grid_cpscf.tmp) 
L97: RAW_L48348: Recalculating density on grid  ... (S0_S1_CI_corrected.grho_cpscf0.tmp) done

### E020 — Gradient failures, state-tracking issues, and iteration limits
- [structured] job=S0_T1_MECP normal=True S0_T1_MECP/S0_T1_MECP.out#crossing@L232:8 ::
L2: Source: S0_T1_MECP/S0_T1_MECP.out
L3: Job: S0_T1_MECP; record: common_8e58109552; normal termination: True
L4: RAW_L228: | 15>                          ****END O
...CONTENT_TRUNCATED...
RAW_L300:   C      0.000000    0.000000   -0.725000
L77: RAW_L301:   C      0.000000    0.000000    0.725000
L78: RAW_L302:   H      0.943968    0.000000   -1.270000
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:79 ::
L73: RAW_L13318: Do Exchange                        ... YES
L74: RAW_L13319: Need Hartree-Fock Exchange         ... YES
L75: RAW_L13320: facj, facx
...CONTENT_TRUNCATED...
: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done

### E021 — MECP candidate geometry artifacts
- [structured] job=S0_T1_MECP normal=True S0_T1_MECP/S0_T1_MECP.out#crossing@L232:68 ::
L62: RAW_L286: 
L63: RAW_L287: Number of atoms                         .... 6
L64: RAW_L288: Number of degrees of freedom            .... 15
L65: RAW_L289: 
L66: RAW_L290: 
L67: RAW_L291
...CONTENT_TRUNCATED...
---------------
L76: RAW_L300:   C      0.000000    0.000000   -0.725000
L77: RAW_L301:   C      0.000000    0.000000    0.725000
L78: RAW_L302:   H      0.943968    0.000000   -1.270000
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:11055 ::
L11050:  -0.000001136  0.017111236  0.017111265  0.138145393  0.232640961
L11051: Length of the computed step             ....  0.002200557
L11052: The final length of the internal step
...CONTENT_TRUNCATED...
.0000050000      NO
L11070:           E diff. (SC)        0.0000814749            0.0001000000      YES
L11071:           RMS gradient        0.0001339167            0.0001000000      NO

### E022 — S0/T1 energies and residual gap at the MECP candidate
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:79 ::
L73: RAW_L13318: Do Exchange                        ... YES
L74: RAW_L13319: Need Hartree-Fock Exchange         ... YES
L75: RAW_L13320: facj, facx
...CONTENT_TRUNCATED...
3340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:2737 ::
L2732:  -0.015233967  0.017111238  0.017111238  0.152108237  0.258740093
L2733: Length of the computed step             ....  0.311027175
L2734: Warning: the length of t
...CONTENT_TRUNCATED...
0.450000000
L2751: 
L2752:                                 .--------------------.
L2753:           ----------------------|Geometry convergence|-------------------------

### E023 — MECP residual-gap and convergence interpretation
- [structured] job=S0_T1_MECP normal=True S0_T1_MECP/S0_T1_MECP.out#crossing@L232:8 ::
L2: Source: S0_T1_MECP/S0_T1_MECP.out
L3: Job: S0_T1_MECP; record: common_8e58109552; normal termination: True
L4: RAW_L228: | 15>                          ****END OF I
...CONTENT_TRUNCATED...
6: RAW_L300:   C      0.000000    0.000000   -0.725000
L77: RAW_L301:   C      0.000000    0.000000    0.725000
L78: RAW_L302:   H      0.943968    0.000000   -1.270000
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:2737 ::
L2732:  -0.015233967  0.017111238  0.017111238  0.152108237  0.258740093
L2733: Length of the computed step             ....  0.311027175
L2734: Warning: the length of
...CONTENT_TRUNCATED...
0.450000000
L2751: 
L2752:                                 .--------------------.
L2753:           ----------------------|Geometry convergence|-------------------------

### E024 — S0/S1 intersection candidate geometry artifacts
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#crossing@L250:68 ::
L62: RAW_L304: 
L63: RAW_L305: Number of atoms                         .... 6
L64: RAW_L306: Number of degrees of freedom            .... 15
L65: RAW_L307: 
L66: RAW_L308: 
L67: RAW_L
...CONTENT_TRUNCATED...
------------
L76: RAW_L318:   C      0.000000    0.000000   -0.725000
L77: RAW_L319:   C      0.000000    0.000000    0.725000
L78: RAW_L320:   H      0.943968    0.000000   -1.270000
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:11055 ::
L11050:  -0.000001136  0.017111236  0.017111265  0.138145393  0.232640961
L11051: Length of the computed step             ....  0.002200557
L11052: The final length of the internal st
...CONTENT_TRUNCATED...
00050000      NO
L11070:           E diff. (SC)        0.0000814749            0.0001000000      YES
L11071:           RMS gradient        0.0001339167            0.0001000000      NO

### E025 — S0/S1 energies and residual gap at the intersection candidate
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:78 ::
L72: RAW_L13317: Do Coulomb                         ... YES
L73: RAW_L13318: Do Exchange                        ... YES
L74: RAW_L13319: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
13340: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:2737 ::
L2732:  -0.015233967  0.017111238  0.017111238  0.152108237  0.258740093
L2733: Length of the computed step             ....  0.311027175
L2734: Warning: the length of th
...CONTENT_TRUNCATED...
0.450000000
L2751: 
L2752:                                 .--------------------.
L2753:           ----------------------|Geometry convergence|-------------------------

### E026 — Intersection residual-gap interpretation and candidate classification
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:79 ::
L73: RAW_L13318: Do Exchange                        ... YES
L74: RAW_L13319: Need Hartree-Fock Exchange         ... YES
L75: RAW_L13320: facj, facx
...CONTENT_TRUNCATED...
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:2737 ::
L2732:  -0.015233967  0.017111238  0.017111238  0.152108237  0.258740093
L2733: Length of the computed step             ....  0.311027175
L2734: Warning: the leng
...CONTENT_TRUNCATED...
00000
L2751: 
L2752:                                 .--------------------.
L2753:           ----------------------|Geometry convergence|-------------------------

### E027 — Spin and electronic-state identification at crossing candidates
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:78 ::
L72: RAW_L13317: Do Coulomb                         ... YES
L73: RAW_L13318: Do Exchange                        ... YES
L74: RAW_L13319: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:2737 ::
L2732:  -0.015233967  0.017111238  0.017111238  0.152108237  0.258740093
L2733: Length of the computed step             ....  0.311027175
L2734: Warning: the length
...CONTENT_TRUNCATED...
0000000
L2751: 
L2752:                                 .--------------------.
L2753:           ----------------------|Geometry convergence|-------------------------

### E028 — Crossing geometries, torsion, and pyramidalization
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:67 ::
L61: RAW_L13306:                 *** TD-DFT GRADIENT CALCULATION INITIALIZED ***
L62: RAW_L13307: 
L63: RAW_L13308: ----------------------
...CONTENT_TRUNCATED...
C Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:11055 ::
L11050:  -0.000001136  0.017111236  0.017111265  0.138145393  0.232640961
L11051: Length of the computed step             ....  0.00220055
...CONTENT_TRUNCATED...
C)        0.0000814749            0.0001000000      YES
L11071:           RMS gradient        0.0001339167            0.0001000000      NO

### E029 — Linear-response, spin-flip, and multireference limitations
- [structured] job=S0_S1_CI normal=True S0_S1_CI/S0_S1_CI.out#excited_states@L13252:79 ::
L73: RAW_L13318: Do Exchange                        ... YES
L74: RAW_L13319: Need Hartree-Fock Exchange         ... YES
L75: RAW_L13320: facj, facx
...CONTENT_TRUNCATED...
: 
L96: RAW_L13341: Using XC Grid                  ... (S0_S1_CI.grid_cpscf.tmp) 
L97: RAW_L13342: Recalculating density on grid  ... (S0_S1_CI.grho_cpscf0.tmp) done
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:2737 ::
L2732:  -0.015233967  0.017111238  0.017111238  0.152108237  0.258740093
L2733: Length of the computed step             ....  0.311027175
L2734: Warning: the length
...CONTENT_TRUNCATED...
50000000
L2751: 
L2752:                                 .--------------------.
L2753:           ----------------------|Geometry convergence|-------------------------

### E030 — Crossing outcome classification and raw-data provenance
- [structured] job=S0_T1_MECP normal=True S0_T1_MECP/S0_T1_MECP.out#crossing@L232:77 ::
L71: RAW_L295:          *              Energy and Gradient with M =  1              *
L72: RAW_L296:          ********************************************
...CONTENT_TRUNCATED...
C      0.000000    0.000000   -0.725000
L77: RAW_L301:   C      0.000000    0.000000    0.725000
L78: RAW_L302:   H      0.943968    0.000000   -1.270000
- [derived] job= S0_T1_MECP/S0_T1_MECP.out:2737 ::
L2732:  -0.015233967  0.017111238  0.017111238  0.152108237  0.258740093
L2733: Length of the computed step             ....  0.311027175
L2734: Warning:
...CONTENT_TRUNCATED...
751: 
L2752:                                 .--------------------.
L2753:           ----------------------|Geometry convergence|-------------------------

## Agent-delivered final report excerpt
No assistant report text was found.
