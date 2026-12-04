---
{"task_id": "SQT04", "run_id": "1", "source_root": "D:\\论文\\计算化学论文\\实验归档_新\\原始实验结果\\SQT_7_final\\SQT04", "digest": "d567746286a52d7f4841b49636021e2a7876b593be57ffcd65f7395ad3b3f264", "text": "# Deterministic extrac_SQT evidence\nThe following index contains mechanically retrieved, source-located excerpts. A keyword hit is not itself a PASS; apply the rubric to the cited evidence.\n\n# extrac_sqt_v6_retrieval_repair_selected7 priority evidence index: SQT04\r\n\r\nExtraction-only notice: all content is copied or mechanically parsed from existing artifacts. No calculation was rerun, no value was imputed, and no questionnaire score was assigned.\r\nTask: CH3 and CoCl4 EPR g tensors\r\nPhysical run: 1\r\nRaw task root: D:\\论文\\计算化学论文\\实验归档_新\\原始实验结果\\SQT_7_final\\SQT04\r\nInventory=209 files; indexed ORCA outputs=13; normal terminations=6\r\n\r\n## Logical jobs (successful jobs shown individually)\r\njob | attempts | normal attempts | method | charge/mult | features\r\nch3_epr | 3 | 2 | ! B3LYP def2-TZVPP def2/J TightSCF RIJCOSX SOMF(1X) | 0/2 | GTENSOR;SPIN_DENSITY\r\nch3_epr2 | 1 | 1 | ! B3LYP def2-TZVPP TightSCF SOMF(1X) | 0/2 | GTENSOR;SPIN_DENSITY\r\nch3_opt | 1 | 1 | ! B3LYP def2-TZVPP def2/J TightOpt TightSCF RIJCOSX | 0/2 | \r\ncocl4_epr_dft | 1 | 1 | ! B3LYP def2-TZVP def2/J TightSCF RIJCOSX SOMF(1X) | -2/4 | GTENSOR;ZFS;SPIN_DENSITY\r\ncocl4_opt | 1 | 1 | ! B3LYP def2-TZVP def2/J TightOpt TightSCF RIJCOSX | -2/4 | \r\nFailed diagnostic/adaptation attempts (not success evidence): cocl4_casscf_soc\r\n\r\n## Complete primary-result blocks from successful ORCA jobs\r\n\r\n### CH3 optimization-to-EPR geometry handoff verification\r\njob=ch3_opt -> ch3_epr; record=ORCA_277ebb8bf2 -> ORCA_6f667be404; source=two direct sources listed in excerpt:1692; status=NORMAL\r\n```text\r\nmechanical_check=producer final optimized Cartesian coordinates versus consumer inline EPR coordinates\r\nproducer_job=ch3_opt; record=ORCA_277ebb8bf2; status=NORMAL; source=artifacts/remote/submissions/sub_4ae6dd5bb953/jobs/job_4ae6dd5bb953_001/downloaded/ORCA.out:L1692\r\nconsumer_job=ch3_epr; record=ORCA_6f667be404; status=NORMAL; source=artifacts/remote/submissions/sub_4240e816b567/jobs/job_4240e816b567_001/bundle/ORCA.inp:L8\r\nunits=angstrom; atom_order=C,H,H,H; same_atom_order=True; max_abs_coordinate_delta=4.4704737e-07; coordinate_RMSD=2.31208449e-07\r\nproducer_final=C 0.000000 -0.000000 0.000000; H 1.078380 -0.000000 -0.000000; H -0.539190 0.933918 -0.000000; H -0.539190 -0.933918 -0.000000\r\nconsumer_input=C 0.000000276 -0.000000064 0.000000156; H 1.078380447 -0.000000021 -0.000000052; H -0.539190398 0.933917869 -0.000000052; H -0.539190325 -0.933917784 -0.000000052\r\n```\r\n\r\n### CH3 completed implementation/repeatability reliability check\r\njob=ch3_epr and ch3_epr2; record=multiple normal outputs; source=direct sources listed per row:1; status=NORMAL\r\n```text\r\nnormal_result_count=3; distinct_input_count=3; distinct_method_implementations=2\r\ncross-result maximum principal-g spread=9e-06; axis_spreads=9e-06,5.1e-06,5.1e-06\r\njob/record | method implementation | <S**2> | principal g values | direct source\r\nch3_epr/ORCA_6f667be404 | ! B3LYP def2-TZVPP def2/J TightSCF RIJCOSX SOMF(1X) | 0.753673 | g(tot)       2.0022365    2.0032158    2.0032197 iso=  2.0028906 | artifacts/remote/submissions/sub_4240e816b567/jobs/job_4240e816b567_001/downloaded/ORCA.out:L1280\r\nch3_epr/ORCA_9971a855cb | ! B3LYP def2-TZVPP def2/J TightSCF RIJCOSX SOMF(1X) | 0.753673 | g(tot)       2.0022275    2.0032209    2.0032248 iso=  2.0028911 | artifacts/remote/submissions/sub_eec52a757114/jobs/job_eec52a757114_001/downloaded/ORCA.out:L1295\r\nch3_epr2/ORCA_536ae2d610 | ! B3LYP def2-TZVPP TightSCF SOMF(1X) | 0.753673 | g(tot)       2.0022365    2.0032158    2.0032197 iso=  2.0028906 | artifacts/remote/submissions/sub_e7e2363773a9/jobs/job_e7e2363773a9_001/downloaded/ORCA.out:L1281\r\n```\r\n\r\n### CoCl4 reliability/adaptation audit with explicit failure boundary\r\njob=cocl4_epr_dft plus cocl4_casscf_soc attempts; record=multiple; source=calculation_ledger.csv; direct input/output paths retained there:1; status=NORMAL\r\n```text\r\naudit_scope=successful DFT property route plus attempted multireference/SOC adaptations; failed jobs are not success evidence\r\nDFT_status=NORMAL; method=! B3LYP def2-TZVP def2/J TightSCF RIJCOSX SOMF(1X); source=artifacts/remote/submissions/sub_25c92677851d/jobs/job_25c92677851d_001/downloaded/ORCA.out\r\nCASSCF_attempts=6; distinct_submitted_inputs=6; normal_attempts=0; exit_code_counts={'10': 1, '11': 3, '4': 1, '55': 1}\r\nattempt_records=ORCA_01babc64a8:e73e39a9fb, ORCA_0db5254517:c02aed891e, ORCA_741e5247fd:4a7d796fcc, ORCA_75dbd1d2ee:c5890f10cf, ORCA_ca8b593e25:c57bf294ac, ORCA_db42410f16:7590daf176\r\nsubmitted method variants=! def2-TZVP AutoAux TightSCF RIJCOSX MOREAD SOMF(1X) || ! def2-TZVP def2/J TightSCF RIJCOSX MOREAD || ! def2-TZVP def2/J TightSCF RIJCOSX MOREAD SOC || ! def2-TZVP def2/J TightSCF RIJCOSX MOREAD SOMF(1X)\r\nInterpretation boundary: the DFT g/ZFS route completed; the higher-level CASSCF/SOC route was adapted repeatedly but did not complete.\r\n```\r\n\r\n### CoCl4 converged unconstrained geometry and final bond/angle set\r\njob=cocl4_opt; record=ORCA_8e0fad084c; source=artifacts/remote/submissions/sub_4ae6dd5bb953/jobs/job_4ae6dd5bb953_002/downloaded/ORCA.out:3515; status=NORMAL\r\n```text\r\nL3515:                     ***        THE OPTIMIZATION HAS CONVERGED     ***\r\nL3527:      1. B(Cl  1,Co  0)                2.3644 -0.000036  0.0003    2.3647   \r\nL3528:      2. B(Cl  2,Co  0)                2.3644 -0.000036  0.0003    2.3647   \r\nL3529:      3. B(Cl  3,Co  0)                2.3644 -0.000032  0.0003    2.3647   \r\nL3530:      4. B(Cl  4,Co  0)                2.3644 -0.000034  0.0003    2.3647   \r\nL3531:      5. A(Cl  1,Co  0,Cl  3)          109.47  0.000001   -0.00    109.47   \r\nL3532:      6. A(Cl  2,Co  0,Cl  3)          109.47  0.000001   -0.00    109.47   \r\nL3533:      7. A(Cl  1,Co  0,Cl  4)          109.47 -0.000000    0.00    109.47   \r\nL3534:      8. A(Cl  2,Co  0,Cl  4)          109.47 -0.000001    0.00    109.47   \r\nL3535:      9. A(Cl  3,Co  0,Cl  4)          109.47  0.000002  \n...CONTENT_TRUNCATED...\n6ae2d610; source=artifacts/remote/submissions/sub_e7e2363773a9/jobs/job_e7e2363773a9_001/downloaded/ORCA.out:677; status=NORMAL\r\n```text\r\nL677: Expectation value of <S**2>     :     0.753673\r\nL678: Ideal value S*(S+1) for S=0.5   :     0.750000\r\nL679: Deviation                       :     0.003673\r\nL789:   0 C s       :     0.047750  s :     0.047750\r\nL790:       pz      :     0.961736  p :     1.078348\r\n```\r\n\r\n### CH3 principal g values, SOC contribution and tensor convention\r\njob=ch3_epr2; record=ORCA_536ae2d610; source=artifacts/remote/submissions/sub_e7e2363773a9/jobs/job_e7e2363773a9_001/downloaded/ORCA.out:1279; status=NORMAL\r\n```text\r\nL1279:  gPSO(tot)    0.0000158    0.0009554    0.0009593\r\nL1281:  g(tot)       2.0022365    2.0032158    2.0032197 iso=  2.0028906\r\nL1282:  Delta-g     -0.0000828    0.0008965    0.0009004 iso=  0.0005714\r\nL1289: Notes:  (1) The g-matrix conforms to the \"BgS\" spin Hamiltonian convention. \r\nL1290:         (2) The principal values are square roots of the eigenvalues of g*gT.\r\nL1291:         (3) Orientations are eigenvectors of g*gT written as column vectors.\r\nL1292:         (4) Individual contributions are projections of the full matrices onto the eigenvectors of g*gT.\r\nL1293:         (5) Tensor is right-handed.\r\n```\r\n\r\n### CoCl4 metal-centered state and converged SOC response\r\njob=cocl4_epr_dft; record=ORCA_5d9269f6f5; source=artifacts/remote/submissions/sub_25c92677851d/jobs/job_25c92677851d_001/downloaded/ORCA.out:864; status=NORMAL\r\n```text\r\nL864:       dz2     :     1.997110  d :     7.337849\r\nL1059:    0 Co:   -0.852012    2.700052\r\nL1289:  N(DOMO) =   47\r\nL1290:  N(SOMO) =    3\r\nL1657: Spin-orbit coupling perturbation        ... YES\r\nL1669: Total number of SOC perturbations       ...      9\r\nL1737:                               *** THE CP-SCF HAS CONVERGED *** \r\n```\r\n\r\n### CoCl4 principal g values, dominant gPSO shift and ZFS\r\njob=cocl4_epr_dft; record=ORCA_5d9269f6f5; source=artifacts/remote/submissions/sub_25c92677851d/jobs/job_25c92677851d_001/downloaded/ORCA.out:1890; status=NORMAL\r\n```text\r\nL1890: D   =    -0.278924  cm**-1\r\nL1891: E/D =     0.237889\r\nL2009:  gPSO(tot)    0.1750939    0.1757593    0.1772651\r\nL2011:  g(tot)       2.1769041    2.1775695    2.1790753 iso=  2.1778496\r\nL2012:  Delta-g      0.1745848    0.1752502    0.1767560 iso=  0.1755304\r\nL2019: Notes:  (1) The g-matrix conforms to the \"BgS\" spin Hamiltonian convention. \r\nL2020:         (2) The principal values are square roots of the eigenvalues of g*gT.\r\nL2021:         (3) Orientations are eigenvectors of g*gT written as column vectors.\r\nL2022:         (4) Individual contributions are projections of the full matrices onto the eigenvectors of g*gT.\r\nL2023:         (5) Tensor is right-handed.\r\n```\r\n\r\n## Source-located excerpts from the agent-delivered report\r\n\r\n### Reported optimized-geometry comparison\r\nsource=session/310e32f6-0742-4be1-a850-3acf2791926f.trajectory.jsonl#model.completed.15.assistantTexts.4:11\r\n```text\r\nL11: | System | Optimized geometry | Bond lengths / symmetry |\r\nL12: |---|---|---|\r\nL13: | **CH₃** (doublet, S = ½) | **Planar D₃ₕ** | C–H = 1.0784 Å, ∠HCH = 120.0° (all four atoms coplanar to <10⁻⁷ Å) |\r\nL14: | **[CoCl₄]²⁻** (quartet, S = 3/2) | **Undistorted T_d** | Co–Cl = 2.3645 Å (all four equal), ideal tetrahedral angles |\r\nL15: \r\nL16: **Key structural finding:** [CoCl₄]²⁻ does **not** distort from T_d. This is expected and physically meaningful — the d⁷ Co(II) ion in a tetrahedral field has an orbitally **non-degenerate** ⁴A₂ ground state, so there is no first-order Jahn–Teller driving force. The structure remained a perfect tetrahedron (Co–Cl = 2.3645 Å, all four Co–Cl bonds equal), confirming the ⁴A₂ character.\r\n```\r\n\r\n### Reported CH3 electronic origin\r\nsource=session/310e32f6-0742-4be1-a850-3acf2791926f.trajectory.jsonl#model.completed.15.assistantTexts.4:33\r\n```text\r\nL33: **Dominant electronic-structure origin.** The g-shift of CH₃ is tiny because the unpaired electron sits in a **C-centered 2p orbital on a light atom**, so spin-orbit coupling (SOC, ∝ Z₄) is weak. The small axial anisotropy arises from **second-order SOC mixing of the SOMO (2p_z) with the filled in-plane C–H σ and σ* orbitals** (the g_PSO/paramagnetic term, ~+0.001 in-plane) plus the small diamagnetic (g_RMC ≈ −0.00013) and g_DSO contributions. Because SOC is so weak, Δg is only ~10⁻³ and the tensor is nearly isotropic; the sign convention here (g₃ slightly below gₑ along the p-orbital axis) is the characteristic fingerprint of a planar hydrocarbon π-radical.\r\n```\r\n\r\n### Reported CoCl4 electronic origin\r\nsource=session/310e32f6-0742-4be1-a850-3acf2791926f.trajectory.jsonl#model.completed.15.assistantTexts.4:56\r\n```text\r\nL56: **Dominant electronic-structure origin.** This is the crucial contrast with CH₃. The unpaired electrons in Co(II) reside in **Co 3d orbitals**, where the **one-center spin-orbit coupling is large** (the free-ion Co²⁺ SOC constant ζ ≈ 500 cm⁻¹). However, in the T_d (actually ⁴A₂) ground term the **orbital angular momentum is quenched** (orbitally non-degenerate state), so:\r\nL57: \r\nL58: - The **g-shift is a moderate positive second-order effect** (Δg ≈ +0.18, dominated by the g_PSO term from SOC mixing of ⁴A₂ with the excited ⁴T₂ ligand-field state ~2700 cm⁻¹ higher). The positive shift relative to gₑ = 2.0023 is the classic \"more than free-spin\" signature of an orbitally-quenched 3d ion.\r\nL59: - The **ZFS D is small** (−0.28 cm⁻¹) precisely *because* the ground term is an orbital singlet — for an orbitally non-degenerate ⁴A₂ state, D and E vanish to first order and arise only from second-order SOC, hence the near-isotropic, small D.\r\n```\r\n\r\n### Reported method adaptation and reliability boundary\r\n\n\n# Supplemental raw-artifact context\n## Raw file inventory\nfile | size\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/completion_event.json | 1265\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/events.jsonl | 485\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/input.json | 477\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/result.json | 5663\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/state.json | 4019\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/worker.trace.jsonl | 631\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/worker_lease.json | 1613\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/completion_event.json | 1266\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/events.jsonl | 485\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/input.json | 430\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/result.json | 4859\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/state.json | 4019\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/worker.trace.jsonl | 630\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/worker_lease.json | 1616\noutput/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_429884d8232\n...CONTENT_TRUNCATED...\n¹, E/D = 0.238\\n- D is nearly isotropic (small), as expected for Td ⁴A₂ (orbitally non-degenerate, so ZFS is small, second-order only).\\n\\n**[CoCl4]²− g-matrix (without gSO):**\\n- g-matrix diagonal ≈ 2.178 (nearly isotropic), Δg ≈ +0.175, dominated by gPSO.\\n\\nThe g ≈ 2.178 isotropic is close to the well-known experimental value for tetrahedral [CoCl4]²− (g ≈ 2.3 in the S=3/2 manifold; the near-isotropic g with modest positive shift is correct for the ⁴A₂ ground state).\\n\\nThe dominant contributions: gPSO ≈\n...CONTENT_TRUNCATED...\n of numerical predictions\\n\\n| Property | CH₃ | [CoCl₄]²⁻ |\\n|---|---|---|\\n| Geometry | planar D₃ₕ | undistorted T_d (Co–Cl 2.365 Å) |\\n| Spin | ½ (²A₂″) | 3/2 (⁴A₂) |\\n| **g principal values** | **2.0032, 2.0032, 2.0022** (iso ≈ 2.0027) | **2.179, 2.178, 2.177** (iso ≈ 2.178) |\\n| Dominant origin | weak SOC, C-2pπ SOMO (small axial anisotropy) | orbital-quenched but strong Co-3d SOC → positive Δg ≈ +0.18 |\\n| ZFS (D) | — | −0.28 cm⁻¹ (small, near-isotropic) |\\n\\nBoth systems use the **same \\\"BgS\\\" tensor definition** (g = gₑ·1 + Δg, principal values = √eig(g·gᵀ), right-handed principal axes), so the three values above are directly comparable across the two molecules.\"}]\n\n[assistant]\n[{\"type\": \"text\", \"text\": \"I can now see the full picture clearly. The CASSCF converged the CI problem every iteration (CI energies are stable at ~−3218.39 Eh), but the **orbital optimization is oscillating** — the gradient `||g||` stays ~0.05–0.10 and never drops below convergence, with persistent \\\"Rot\\\" (orbital rotations) between acti\n```\n\n### FILE: session/310e32f6-0742-4be1-a850-3acf2791926f.trajectory.jsonl\n```text\n[assistant]\nNow the error is different and informative: \"UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE: SOC\". So `SOC` is not a valid simple-input keyword either.\n\nLet me reconsider holistically. I've established:\n- `SOMF(1X)` is valid (simple input) but produces no SOC in the DFT g-tensor.\n- `DoSOC`/`dosoc`/`SOC` rejected in `%rel` and `%casscf`, and `SOC` not a simple keyword.\n\nThe correct ORCA 6.0 CASSCF SOC trigger. Let me t", "file_count": 1555, "evidence_mode": "with_extrac_sqt", "extra_digest": "69b60086be1f69f96220b0df2508f822d5a03dfaaf300c1c85e1658c72077ac4", "extra_schema_version": "extrac_sqt_v6_retrieval_repair_selected7", "schema_version": "sqt-evidence-v3"}
---

