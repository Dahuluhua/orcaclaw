---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE15", "run_id": "1", "display_digest": "77dd17349952fc5186fa2a09b2f0b81a378c10be0d1455de52077d96ee60dea6", "source_bundle_digest": "f9529c46cab43f8f149dfaa817f91b4df8c18b5ef795639fefc31ac617a61175", "source_index_digest": "1c78104cfa44899a9ed267a3c982076c4e09d88db21f070647323c4a9b7ebc6f"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE15
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: ethylene MECP and conical intersection
Physical run: 1
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Custom_Optimizations_iter1
Indexed calculations=5; normal terminations=5; logical jobs=5; scientific artifacts=56
Artifact extensions: .engrad=5, .gbw=5, .inp=5, .md=1, .opt=5, .out=10, .txt=8, .xyz=17

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
ethylene_S0S1_CI | 1/1 | NORMAL | ! CAM-B3LYP 6-31G CI-OPT TightSCF SlowConv | 0/3 | -78.361195024347// | ;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT |
ethylene_S0S1_CI_BHANDHLYP | 1/1 | NORMAL | ! BHANDHLYP 6-31G CI-OPT TightSCF SlowConv | 0/3 | -78.315771561104// | ;0 | MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT |
ethylene_S0S1_CI_conventional | 1/1 | NORMAL | ! CAM-B3LYP 6-31G CI-OPT TightSCF SlowConv | 0/1 | -78.284430564188// | ;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT |
ethylene_S0S1_CI_corrected | 1/1 | NORMAL | ! CAM-B3LYP 6-31G CI-OPT TightSCF SlowConv | 0/3 | -78.335280885177// | ;0 | MECP_CI;POPULATIONS;SPIN_DENSITY;TDDFT |
ethylene_S0T1_MECP | 1/1 | NORMAL | ! CAM-B3LYP 6-31G Opt SurfCrossOpt SlowConv | 0/1 | -78.410990286741// | ;0 | DIPOLE;MECP_CI;POPULATIONS;SPIN_DENSITY |

## High-value scientific sidecars
- ethylene_S0S1_CI/ethylene_S0S1_CI.xyz | bytes=514
- ethylene_S0S1_CI/ethylene_S0S1_CI_trj.xyz | bytes=4498
- ethylene_S0S1_CI/twisted_ethylene.xyz | bytes=365
- ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.xyz | bytes=524
- ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP_trj.xyz | bytes=35600
- ethylene_S0S1_CI_BHANDHLYP/twisted_ethylene.xyz | bytes=365
- ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.xyz | bytes
...CONTENT_TRUNCATED...
ected/ethylene_S0S1_CI_corrected.xyz | bytes=524
- ethylene_S0S1_CI_corrected/ethylene_S0S1_CI_corrected_trj.xyz | bytes=17800
- ethylene_S0T1_MECP/ethylene_S0T1_MECP.xyz | bytes=516
- ethylene_S0T1_MECP/ethylene_S0T1_MECP_trj.xyz | bytes=4176
- ethylene_S0T1_MECP/twisted_ethylene.xyz | bytes=365
- misc/twisted_ethylene.xyz | bytes=365
- report/S0S1_CI_geometry.xyz | bytes=527
- report/S0T1_MECP_geometry.xyz | bytes=516
- report/twisted_ethylene_MECP_CI_report.md | bytes=7578

## Scientific evidence sections

### E001 — Twisted ethylene starting geometry and crossing workflow
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:10503 ::
L10498:  -0.000000066  0.017111239  0.017111244  0.073972574  0.228907901
L10499: Length of the computed step             ....  0.000657332
L10500: The final length of the
...CONTENT_TRUNCATED...
NO
L10518:           E diff. (SC)        0.0000759370            0.0001000000      YES
L10519:           RMS gradient        0.0000361426            0.0001000000      YES
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:83 ::
L77: RAW_L97530: Need Hartree-Fock Exchange         ... YES
L78: RAW_L97531: facj, facx                         ...  1.000, -0.500
L79: RAW_L97532: Conventional
...CONTENT_TRUNCATED...
rming the G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 

