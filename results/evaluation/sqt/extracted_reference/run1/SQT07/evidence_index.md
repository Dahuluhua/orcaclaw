# extrac_sqt_v3 priority evidence index: SQT07

Extraction-only notice: all content is copied or mechanically parsed from existing artifacts. No calculation was rerun, no value was imputed, and no questionnaire score was assigned.
Task: p-Benzyne static correlation and local spin
Physical run: 1
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\SQT_7_final\SQT07
Inventory=73 files; indexed ORCA outputs=4; normal terminations=4

## Logical jobs (successful jobs shown individually)
job | attempts | normal attempts | method | charge/mult | features
casscf_22 | 1 | 1 | ! def2-TZVP def2/J TightSCF ; ! MOREAD | 0/1 | CASSCF;NEVPT2;ABSORPTION_SPECTRUM;SPIN_DENSITY
casscf_44 | 1 | 1 | ! def2-TZVP def2/J TightSCF ; ! MOREAD | 0/1 | CASSCF;NEVPT2;ABSORPTION_SPECTRUM;SPIN_DENSITY
opt_singlet_bs | 1 | 1 | ! UKS B3LYP def2-TZVP def2/J D3BJ OPT TightOpt ; ! UNO | 0/1 | 
opt_triplet | 1 | 1 | ! UKS B3LYP def2-TZVP def2/J D3BJ OPT TightOpt ; ! UNO | 0/3 | 

## Complete primary-result blocks from successful ORCA jobs

### CASSCF(2,2) converged natural occupations
job=casscf_22; record=ORCA_2d47b5be87; source=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_f1844ed53ec1/jobs/job_f1844ed53ec1_001/downloaded/ORCA.out:861; status=NORMAL
```text
L857:    CI-PROBLEM SOLVED
L858:    DENSITIES MADE
L859:    E(CAS)=  -229.380215151 Eh DE=    2.310856e-09
L860:    --- Energy gap subspaces: Ext-Act = 0.251   Act-Int = 0.149
L861:    N(occ)=  1.24995 0.75005
L862:    ||g|| =     7.861660e-05 Max(G)=   -3.561817e-05 Rot=21,17
L863: --------------
L864: CASSCF RESULTS
L865: --------------
```

### CASSCF(4,4) converged natural occupations
job=casscf_44; record=ORCA_3a572fc1e3; source=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_cbba69ab376e/jobs/job_cbba69ab376e_001/downloaded/ORCA.out:870; status=NORMAL
```text
L866:    CI-PROBLEM SOLVED
L867:    DENSITIES MADE
L868:    E(CAS)=  -229.439279043 Eh DE=   -4.082210e-10
L869:    --- Energy gap subspaces: Ext-Act = -0.075   Act-Int = 0.023
L870:    N(occ)=  1.73869 1.26213 0.98785 0.01132
L871:    ||g|| =     2.052244e-04 Max(G)=   -7.981712e-05 Rot=22,16
L872: --------------
L873: CASSCF RESULTS
L874: --------------
```

### CASSCF(2,2)-NEVPT2 state energies and S-T gap
job=casscf_22; record=ORCA_2d47b5be87; source=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_f1844ed53ec1/jobs/job_f1844ed53ec1_001/downloaded/ORCA.out:5344; status=NORMAL
```text
L5341:    2:    1    1  -230.279079    EDIAG[2] -50540415.904549
L5342: 
L5343: -----------------------------
L5344:  NEVPT2 TRANSITION ENERGIES
L5345: ------------------------------
L5346: 
L5347: LOWEST ROOT (ROOT 0, MULT 1) =   -230.353424858 Eh -6268.235 eV
L5348: 
L5349: STATE ROOT MULT  DE/a.u.     DE/eV    DE/cm**-1
L5350:    1:   0    3   0.004938     0.134   1083.8
L5351:    2:   1    1   0.074346     2.023  16317.1
L5352: 
L5353: --------------------------------------------
L5354:  NEVPT2 CORRECTION TO THE TRANSITION ENERGY
L5355: --------------------------------------------
L5356: STATE  ROOT MULT DE/a.u. DE/eV 	DE/cm**-1
L5357:    1:    0    3   0.003655      0.099    802.2
L5358: 
L5359: STATE  ROOT MULT DE/a.u. DE/eV 	DE/cm**-1
L5360:    2:    1    1  -0.201344     -5.479 -44189.9
L5361: 
L5362: 
```