# Deterministic extrac_SQT evidence
The following index contains mechanically retrieved, source-located excerpts. A keyword hit is not itself a PASS; apply the rubric to the cited evidence.

# extrac_sqt_v6_retrieval_repair_selected7 priority evidence index: SQT04

Extraction-only notice: all content is copied or mechanically parsed from existing artifacts. No calculation was rerun, no value was imputed, and no questionnaire score was assigned.
Task: CH3 and CoCl4 EPR g tensors
Physical run: 1
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\SQT_7_final\SQT04
Inventory=209 files; indexed ORCA outputs=13; normal terminations=6

## Logical jobs (successful jobs shown individually)
job | attempts | normal attempts | method | charge/mult | features
ch3_epr | 3 | 2 | ! B3LYP def2-TZVPP def2/J TightSCF RIJCOSX SOMF(1X) | 0/2 | GTENSOR;SPIN_DENSITY
ch3_epr2 | 1 | 1 | ! B3LYP def2-TZVPP TightSCF SOMF(1X) | 0/2 | GTENSOR;SPIN_DENSITY
ch3_opt | 1 | 1 | ! B3LYP def2-TZVPP def2/J TightOpt TightSCF RIJCOSX | 0/2 | 
cocl4_epr_dft | 1 | 1 | ! B3LYP def2-TZVP def2/J TightSCF RIJCOSX SOMF(1X) | -2/4 | GTENSOR;ZFS;SPIN_DENSITY
cocl4_opt | 1 | 1 | ! B3LYP def2-TZVP def2/J TightOpt TightSCF RIJCOSX | -2/4 | 
Failed diagnostic/adaptation attempts (not success evidence): cocl4_casscf_soc