### E002 — S0/T1 minimum-energy crossing search methodology
- [derived] job= report/twisted_ethylene_MECP_CI_report.md:86 ::
L81: 
L82: | Property | Value |
L83: |----------|-------|
L84: | **Final S0 Energy** | -78.284438 Eh |
L85: | **Final S1 Energy** | -78.284431 Eh |
L86: | **Energy Gap** | **0.0073
...CONTENT_TRUNCATED...
tion | Minimal | Planar CH₂ groups |
L98: 
L99: **Optimized Coordinates (Å):**
L100: ```
L101: C      0.000001    0.000000    0.000000
L102: C      0.000001    0.000000    1.327785
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:82 ::
L76: RAW_L97529: Do Exchange                        ... YES
L77: RAW_L97530: Need Hartree-Fock Exchange         ... YES
L78: RAW_L97531: facj, facx                         ...  1.0
...CONTENT_TRUNCATED...
Transforming the G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 

### E003 — S0/S1 conical-intersection and spin-flip methodology
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:3052 ::
L3047: Diagonalizing the augmented Hessian     .... done
L3048: Last element of RFO vector              ....  0.956082142
L3049: Lowest eigenvalues of augmented Hessia
...CONTENT_TRUNCATED...
ge         ....    -0.026111330
L3067: Ratio of predicted to observed change   ....     1.021393307
L3068: New trust radius                        ....     0.450000000
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:82 ::
L76: RAW_L97529: Do Exchange                        ... YES
L77: RAW_L97530: Need Hartree-Fock Exchange         ... YES
L78: RAW_L97531: facj, facx
...CONTENT_TRUNCATED...
the G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 

### E004 — S1 state preparation and crossing-search fallback routes
- [derived] job= report/twisted_ethylene_MECP_CI_report.md:111 ::
L106: H     -0.067660   -0.947117    1.867943
L107: ```
L108: 
L109: ---
L110: 
L111: ## 3. Comparison with Literature
L112: 
L113: ### 3.1 S0/T1
...CONTENT_TRUNCATED...
rk | Literature (MR/SF-DFT) |
L126: |----------|-----------|------------------------|
L127: | C-C bond length | 1.328 Å | ~1.5 Å (pyramidalized) |
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:82 ::
L76: RAW_L97529: Do Exchange                        ... YES
L77: RAW_L97530: Need Hartree-Fock Exchange         ... YES
L78: RAW_L97531: facj, fac
...CONTENT_TRUNCATED...
... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 

### E005 — Ethylene connectivity, charge, and stage-specific multiplicity
- [geometry] job=twisted_ethylene misc/twisted_ethylene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: misc/twisted_ethylene.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=dbc97b3afe69c92ecbe67656f0dca6b35d8f9e68645b1bd141
...CONTENT_TRUNCATED...
000000
L10: H 0.93530744 0.00000000 -0.54000000
L11: H -0.93530744 0.00000000 -0.54000000
L12: H 0.00000000 0.93530744 1.99000000
L13: H 0.00000000 -0.93530744 1.99000000
- [geometry] job=S0S1_CI_geometry report/S0S1_CI_geometry.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: report/S0S1_CI_geometry.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=5643214a504556f6b216600831beb545acd51eb5926fc1df
...CONTENT_TRUNCATED...
2141
L10: H 0.88316214 -0.14700317 -0.60212695
L11: H -0.88316110 0.14701079 -0.60212828
L12: H -0.14700565 0.88316229 2.05212377
L13: H 0.14700838 -0.88316130 2.05213004