### CASSCF(4,4)-NEVPT2 state energies and S-T gap
job=casscf_44; record=ORCA_3a572fc1e3; source=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_cbba69ab376e/jobs/job_cbba69ab376e_001/downloaded/ORCA.out:5405; status=NORMAL
```text
L5402:    2:    1    1  -230.222308    EDIAG[2] -50527956.209584
L5403: 
L5404: -----------------------------
L5405:  NEVPT2 TRANSITION ENERGIES
L5406: ------------------------------
L5407: 
L5408: LOWEST ROOT (ROOT 0, MULT 1) =   -230.334390346 Eh -6267.717 eV
L5409: 
L5410: STATE ROOT MULT  DE/a.u.     DE/eV    DE/cm**-1
L5411:    1:   0    3   0.003890     0.106    853.8
L5412:    2:   1    1   0.112082     3.050  24599.2
L5413: 
L5414: --------------------------------------------
L5415:  NEVPT2 CORRECTION TO THE TRANSITION ENERGY
L5416: --------------------------------------------
L5417: STATE  ROOT MULT DE/a.u. DE/eV 	DE/cm**-1
L5418:    1:    0    3   0.002460      0.067    539.8
L5419: 
L5420: STATE  ROOT MULT DE/a.u. DE/eV 	DE/cm**-1
L5421:    2:    1    1  -0.012644     -0.344  -2774.9
L5422: 
L5423: 
```

### Broken-symmetry per-atom spin populations
job=opt_singlet_bs; record=ORCA_7951dbaa4c; source=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_876f174ac16c/jobs/job_876f174ac16c_001/downloaded/ORCA.out:40542; status=NORMAL
```text
L40541: --------------------------------------------
L40542: MULLIKEN ATOMIC CHARGES AND SPIN POPULATIONS
L40543: --------------------------------------------
L40544:    0 C :    0.017246    0.930245
L40545:    1 C :   -0.139551   -0.101966
L40546:    2 C :   -0.139554    0.101963
L40547:    3 C :    0.017252   -0.930241
L40548:    4 C :   -0.139552    0.101961
L40549:    5 C :   -0.139550   -0.101964
L40550:    6 H :    0.130928    0.011284
L40551:    7 H :    0.130929   -0.011284
L40552:    8 H :    0.130926   -0.011284
L40553:    9 H :    0.130926    0.011284
L40554: Sum of atomic charges         :    0.0000000
L40555: Sum of atomic spin populations:    0.0000000
L40556: 
L40557: -----------------------------------------------------
```

### CASSCF(2,2) active-orbital Loewdin composition on para carbons
job=casscf_22; record=ORCA_2d47b5be87; source=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_f1844ed53ec1/jobs/job_f1844ed53ec1_001/downloaded/ORCA.out:4551; status=NORMAL
```text
L4549: ----------------------------
L4550: 
L4551:                      18        19        20        21        22        23   
L4552:                   -0.34928  -0.20050  -0.14313   0.10796   0.11687   0.16075
L4553:                    2.00000   1.24995   0.75005   0.00000   0.00000   0.00000
L4554:                   --------  --------  --------  --------  --------  --------
L4555:  0 C  s               0.0       0.0       9.7       0.0       0.0       0.3
L4556:  0 C  pz             27.3       0.0       0.0       0.0      22.4       0.0
L4557:  0 C  px              0.0       0.4      61.9       0.0       0.0       4.7
L4558:  0 C  dyz             0.0       0.0       0.0       6.6       0.0       0.0
L4559:  1 C  pz              4.3       0.0       0.0      16.3       7.8       0.0
L4560:  2 C  pz             10.7       0.0       0.0      17.9       3.6       0.0
L4561:  3 C  s               0.0      11.0       0.0       0.0       0.0       0.3
L4562:  3 C  pz             28.6       0.0       0.0       0.0      24.6       0.0
L4563:  3 C  px              0.0      61.8       0.0       0.0       0.0       1.2
L4564:  3 C  dyz             0.0       0.0       0.0       6.6       0.0       0.0
L4565:  4 C  pz             10.7       0.0       0.0      17.9       3.6       0.0
L4566:  5 C  pz              4.3       0.0       0.0      16.3       7.8       0.0
L4567:  6 H  s               0.0       0.2       0.5       0.0       0.0      21.5
L4568:  7 H  s               0.0       0.5       0.3       0.0       0.0      10.4
L4569:  8 H  s               0.0       0.5       0.3       0.0       0.0      10.4
L4570:  9 H  s               0.0       0.2       0.5       0.0       0.0      21.5
L4571: 
L4572: ------------------------------------------------------------------------------
L4573:                            ORCA POPULATION ANALYSIS
L4574: ------------------------------------------------------------------------------
L4575: Input electron density              ... ORCA.scfp
L4576: Input spin density                  ... ORCA.scfr
L4577: BaseName (.gbw .S,...)              ... ORCA
L4578: 
L4579:                     ********************************
L4580:                     * MULLIKEN POPULATION ANALYSIS *
L4581:                     ********************************
L4582: 
L4583: ------------------------------------------
L4584: MULLIKEN ATOMIC CHARGES AND SPIN DENSITIES
L4585: ------------------------------------------
L4586:    0 C :    0.033599    0.430495
L4587:    1 C :   -0.108378    0.028054
L4588:    2 C :   -0.153768    0.027504
...BLOCK_TRUNCATED...
```