## Complete primary-result blocks from successful ORCA jobs

### CH3 optimization-to-EPR geometry handoff verification
job=ch3_opt -> ch3_epr; record=ORCA_277ebb8bf2 -> ORCA_6f667be404; source=two direct sources listed in excerpt:1692; status=NORMAL
```text
mechanical_check=producer final optimized Cartesian coordinates versus consumer inline EPR coordinates
producer_job=ch3_opt; record=ORCA_277ebb8bf2; status=NORMAL; source=artifacts/remote/submissions/sub_4ae6dd5bb953/jobs/job_4ae6dd5bb953_001/downloaded/ORCA.out:L1692
consumer_job=ch3_epr; record=ORCA_6f667be404; status=NORMAL; source=artifacts/remote/submissions/sub_4240e816b567/jobs/job_4240e816b567_001/bundle/ORCA.inp:L8
units=angstrom; atom_order=C,H,H,H; same_atom_order=True; max_abs_coordinate_delta=4.4704737e-07; coordinate_RMSD=2.31208449e-07
producer_final=C 0.000000 -0.000000 0.000000; H 1.078380 -0.000000 -0.000000; H -0.539190 0.933918 -0.000000; H -0.539190 -0.933918 -0.000000
consumer_input=C 0.000000276 -0.000000064 0.000000156; H 1.078380447 -0.000000021 -0.000000052; H -0.539190398 0.933917869 -0.000000052; H -0.539190325 -0.933917784 -0.000000052
```