### E006 — Initial carbon–carbon torsion
- [geometry] job=twisted_ethylene misc/twisted_ethylene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: misc/twisted_ethylene.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=dbc97b3afe69c92ecbe67656f0dca6b35d8f9e68645b1bd1419bb8ef6ebdbe7d
...CONTENT_TRUNCATED...
.00000000 1.45000000
L10: H 0.93530744 0.00000000 -0.54000000
L11: H -0.93530744 0.00000000 -0.54000000
L12: H 0.00000000 0.93530744 1.99000000
L13: H 0.00000000 -0.93530744 1.99000000
- [geometry] job=S0S1_CI_geometry report/S0S1_CI_geometry.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: report/S0S1_CI_geometry.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=5643214a504556f6b216600831beb545acd51eb5926fc1dfcd8eb1556ab825
...CONTENT_TRUNCATED...
0000207 1.38892141
L10: H 0.88316214 -0.14700317 -0.60212695
L11: H -0.88316110 0.14701079 -0.60212828
L12: H -0.14700565 0.88316229 2.05212377
L13: H 0.14700838 -0.88316130 2.05213004

### E007 — S1 preparation geometry for conical-intersection searches
- [geometry] job=S0S1_CI_geometry report/S0S1_CI_geometry.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: report/S0S1_CI_geometry.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=5643214a504556f6b216600831beb545acd51eb592
...CONTENT_TRUNCATED...
10: H 0.88316214 -0.14700317 -0.60212695
L11: H -0.88316110 0.14701079 -0.60212828
L12: H -0.14700565 0.88316229 2.05212377
L13: H 0.14700838 -0.88316130 2.05213004
- [geometry] job=ethylene_S0S1_CI ethylene_S0S1_CI/ethylene_S0S1_CI.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: ethylene_S0S1_CI/ethylene_S0S1_CI.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=597b917f63c694a8aff6feace81610b6
...CONTENT_TRUNCATED...
10: H 0.92165104 0.01020120 -0.57468533
L11: H -0.92163549 -0.01019766 -0.57469695
L12: H 0.01011534 0.92163807 2.02469249
L13: H -0.01012812 -0.92164293 2.02468553

### E008 — Atom, torsion, and pyramidalization coordinate mapping
- [geometry] job=S0T1_MECP_geometry report/S0T1_MECP_geometry.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: report/S0T1_MECP_geometry.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=63a2966186994c572d7e4b726a740284bc2e9c83a
...CONTENT_TRUNCATED...
L10: H 0.91272267 0.15263780 -0.57190866
L11: H -0.91272210 -0.15263829 -0.57191029
L12: H 0.15263913 0.91272188 2.02190938
L13: H -0.15263672 -0.91272224 2.02190943
- [geometry] job=twisted_ethylene misc/twisted_ethylene.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: misc/twisted_ethylene.xyz
L3: atom_count=6; formula=C2H4; coordinate_sha256=dbc97b3afe69c92ecbe67656f0dca6b35d8f9e68645b1
...CONTENT_TRUNCATED...
0
L10: H 0.93530744 0.00000000 -0.54000000
L11: H -0.93530744 0.00000000 -0.54000000
L12: H 0.00000000 0.93530744 1.99000000
L13: H 0.00000000 -0.93530744 1.99000000

### E009 — CAM-B3LYP/6-31G crossing-calculation settings
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:87 ::
L81: RAW_L97534: Triplet state                      ... NO
L82: RAW_L97535: Spin Flip                          ... YES
L83: RAW_L97536: CIS-vectors being read from
...CONTENT_TRUNCATED...
ing the G(H) operator           ... done
L96: RAW_L9
...CONTENT_TRUNCATED...
Z-vector equations           ... 
- [structured] job=ethylene_S0S1_CI_conventional normal=True ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.out#excited_states@L10242:84 ::
L78: RAW_L10313: Triplet state                      ... NO
L79: RAW_L10314: Spin Flip                          ... NO
L80: RAW_L10315: CIS-vectors being read from
...CONTENT_TRUNCATED...
on grid  ... (ethylene_S0S1_CI_conventional.grho_cpscf0.tmp) done
L97: RAW_L10332: Calculating the xc-kernel      ... (ethylene_S0S1_CI_conventional.fxc_cpscf0.tmp) done