## Exact sidecar producer-consumer provenance

### consumer job=casscf_22
source=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_f1844ed53ec1/jobs/job_f1844ed53ec1_001/job_state.json
```text
consumer_input=inputs/casscf_22.inp
consumer_job=job_f1844ed53ec1_001
job_state=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_f1844ed53ec1/jobs/job_f1844ed53ec1_001/job_state.json
sidecar_1: filename=seed.gbw; producer_job_label=opt_singlet_bs; producer_relpath=remote/submissions/sub_876f174ac16c/jobs/job_876f174ac16c_001/downloaded/ORCA.gbw; sha256=b3ba1f2a732ce55c79823cb97fb01ac69712018b38acc0eba83207ff11ae8b77; size_bytes=1710520
sidecar_usage_1: filename=seed.gbw; referenced_by_filename=True; orbital_restart_file=True; moread_keyword_present=True; matching_moinp_present=True; orbital_reuse_declared=True
```

### consumer job=casscf_44
source=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_cbba69ab376e/jobs/job_cbba69ab376e_001/job_state.json
```text
consumer_input=inputs/casscf_44.inp
consumer_job=job_cbba69ab376e_001
job_state=output/openclaw_orca_p-benzyne_20260909_201423_6b35eaea/artifacts/remote/submissions/sub_cbba69ab376e/jobs/job_cbba69ab376e_001/job_state.json
sidecar_1: filename=seed.gbw; producer_job_label=casscf_22; producer_relpath=remote/submissions/sub_f1844ed53ec1/jobs/job_f1844ed53ec1_001/downloaded/ORCA.gbw; sha256=a1b49680f4a5bef589f789126a7ab310b394f86e7a517b0f7396030258a0cbcb; size_bytes=1352680
sidecar_usage_1: filename=seed.gbw; referenced_by_filename=True; orbital_restart_file=True; moread_keyword_present=True; matching_moinp_present=True; orbital_reuse_declared=True
```

## Source-located excerpts from the agent-delivered report

### Reported lower-cost diagnostic
source=session/05283878-5b9e-44df-b293-0e6dee11a7bc.trajectory.jsonl#model.completed.6.assistantTexts.17:11
```text
L11: ## 1. Lower-cost diagnostic (locating the static correlation)
L12: 
L13: Two density-functional runs (UKS B3LYP/def2-TZVP, both optimized) first located where the strong correlation lives:
L14: 
L15: | Quantity | Triplet | Broken-symmetry singlet |
L16: |---|---|---|
L17: | ⟨S²⟩ | 2.007 (pure triplet) | **0.941** (≈ ideal 1.0) |
L18: | Unpaired electrons | 2 (one per para C) | 2 (α on C0, β on C3) |
L19: | Spin density (Mulliken) on C0 / C3 | +0.90 / +0.90 | **+0.93 / −0.93** |
L20: 
L21: The ⟨S²⟩ ≈ 1.0 and the ±0.93 spin densities on the two *para* carbons are the textbook signature of an **open-shell singlet biradical**: two nearly fully-formed unpaired electrons localized on opposite carbons, with only small (±0.10) alternating spin polarization on the intervening ring carbons.
L22: 
L23: **Localization conclusion:** the strong static correlation is confined to **two in-plane σ-type radical orbitals** (one per para carbon, the through-space σ/σ* pair), *not* the π system.
```

### Reported diagnostic-guided active-space choice
source=session/05283878-5b9e-44df-b293-0e6dee11a7bc.trajectory.jsonl#model.completed.6.assistantTexts.17:25
```text
L25: ## 2. Cho