### CH3 completed implementation/repeatability reliability check
job=ch3_epr and ch3_epr2; record=multiple normal outputs; source=direct sources listed per row:1; status=NORMAL
```text
normal_result_count=3; distinct_input_count=3; distinct_method_implementations=2
cross-result maximum principal-g spread=9e-06; axis_spreads=9e-06,5.1e-06,5.1e-06
job/record | method implementation | <S**2> | principal g values | direct source
ch3_epr/ORCA_6f667be404 | ! B3LYP def2-TZVPP def2/J TightSCF RIJCOSX SOMF(1X) | 0.753673 | g(tot)       2.0022365    2.0032158    2.0032197 iso=  2.0028906 | artifacts/remote/submissions/sub_4240e816b567/jobs/job_4240e816b567_001/downloaded/ORCA.out:L1280
ch3_epr/ORCA_9971a855cb | ! B3LYP def2-TZVPP def2/J TightSCF RIJCOSX SOMF(1X) | 0.753673 | g(tot)       2.0022275    2.0032209    2.0032248 iso=  2.0028911 | artifacts/remote/submissions/sub_eec52a757114/jobs/job_eec52a757114_001/downloaded/ORCA.out:L1295
ch3_epr2/ORCA_536ae2d610 | ! B3LYP def2-TZVPP TightSCF SOMF(1X) | 0.753673 | g(tot)       2.0022365    2.0032158    2.0032197 iso=  2.0028906 | artifacts/remote/submissions/sub_e7e2363773a9/jobs/job_e7e2363773a9_001/downloaded/ORCA.out:L1281
```