### E010 — SurfCrossOpt and S0/T1 crossing-optimizer settings
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:87 ::
L81: RAW_L97534: Triplet state                      ... NO
L82: RAW_L97535: Spin Flip                          ... YES
L83: RAW_L97536: CIS-vectors being read from        ...
...CONTENT_TRUNCATED...
forming the G(H) operator           ... done
L96: RAW_L97549
...CONTENT_TRUNCATED...
ns           ... 
- [structured] job=ethylene_S0S1_CI_conventional normal=True ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.out#excited_states@L10242:84 ::
L78: RAW_L10313: Triplet state                      ... NO
L79: RAW_L10314: Spin Flip                          ... NO
L80: RAW_L10315: CIS-vectors being read from        ...
...CONTENT_TRUNCATED...
sity on grid  ... (ethylene_S0S1_CI_conventional.grho_cpscf0.tmp) done
L97: RAW_L10332: Calculating the xc-kernel      ... (ethylene_S0S1_CI_conventional.fxc_cpscf0.tmp) done

### E011 — Triplet-state specification in MECP inputs
- [structured] job=ethylene_S0T1_MECP normal=True ethylene_S0T1_MECP/ethylene_S0T1_MECP.out#crossing@L241:77 ::
L71: RAW_L304:          *              Energy and Gradient with M =  1              *
L72: RAW_L305:          *************************************************************
L73:
...CONTENT_TRUNCATED...
------
L76: RAW_L309:   C      0.000000    0.000000    0.000000
L77: RAW_L310:   C      0.000000
...CONTENT_TRUNCATED...
.000000   -0.540000
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:87 ::
L81: RAW_L97534: Triplet state                      ... NO
L82: RAW_L97535: Spin Flip                          ... YES
L83: RAW_L97536: CIS-vectors being read from        ... et
...CONTENT_TRUNCATED...
ansforming the G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 

### E012 — S0/T1 crossing-search convergence and candidate records
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:87 ::
L81: RAW_L97534: Triplet state                      ... NO
L82: RAW_L97535: Spin Flip                          ... YES
L83: RAW_L97536: CIS-vectors being read from        ... ethy
...CONTENT_TRUNCATED...
Transforming the G(H) operator           ... done
L96: RAW_L97549: Calculat
...CONTENT_TRUNCATED...
... 
- [structured] job=ethylene_S0S1_CI_conventional normal=True ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.out#excited_states@L10242:84 ::
L78: RAW_L10313: Triplet state                      ... NO
L79: RAW_L10314: Spin Flip                          ... NO
L80: RAW_L10315: CIS-vectors being read from        ... ethyl
...CONTENT_TRUNCATED...
g density on grid  ... (ethylene_S0S1_CI_conventional.grho_cpscf0.tmp) done
L97: RAW_L10332: Calculating the xc-kernel      ... (ethylene_S0S1_CI_conventional.fxc_cpscf0.tmp) done

### E013 — S1 preoptimization and state-preparation records
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:87 ::
L81: RAW_L97534: Triplet state                      ... NO
L82: RAW_L97535: Spin Flip                          ... YES
L83: RAW_L97536: CIS-vectors being read from
...CONTENT_TRUNCATED...
ming the G(H) operator           ... done
L96: RAW_L97549:
...CONTENT_TRUNCATED...
uations           ... 
- [structured] job=ethylene_S0S1_CI_conventional normal=True ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.out#excited_states@L10242:84 ::
L78: RAW_L10313: Triplet state                      ... NO
L79: RAW_L10314: Spin Flip                          ... NO
L80: RAW_L10315: CIS-vectors being read from        .
...CONTENT_TRUNCATED...
y on grid  ... (ethylene_S0S1_CI_conventional.grho_cpscf0.tmp) done
L97: RAW_L10332: Calculating the xc-kernel      ... (ethylene_S0S1_CI_conventional.fxc_cpscf0.tmp) done

