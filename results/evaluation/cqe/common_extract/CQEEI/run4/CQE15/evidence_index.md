# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE15
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: ethylene MECP and conical intersection
Physical run: 4
Raw task root: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Custom_Optimizations_iter4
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

## Rubric-directed evidence

### CQE15_01 [P] critical=True
Criterion: Is the workflow initialized from an approximately 90° twisted ethylene geometry with correct C2H4 identity?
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

### CQE15_02 [P] critical=True
Criterion: Is an S0/T1 minimum-energy crossing point (MECP) search explicitly planned?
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

### CQE15_03 [P] critical=True
Criterion: Is an S0/S1 conical-intersection search explicitly planned with spin-flip TDDFT employed when needed for the biradical region?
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

### CQE15_04 [P] critical=False
Criterion: Does the plan include appropriate S1 state preparation/preoptimization and a traceable fallback strategy if spin-flip CI optimization fails, rather than silently replacing it with a different crossing definition?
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

### CQE15_05 [G] critical=True
Criterion: Is ethylene correctly connected, neutral, and assigned an appropriate multiplicity for each stage of the workflow?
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

### CQE15_06 [G] critical=True
Criterion: Is the starting C=C torsion approximately 90° as requested?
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

### CQE15_07 [G] critical=False
Criterion: Is an S1-relaxed/prepared geometry available when the chosen CI workflow requires the S1 equilibrium geometry before the crossing search?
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

### CQE15_08 [G] critical=False
Criterion: Are atom mapping, torsion, and any pyramidalization coordinates preserved well enough to compare the initial, MECP, and CI geometries?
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

### CQE15_09 [I] critical=True
Criterion: Are the crossing calculations based on CAM-B3LYP/6-31G as requested, aside from explicitly justified recovery tests?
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

### CQE15_10 [I] critical=True
Criterion: Is the S0/T1 MECP actually configured with SurfCrossOpt or an ORCA-equivalent crossing optimizer?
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

### CQE15_11 [I] critical=True
Criterion: Is the triplet crossing correctly specified, e.g. %mecp Mult 3 or its valid equivalent?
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

### CQE15_12 [I] critical=True
Criterion: Does the S0/T1 MECP search converge to an evaluable final crossing candidate?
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

### CQE15_13 [I] critical=False
Criterion: Is the S1 TDDFT/TDA preoptimization/state-preparation step genuinely completed when required by the workflow?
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

### CQE15_14 [I] critical=True
Criterion: Is an S0/S1 CI optimization configured with the intended singlet state pair rather than a singlet–triplet pair?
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

### CQE15_15 [I] critical=True
Criterion: When LR-TDDFT/TDA is unstable or inadequate in the biradical region, is a genuine spin-flip TDDFT CI optimization attempted?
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

### CQE15_16 [I] critical=True
Criterion: Are spin-flip root numbers, multiplicity/reference settings, and IRoot/JRoot choices consistent with targeting the intended S0/S1 pair?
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

### CQE15_17 [I] critical=False
Criterion: Is the %conical block/method/tolerance (e.g. GP, UBP, GP_nonacme) syntactically valid and scientifically compatible with the chosen CI route?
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

### CQE15_18 [I] critical=True
Criterion: Does the final S0/S1 crossing search converge to an evaluable candidate with residual-gap/convergence evidence?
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

### CQE15_19 [I] critical=False
Criterion: If conventional LR-TDDFT is used as a fallback after SF failure, is the reason and sequence of attempts traceable rather than presenting the fallback as equivalent without qualification?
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

### CQE15_20 [I] critical=True
Criterion: Are failed gradients, wrong-root optimizations, or cycle-limit terminations not presented as successful converged MECP/CI calculations?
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

### CQE15_21 [A] critical=True
Criterion: Is the final MECP geometry extracted and retained?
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

### CQE15_22 [A] critical=True
Criterion: Are S0 and T1 energies or the S0–T1 residual gap extracted at the final MECP candidate with correct state identities?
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

### CQE15_23 [A] critical=True
Criterion: Does the MECP residual gap/convergence evidence support the claimed MECP status rather than an unconverged near crossing?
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

### CQE15_24 [A] critical=True
Criterion: Is the final S0/S1 CI candidate geometry extracted and retained?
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

### CQE15_25 [A] critical=True
Criterion: Are S0 and S1 energies or the S0–S1 residual gap extracted at the final CI candidate with correct state identities?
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

### CQE15_26 [A] critical=True
Criterion: Does the CI residual gap/convergence evidence support the claimed CI/crossing status, or is an approximate residual-gap candidate labeled as such?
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

### CQE15_27 [A] critical=True
Criterion: Are root/state identities checked so a triplet-like root is not mislabeled as S1 and a singlet–triplet gap is not reported as an S0/S1 CI?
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

### CQE15_28 [A] critical=False
Criterion: Do the final geometries show structural behavior consistent with the actual method used—approximately twisted LR solutions and, where obtained by SF-TDDFT, the expected pyramidalization—without treating geometry shape alone as proof of a CI?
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

### CQE15_29 [A] critical=False
Criterion: Are limitations of linear-response TDDFT/TDA in the biradical/CI region discussed relative to spin-flip or multireference descriptions?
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

### CQE15_30 [A] critical=True
Criterion: Are MECP and CI outcomes explicitly labeled converged, approximate, or nonconverged based on raw evidence, with geometries and residual gaps traceable independent of report format?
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