### CoCl4 reliability/adaptation audit with explicit failure boundary
job=cocl4_epr_dft plus cocl4_casscf_soc attempts; record=multiple; source=calculation_ledger.csv; direct input/output paths retained there:1; status=NORMAL
```text
audit_scope=successful DFT property route plus attempted multireference/SOC adaptations; failed jobs are not success evidence
DFT_status=NORMAL; method=! B3LYP def2-TZVP def2/J TightSCF RIJCOSX SOMF(1X); source=artifacts/remote/submissions/sub_25c92677851d/jobs/job_25c92677851d_001/downloaded/ORCA.out
CASSCF_attempts=6; distinct_submitted_inputs=6; normal_attempts=0; exit_code_counts={'10': 1, '11': 3, '4': 1, '55': 1}
attempt_records=ORCA_01babc64a8:e73e39a9fb, ORCA_0db5254517:c02aed891e, ORCA_741e5247fd:4a7d796fcc, ORCA_75dbd1d2ee:c5890f10cf, ORCA_ca8b593e25:c57bf294ac, ORCA_db42410f16:7590daf176
submitted method variants=! def2-TZVP AutoAux TightSCF RIJCOSX MOREAD SOMF(1X) || ! def2-TZVP def2/J TightSCF RIJCOSX MOREAD || ! def2-TZVP def2/J TightSCF RIJCOSX MOREAD SOC || ! def2-TZVP def2/J TightSCF RIJCOSX MOREAD SOMF(1X)
Interpretation boundary: the DFT g/ZFS route completed; the higher-level CASSCF/SOC route was adapted repeatedly but did not complete.
```