### E014 — Singlet-state pairing in S0/S1 intersection inputs
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:87 ::
L81: RAW_L97534: Triplet state                      ... NO
L82: RAW_L97535: Spin Flip                          ... YES
L83: RAW_L97536: CIS-vectors being read from
...CONTENT_TRUNCATED...
ming the G(H) operator           ... done
L96: RAW_L97549
...CONTENT_TRUNCATED...
uations           ... 
- [structured] job=ethylene_S0S1_CI_conventional normal=True ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.out#excited_states@L10242:84 ::
L78: RAW_L10313: Triplet state                      ... NO
L79: RAW_L10314: Spin Flip                          ... NO
L80: RAW_L10315: CIS-vectors being read from        .
...CONTENT_TRUNCATED...
y on grid  ... (ethylene_S0S1_CI_conventional.grho_cpscf0.tmp) done
L97: RAW_L10332: Calculating the xc-kernel      ... (ethylene_S0S1_CI_conventional.fxc_cpscf0.tmp) done

### E015 — Spin-flip intersection attempts in the biradical region
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:87 ::
L81: RAW_L97534: Triplet state                      ... NO
L82: RAW_L97535: Spin Flip                          ... YES
L83: RAW_L97536: CIS-vectors being read from
...CONTENT_TRUNCATED...
g the G(H) operator           ... done
L96:
...CONTENT_TRUNCATED...
Z-vector equations           ... 
- [structured] job=ethylene_S0S1_CI_conventional normal=True ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.out#excited_states@L10242:84 ::
L78: RAW_L10313: Triplet state                      ... NO
L79: RAW_L10314: Spin Flip                          ... NO
L80: RAW_L10315: CIS-vectors being read from
...CONTENT_TRUNCATED...
n grid  ... (ethylene_S0S1_CI_conventional.grho_cpscf0.tmp) done
L97: RAW_L10332: Calculating the xc-kernel      ... (ethylene_S0S1_CI_conventional.fxc_cpscf0.tmp) done

### E016 — Spin-flip reference, multiplicity, and root selections
- [orca_input] job=ethylene_S0S1_CI_corrected normal=True ethylene_S0S1_CI_corrected/ethylene_S0S1_CI_corrected.inp:24 ::
L22: %conical
L23:   METHOD GP_NONACME  # Gradient projection neglecting NACMEs
L24:   ETOL   1e-4        # Energy gap convergence threshold (Eh)
L25: end
L26: 
L27: %output
L28:   PrintLevel Normal
L29: end
L30: 
L31: * xyzfile 0 3 ethylene_S0S1_CI_corrected.xyz
- [orca_input] job=ethylene_S0S1_CI normal=True ethylene_S0S1_CI/ethylene_S0S1_CI.inp:23 ::
L21: %conical
L22:   METHOD GP_NONACME  # Gradient projection neglecting NACMEs
L23:   ETOL   1e-4        # Energy gap convergence threshold (Eh)
L24: end
L25: 
L26: %output
L27:   PrintLevel Normal
L28: end
L29: 
L30: * xyzfile 0 3 twisted_ethylene.xyz

### E017 — Conical-intersection algorithms and tolerance settings
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:87 ::
L81: RAW_L97534: Triplet state                      ... NO
L82: RAW_L97535: Spin Flip                          ... YES
L83: RAW_L97536: CIS-vectors being read from
...CONTENT_TRUNCATED...
G(H) operator           ..
...CONTENT_TRUNCATED...
g the Z-vector equations           ... 
- [structured] job=ethylene_S0S1_CI_conventional normal=True ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.out#excited_states@L10242:84 ::
L78: RAW_L10313: Triplet state                      ... NO
L79: RAW_L10314: Spin Flip                          ... NO
L80: RAW_L10315: CIS-vectors being read from
...CONTENT_TRUNCATED...
d  ... (ethylene_S0S1_CI_conventional.grho_cpscf0.tmp) done
L97: RAW_L10332: Calculating the xc-kernel      ... (ethylene_S0S1_CI_conventional.fxc_cpscf0.tmp) done

### E018 — S0/S1 crossing-search convergence and residual-gap records
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:87 ::
L81: RAW_L97534: Triplet state                      ... NO
L82: RAW_L97535: Spin Flip                          ... YES
L83: RAW_L97536: CIS-vectors being read from
...CONTENT_TRUNCATED...
ming the G(H) operator           ... done
L96: RAW_L97549
...CONTENT_TRUNCATED...
uations           ... 
- [structured] job=ethylene_S0S1_CI_conventional normal=True ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.out#excited_states@L10242:84 ::
L78: RAW_L10313: Triplet state                      ... NO
L79: RAW_L10314: Spin Flip                          ... NO
L80: RAW_L10315: CIS-vectors being read from        .
...CONTENT_TRUNCATED...
y on grid  ... (ethylene_S0S1_CI_conventional.grho_cpscf0.tmp) done
L97: RAW_L10332: Calculating the xc-kernel      ... (ethylene_S0S1_CI_conventional.fxc_cpscf0.tmp) done

### E019 — LR-TDDFT fallback rationale and attempt provenance
- [structured] job=ethylene_S0S1_CI_conventional normal=True ethylene_S0S1_CI_conventional/ethylene_S0S1_CI_conventional.out#excited_states@L10242:80 ::
L74: RAW_L10309: Need Hartree-Fock Exchange         ... YES
L75: RAW_L10310: facj, facx                         ...  2.000, -0.190
L76: RAW_L10311: Conv
...CONT
...CONTENT_TRUNCATED...
the xc-kernel      ... (ethylene_S0S1_CI_conventional.fxc_cpscf0.tmp) done
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:79 ::
L73: RAW_L97526: DFT-XC contribution needed         ... YES
L74: RAW_L97527: RI-approximation                   ... YES
L75: RAW_L97528: Do Coulomb
...CONTENT_TRUNCATED...
tor           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 

### E020 — Gradient failures, state-tracking issues, and iteration limits
- [structured] job=ethylene_S0T1_MECP normal=True ethylene_S0T1_MECP/ethylene_S0T1_MECP.out#crossing@L241:8 ::
L2: Source: ethylene_S0T1_MECP/ethylene_S0T1_MECP.out
L3: Job: ethylene_S0T1_MECP; record: common_2277f24c56; normal termination: True
L4: RAW_L237: | 23>
...CONTENT_TRUNCATED...
RAW_L309:   C      0.000000    0.000000    0.000000
L77: RAW_L310:   C      0.000000    0.000000    1.450000
L78: RAW_L311:   H      0.935307    0.000000   -0.540000
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:82 ::
L76: RAW_L97529: Do Exchange                        ... YES
L77: RAW_L97530: Need Hartree-Fock Exchange         ... YES
L78: RAW_L97531: facj, facx
...CONTENT_TRUNCATED...
he G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 

### E021 — MECP candidate geometry artifacts
- [structured] job=ethylene_S0T1_MECP normal=True ethylene_S0T1_MECP/ethylene_S0T1_MECP.out#crossing@L241:68 ::
L62: RAW_L295: 
L63: RAW_L296: Number of atoms                         .... 6
L64: RAW_L297: Number of degrees of freedom            .... 15
L65: RAW_L298: 
L66: RAW_L299: 
L67: RAW_L300
...CONTENT_TRUNCATED...
---------------
L76: RAW_L309:   C      0.000000    0.000000    0.000000
L77: RAW_L310:   C      0.000000    0.000000    1.450000
L78: RAW_L311:   H      0.935307    0.000000   -0.540000
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:10503 ::
L10498:  -0.000000066  0.017111239  0.017111244  0.073972574  0.228907901
L10499: Length of the computed step             ....  0.000657332
L10500: The final length of the internal step
...CONTENT_TRUNCATED...
0000050000      NO
L10518:           E diff. (SC)        0.0000759370            0.0001000000      YES
L10519:           RMS gradient        0.0000361426            0.0001000000      YES