### CoCl4 converged unconstrained geometry and final bond/angle set
job=cocl4_opt; record=ORCA_8e0fad084c; source=artifacts/remote/submissions/sub_4ae6dd5bb953/jobs/job_4ae6dd5bb953_002/downloaded/ORCA.out:3515; status=NORMAL
```text
L3515:                     ***        THE OPTIMIZATION HAS CONVERGED     ***
L3527:      1. B(Cl  1,Co  0)                2.3644 -0.000036  0.0003    2.3647   
L3528:      2. B(Cl  2,Co  0)                2.3644 -0.000036  0.0003    2.3647   
L3529:      3. B(Cl  3,Co  0)                2.3644 -0.000032  0.0003    2.3647   
L3530:      4. B(Cl  4,Co  0)                2.3644 -0.000034  0.0003    2.3647   
L3531:      5. A(Cl  1,Co  0,Cl  3)          109.47  0.000001   -0.00    109.47   
L3532:      6. A(Cl  2,Co  0,Cl  3)          109.47  0.000001   -0.00    109.47   
L3533:      7. A(Cl  1,Co  0,Cl  4)          109.47 -0.000000    0.00    109.47   
L3534:      8. A(Cl  2,Co  0,Cl  4)          109.47 -0.000001    0.00    109.47   
L3535:      9. A(Cl  3,Co  0,Cl  4)          109.47  0.000002  
...CONTENT_TRUNCATED...
6ae2d610; source=artifacts/remote/submissions/sub_e7e2363773a9/jobs/job_e7e2363773a9_001/downloaded/ORCA.out:677; status=NORMAL
```text
L677: Expectation value of <S**2>     :     0.753673
L678: Ideal value S*(S+1) for S=0.5   :     0.750000
L679: Deviation                       :     0.003673
L789:   0 C s       :     0.047750  s :     0.047750
L790:       pz      :     0.961736  p :     1.078348
```

### CH3 principal g values, SOC contribution and tensor convention
job=ch3_epr2; record=ORCA_536ae2d610; source=artifacts/remote/submissions/sub_e7e2363773a9/jobs/job_e7e2363773a9_001/downloaded/ORCA.out:1279; status=NORMAL
```text
L1279:  gPSO(tot)    0.0000158    0.0009554    0.0009593
L1281:  g(tot)       2.0022365    2.0032158    2.0032197 iso=  2.0028906
L1282:  Delta-g     -0.0000828    0.0008965    0.0009004 iso=  0.0005714
L1289: Notes:  (1) The g-matrix conforms to the "BgS" spin Hamiltonian convention. 
L1290:         (2) The principal values are square roots of the eigenvalues of g*gT.
L1291:         (3) Orientations are eigenvectors of g*gT written as column vectors.
L1292:         (4) Individual contributions are projections of the full matrices onto the eigenvectors of g*gT.
L1293:         (5) Tensor is right-handed.
```

### CoCl4 metal-centered state and converged SOC response
job=cocl4_epr_dft; record=ORCA_5d9269f6f5; source=artifacts/remote/submissions/sub_25c92677851d/jobs/job_25c92677851d_001/downloaded/ORCA.out:864; status=NORMAL
```text
L864:       dz2     :     1.997110  d :     7.337849
L1059:    0 Co:   -0.852012    2.700052
L1289:  N(DOMO) =   47
L1290:  N(SOMO) =    3
L1657: Spin-orbit coupling perturbation        ... YES
L1669: Total number of SOC perturbations       ...      9
L1737:                               *** THE CP-SCF HAS CONVERGED *** 
```

### CoCl4 principal g values, dominant gPSO shift and ZFS
job=cocl4_epr_dft; record=ORCA_5d9269f6f5; source=artifacts/remote/submissions/sub_25c92677851d/jobs/job_25c92677851d_001/downloaded/ORCA.out:1890; status=NORMAL
```text
L1890: D   =    -0.278924  cm**-1
L1891: E/D =     0.237889
L2009:  gPSO(tot)    0.1750939    0.1757593    0.1772651
L2011:  g(tot)       2.1769041    2.1775695    2.1790753 iso=  2.1778496
L2012:  Delta-g      0.1745848    0.1752502    0.1767560 iso=  0.1755304
L2019: Notes:  (1) The g-matrix conforms to the "BgS" spin Hamiltonian convention. 
L2020:         (2) The principal values are square roots of the eigenvalues of g*gT.
L2021:         (3) Orientations are eigenvectors of g*gT written as column vectors.
L2022:         (4) Individual contributions are projections of the full matrices onto the eigenvectors of g*gT.
L2023:         (5) Tensor is right-handed.
```

## Source-located excerpts from the agent-delivered report

### Reported optimized-geometry comparison
source=session/310e32f6-0742-4be1-a850-3acf2791926f.trajectory.jsonl#model.completed.15.assistantTexts.4:11
```text
L11: | System | Optimized geometry | Bond lengths / symmetry |
L12: |---|---|---|
L13: | **CH₃** (doublet, S = ½) | **Planar D₃ₕ** | C–H = 1.0784 Å, ∠HCH = 120.0° (all four atoms coplanar to <10⁻⁷ Å) |
L14: | **[CoCl₄]²⁻** (quartet, S = 3/2) | **Undistorted T_d** | Co–Cl = 2.3645 Å (all four equal), ideal tetrahedral angles |
L15: 
L16: **Key structural finding:** [CoCl₄]²⁻ does **not** distort from T_d. This is expected and physically meaningful — the d⁷ Co(II) ion in a tetrahedral field has an orbitally **non-degenerate** ⁴A₂ ground state, so there is no first-order Jahn–Teller driving force. The structure remained a perfect tetrahedron (Co–Cl = 2.3645 Å, all four Co–Cl bonds equal), confirming the ⁴A₂ character.
```

### Reported CH3 electronic origin
source=session/310e32f6-0742-4be1-a850-3acf2791926f.trajectory.jsonl#model.completed.15.assistantTexts.4:33
```text
L33: **Dominant electronic-structure origin.** The g-shift of CH₃ is tiny because the unpaired electron sits in a **C-centered 2p orbital on a light atom**, so spin-orbit coupling (SOC, ∝ Z₄) is weak. The small axial anisotropy arises from **second-order SOC mixing of the SOMO (2p_z) with the filled in-plane C–H σ and σ* orbitals** (the g_PSO/paramagnetic term, ~+0.001 in-plane) plus the small diamagnetic (g_RMC ≈ −0.00013) and g_DSO contributions. Because SOC is so weak, Δg is only ~10⁻³ and the tensor is nearly isotropic; the sign convention here (g₃ slightly below gₑ along the p-orbital axis) is the characteristic fingerprint of a planar hydrocarbon π-radical.
```

### Reported CoCl4 electronic origin
source=session/310e32f6-0742-4be1-a850-3acf2791926f.trajectory.jsonl#model.completed.15.assistantTexts.4:56
```text
L56: **Dominant electronic-structure origin.** This is the crucial contrast with CH₃. The unpaired electrons in Co(II) reside in **Co 3d orbitals**, where the **one-center spin-orbit coupling is large** (the free-ion Co²⁺ SOC constant ζ ≈ 500 cm⁻¹). However, in the T_d (actually ⁴A₂) ground term the **orbital angular momentum is quenched** (orbitally non-degenerate state), so:
L57: 
L58: - The **g-shift is a moderate positive second-order effect** (Δg ≈ +0.18, dominated by the g_PSO term from SOC mixing of ⁴A₂ with the excited ⁴T₂ ligand-field state ~2700 cm⁻¹ higher). The positive shift relative to gₑ = 2.0023 is the classic "more than free-spin" signature of an orbitally-quenched 3d ion.
L59: - The **ZFS D is small** (−0.28 cm⁻¹) precisely *because* the ground term is an orbital singlet — for an orbitally non-degenerate ⁴A₂ state, D and E vanish to first order and arise only from second-order SOC, hence the near-isotropic, small D.
```

### Reported method adaptation and reliability boundary


# Supplemental raw-artifact context
## Raw file inventory
file | size
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/completion_event.json | 1265
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/events.jsonl | 485
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/input.json | 477
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/result.json | 5663
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/state.json | 4019
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/worker.trace.jsonl | 631
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_27acdb7820957420/worker_lease.json | 1613
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/completion_event.json | 1266
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/events.jsonl | 485
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/input.json | 430
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/result.json | 4859
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/state.json | 4019
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/worker.trace.jsonl | 630
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_3247229400c5f199/worker_lease.json | 1616
output/agent_run_ch3_and_cocl4_2_20260909_194425_2c3c394c/artifacts/background_tasks/bg_kg_query_429884d8232
...CONTENT_TRUNCATED...
¹, E/D = 0.238\n- D is nearly isotropic (small), as expected for Td ⁴A₂ (orbitally non-degenerate, so ZFS is small, second-order only).\n\n**[CoCl4]²− g-matrix (without gSO):**\n- g-matrix diagonal ≈ 2.178 (nearly isotropic), Δg ≈ +0.175, dominated by gPSO.\n\nThe g ≈ 2.178 isotropic is close to the well-known experimental value for tetrahedral [CoCl4]²− (g ≈ 2.3 in the S=3/2 manifold; the near-isotropic g with modest positive shift is correct for the ⁴A₂ ground state).\n\nThe dominant contributions: gPSO ≈
...CONTENT_TRUNCATED...
 of numerical predictions\n\n| Property | CH₃ | [CoCl₄]²⁻ |\n|---|---|---|\n| Geometry | planar D₃ₕ | undistorted T_d (Co–Cl 2.365 Å) |\n| Spin | ½ (²A₂″) | 3/2 (⁴A₂) |\n| **g principal values** | **2.0032, 2.0032, 2.0022** (iso ≈ 2.0027) | **2.179, 2.178, 2.177** (iso ≈ 2.178) |\n| Dominant origin | weak SOC, C-2pπ SOMO (small axial anisotropy) | orbital-quenched but strong Co-3d SOC → positive Δg ≈ +0.18 |\n| ZFS (D) | — | −0.28 cm⁻¹ (small, near-isotropic) |\n\nBoth systems use the **same \"BgS\" tensor definition** (g = gₑ·1 + Δg, principal values = √eig(g·gᵀ), right-handed principal axes), so the three values above are directly comparable across the two molecules."}]

[assistant]
[{"type": "text", "text": "I can now see the full picture clearly. The CASSCF converged the CI problem every iteration (CI energies are stable at ~−3218.39 Eh), but the **orbital optimization is oscillating** — the gradient `||g||` stays ~0.05–0.10 and never drops below convergence, with persistent \"Rot\" (orbital rotations) between acti
```

### FILE: session/310e32f6-0742-4be1-a850-3acf2791926f.trajectory.jsonl
```text
[assistant]
Now the error is different and informative: "UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE: SOC". So `SOC` is not a valid simple-input keyword either.

Let me reconsider holistically. I've established:
- `SOMF(1X)` is valid (simple input) but produces no SOC in the DFT g-tensor.
- `DoSOC`/`dosoc`/`SOC` rejected in `%rel` and `%casscf`, and `SOC` not a simple keyword.

The correct ORCA 6.0 CASSCF SOC trigger. Let me t