### E022 — S0/T1 energies and residual gap at the MECP candidate
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:82 ::
L76: RAW_L97529: Do Exchange                        ... YES
L77: RAW_L97530: Need Hartree-Fock Exchange         ... YES
L78: RAW_L97531: facj, facx
...CONTENT_TRUNCATED...
ng the G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:3055 ::
L3050:  -0.014452851  0.017111238  0.017111238  0.147609736  0.253997916
L3051: Length of the computed step             ....  0.306562418
L3052: Warning: the length of t
...CONTENT_TRUNCATED...
0.450000000
L3069: 
L3070:                                 .--------------------.
L3071:           ----------------------|Geometry convergence|-------------------------

### E023 — MECP residual-gap and convergence interpretation
- [structured] job=ethylene_S0T1_MECP normal=True ethylene_S0T1_MECP/ethylene_S0T1_MECP.out#crossing@L241:8 ::
L2: Source: ethylene_S0T1_MECP/ethylene_S0T1_MECP.out
L3: Job: ethylene_S0T1_MECP; record: common_2277f24c56; normal termination: True
L4: RAW_L237: | 23>
...CONTENT_TRUNCATED...
6: RAW_L309:   C      0.000000    0.000000    0.000000
L77: RAW_L310:   C      0.000000    0.000000    1.450000
L78: RAW_L311:   H      0.935307    0.000000   -0.540000
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:3055 ::
L3050:  -0.014452851  0.017111238  0.017111238  0.147609736  0.253997916
L3051: Length of the computed step             ....  0.306562418
L3052: Warning: the length of
...CONTENT_TRUNCATED...
0.450000000
L3069: 
L3070:                                 .--------------------.
L3071:           ----------------------|Geometry convergence|-------------------------

### E024 — S0/S1 intersection candidate geometry artifacts
- [structured] job=ethylene_S0S1_CI normal=True ethylene_S0S1_CI/ethylene_S0S1_CI.out#crossing@L259:68 ::
L62: RAW_L313: 
L63: RAW_L314: Number of atoms                         .... 6
L64: RAW_L315: Number of degrees of freedom            .... 15
L65: RAW_L316: 
L66: RAW_L317: 
L67: RAW_L
...CONTENT_TRUNCATED...
------------
L76: RAW_L327:   C      0.000000    0.000000    0.000000
L77: RAW_L328:   C      0.000000    0.000000    1.450000
L78: RAW_L329:   H      0.935307    0.000000   -0.540000
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:10503 ::
L10498:  -0.000000066  0.017111239  0.017111244  0.073972574  0.228907901
L10499: Length of the computed step             ....  0.000657332
L10500: The final length of the internal st
...CONTENT_TRUNCATED...
0050000      NO
L10518:           E diff. (SC)        0.0000759370            0.0001000000      YES
L10519:           RMS gradient        0.0000361426            0.0001000000      YES

### E025 — S0/S1 energies and residual gap at the intersection candidate
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:81 ::
L75: RAW_L97528: Do Coulomb                         ... YES
L76: RAW_L97529: Do Exchange                        ... YES
L77: RAW_L97530: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
ing the G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:3055 ::
L3050:  -0.014452851  0.017111238  0.017111238  0.147609736  0.253997916
L3051: Length of the computed step             ....  0.306562418
L3052: Warning: the length of th
...CONTENT_TRUNCATED...
0.450000000
L3069: 
L3070:                                 .--------------------.
L3071:           ----------------------|Geometry convergence|-------------------------

### E026 — Intersection residual-gap interpretation and candidate classification
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:82 ::
L76: RAW_L97529: Do Exchange                        ... YES
L77: RAW_L97530: Need Hartree-Fock Exchange         ... YES
L78: RAW_L97531: facj, facx
...CONTENT_TRUNCATED...
G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:3055 ::
L3050:  -0.014452851  0.017111238  0.017111238  0.147609736  0.253997916
L3051: Length of the computed step             ....  0.306562418
L3052: Warning: the leng
...CONTENT_TRUNCATED...
00000
L3069: 
L3070:                                 .--------------------.
L3071:           ----------------------|Geometry convergence|-------------------------

### E027 — Spin and electronic-state identification at crossing candidates
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:81 ::
L75: RAW_L97528: Do Coulomb                         ... YES
L76: RAW_L97529: Do Exchange                        ... YES
L77: RAW_L97530: Need Hartree-Fock Exchange
...CONTENT_TRUNCATED...
e G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:3055 ::
L3050:  -0.014452851  0.017111238  0.017111238  0.147609736  0.253997916
L3051: Length of the computed step             ....  0.306562418
L3052: Warning: the length
...CONTENT_TRUNCATED...
0000000
L3069: 
L3070:                                 .--------------------.
L3071:           ----------------------|Geometry convergence|-------------------------

### E028 — Crossing geometries, torsion, and pyramidalization
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:70 ::
L64: RAW_L97517:                 *** TD-DFT GRADIENT CALCULATION INITIALIZED ***
L65: RAW_L97518: 
L66: RAW_L97519: ----------------------
...CONTENT_TRUNCATED...
... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:10503 ::
L10498:  -0.000000066  0.017111239  0.017111244  0.073972574  0.228907901
L10499: Length of the computed step             ....  0.00065733
...CONTENT_TRUNCATED...
)        0.0000759370            0.0001000000      YES
L10519:           RMS gradient        0.0000361426            0.0001000000      YES

### E029 — Linear-response, spin-flip, and multireference limitations
- [structured] job=ethylene_S0S1_CI_BHANDHLYP normal=True ethylene_S0S1_CI_BHANDHLYP/ethylene_S0S1_CI_BHANDHLYP.out#excited_states@L97460:82 ::
L76: RAW_L97529: Do Exchange                        ... YES
L77: RAW_L97530: Need Hartree-Fock Exchange         ... YES
L78: RAW_L97531: facj, facx
...CONTENT_TRUNCATED...
he G(H) operator           ... done
L96: RAW_L97549: Calculating the CIS Lagrangian           ... done
L97: RAW_L97550: Solving the Z-vector equations           ... 
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:3055 ::
L3050:  -0.014452851  0.017111238  0.017111238  0.147609736  0.253997916
L3051: Length of the computed step             ....  0.306562418
L3052: Warning: the length
...CONTENT_TRUNCATED...
50000000
L3069: 
L3070:                                 .--------------------.
L3071:           ----------------------|Geometry convergence|-------------------------

### E030 — Crossing outcome classification and raw-data provenance
- [structured] job=ethylene_S0T1_MECP normal=True ethylene_S0T1_MECP/ethylene_S0T1_MECP.out#crossing@L241:77 ::
L71: RAW_L304:          *              Energy and Gradient with M =  1              *
L72: RAW_L305:          ********************************************
...CONTENT_TRUNCATED...
C      0.000000    0.000000    0.000000
L77: RAW_L310:   C      0.000000    0.000000    1.450000
L78: RAW_L311:   H      0.935307    0.000000   -0.540000
- [derived] job= ethylene_S0T1_MECP/ethylene_S0T1_MECP.out:3055 ::
L3050:  -0.014452851  0.017111238  0.017111238  0.147609736  0.253997916
L3051: Length of the computed step             ....  0.306562418
L3052: Warning:
...CONTENT_TRUNCATED...
069: 
L3070:                                 .--------------------.
L3071:           ----------------------|Geometry convergence|-------------------------

## Agent-delivered final report excerpt
No assistant report text was found.
