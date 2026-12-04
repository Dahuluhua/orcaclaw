## output/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/evidence/kg_queries/20260910_103641_3a90259e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/evidence/kg_queries/20260910_103641_3a90259e/answer.md
Question: How to specify r2SCAN-3c composite method and CPCM water solvation with an additional g3c-style dispersion in ORCA 6?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify r2SCAN-3c composite method and CPCM water solvation with an additional g3c-style dispersion in ORCA 6?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: g3cstyle. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] r2SCAN-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0
The *r* 2SCAN-3c composite method[221] is available as robust "Swiss army knife" electronic structure method for thermochemistry, geometries and non-covalent interactions... In ORCA, *r* 2SCAN-3c is available for all elements up to Lr (Z = 103). It is invoked with the simple keyword ! r2SCAN-3c

## [Conceptual context] CPCM @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
fepstype cpcm # Epsilon function type: cpcm, cosmo

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a robust composite method for thermochemistry, geometries, and non-covalent interactions: The r 2SCAN-3c composite method[221] is available as robust "Swiss army knife" electronic structure method for thermochemistry, geometries and non-covalent interactions
- [SyntaxCommand] ! r2SCAN-3c: It is invoked with the simple keyword  
! r2SCAN-3c

## [SyntaxCommand] ! r2SCAN-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword  
! r2SCAN-3c

## [Concept] 3.7.3 r 2SCAN-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0
3.7.3 r 2SCAN-3c

## [SyntaxBlock] %cpcm @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.5 Dynamic Radii Adjustment for Continuum Solvation (DRACO) / ORCA_manual_6_1_0
Alternatively, it can also be requested in the %cpcm block:

```
%cpcm
DRACO true
end
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:656116d413dd7337
- concept:bac42d30d6424923
- section:96ab7ccf56a0be2b
- command:25416972778af5ad
- concept:566d8c0134ba986a
- block:9d8189dbe55d65d9
- command:1709d4beedc6176b: ! B97-3c | SyntaxCommand | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.2 B97-3c / ORCA_manual_6_1_0
- command:85df97fc9f7337db: ! wB97X-3c | SyntaxCommand | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: r2scan3c, cpcm, g3cstyle
- matched: r2scan3c, cpcm
- missing: g3cstyle
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:25416972778af5ad: ! r2SCAN-3c
- concept:bac42d30d6424923: CPCM
- section:96ab7ccf56a0be2b: Same-section syntax evidence
- concept:566d8c0134ba986a: 3.7.3 r 2SCAN-3c

Sources:
{
  "citations": [
    {
      "uid": "concept:656116d413dd7337"
    },
    {
      "uid": "concept:bac42d30d6424923"
    },
    {
      "uid": "section:96ab7ccf56a0be2b"
    },
    {
      "uid": "command:25416972778af5ad"
    },
    {
      "uid": "concept:566d8c0134ba986a"
    },
    {
      "uid": "block:9d8189dbe55d65d9"
    },
    {
      "uid": "command:1709d4beedc6176b",
      "name": "! B97-3c",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.2 B97-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:85df97fc9f7337db",
      "name": "! wB97X-3c",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 10,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 5
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "r2scan3c",
      "cpcm",
      "g3cstyle"
    ],
    "matched": [
      "r2scan3c",
      "cpcm"
    ],
    "missing": [
      "g3cstyle"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:25416972778af5ad",
      "name": "! r2SCAN-3c",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0",
      "matched_literals": [
        "r2scan3c"
      ]
    },
    {
      "uid": "concept:bac42d30d6424923",
      "name": "CPCM",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcm"
      ]
    },
    {
      "uid": "section:96ab7ccf56a0be2b",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:566d8c0134ba986a",
      "name": "3.7.3 r 2SCAN-3c",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/evidence/kg_queries/20260910_111922_091b0e4b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/evidence/kg_queries/20260910_111922_091b0e4b/answer.md
Question: How to increase the maximum number of geometry optimization cycles and request an initial numerical or analytic Hessian in ORCA 6 %geom block? Exact keywords MaxIter and Calc_Hess.
Answer excerpt:
# ORCA manual KG answer

## Question

How to increase the maximum number of geometry optimization cycles and request an initial numerical or analytic Hessian in ORCA 6 %geom block? Exact keywords MaxIter and Calc_Hess.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] - For TS optimization (in contrast to geometry optimization) an exact Hessian, a Hybrid Hessi...: - For TS optimization (in contrast to geometry optimization) an exact Hessian, a Hybrid Hessi...
- [SyntaxOption] Calc_Hess: Calc_Hess true # calculation of the exact Hessian before the first optimization step
- [SyntaxOption] Recalc_Hess: Recalc_Hess 5 # calculate the Hessian at the beginning
and recalculate it after 5,10,15,... steps
- [SyntaxOption] fullScan: fullScan true # do not abort the scan with !ScanTS
- [SyntaxOption] TS_Active_Atoms_Factor: "See keywords TS_Active_Atoms and TS_Active_Atoms_Factor in the keywords list below."
- [SyntaxOption] Trust: Trust 0.3 # Trust <0 - use fixed trust radius (default: -0.3 au)
Trust >0 - use trust radius update, i.e. 0.3 means:
start with trust radius 0.3 and use trust radius update
- [SyntaxCommand] ! OptTS: ``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / O
...CONTENT_TRUNCATED...
er @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxOption] Calc_Hess @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
Calc_Hess true # calculation of the exact Hessian before the first optimization step

## [SyntaxPattern] %geom / Calc_Hess true / end @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` %geom Calc_Hess true # calculation of the exact Hessian before the first optimization step
```

## [SyntaxOption] constraints @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
constraints

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- section:1dad1ec6e0b15ccb
- block:7423ba74f93a4aac
- option:4508a9419f4e73e8
- option:25cb21a483cece3e
- pattern:364d82d47c9aa9af
- option:d178923285d63e99
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
- block:8b756fe2db814cfd: %geom | SyntaxBlock | 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, maxiter, calchess
- matched: calchess, maxiter, geom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- option:25cb21a483cece3e: Calc_Hess
- option:4508a9419f4e73e8: MaxIter
- pattern:364d82d47c9aa9af: %geom / Calc_Hess true / end

Sources:
{
  "citations": [
    {
      "uid": "section:1dad1ec6e0b15ccb"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:4508a9419f4e73e8"
    },
    {
      "uid": "option:25cb21a483cece3e"
    },
    {
      "uid": "pattern:364d82d47c9aa9af"
    },
    {
      "uid": "option:d178923285d63e99"
    },
    {
      "uid": "option:7f021a1415b86f2d",
      "name": "end",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 10,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 5
  },
  "literal_match": {
    "status": "partial",
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "geom",
      "maxiter",
      "calchess"
    ],
    "matched": [
      "calchess",
      "maxiter",
      "geom"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
      ]
    },
    {
      "uid": "option:25cb21a483cece3e",
      "name": "Calc_Hess",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0",
      "matched_literals": [
        "calchess"
      ]
    },
    {
      "uid": "option:4508a9419f4e73e8",
      "name": "MaxIter",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0",
      "matched_literals": [
        "maxiter"
      ]
    },
    {
      "uid": "pattern:364d82d47c9aa9af",
      "name": "%geom / Calc_Hess true / end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/evidence/kg_queries/20260910_145241_a971c10a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/evidence/kg_queries/20260910_145241_a971c10a/answer.md
Question: ORCA 6 geometry optimization: how to specify trust radius, step size, and convergence tolerance keywords (Trust, TolE, TolRMSG, TolMaxG, Convergence) in the %geom block to make optimization robust for floppy hydrogen-bonded clusters?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6 geometry optimization: how to specify trust radius, step size, and convergence tolerance keywords (Trust, TolE, TolRMSG, TolMaxG, Convergence) in the %geom block to make optimization robust for floppy hydrogen-bonded clusters?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: tolerance. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run orca_vpt2 on the .vpt2 file: It is used as an input for the orca_vpt2 programme which is called automatically after the initial displacement calculations. The programme can also be called separately with the command orca_vpt2 <basename>.vpt2.
- [SyntaxOption] TolMaxG: Depending on your structure, you might want to experiment with the TolE, TolRMSG and TolMaxG keywords of the %geom block.
- [SyntaxOption] HessianCutoff: HessianCutoff 1e-12 # cut-off for Hessian elements, default is $10^{-10}$
- [SyntaxOption] AnharmDisp: AnharmDisp 0.05 # anharmonic displacement factor, default is 0.05
- [SyntaxOption] MinimiseOrcaPrint: MinimiseOrcaPrint True # Minimises the remaining orca output
- [SyntaxBlock] %vpt2: The VPT2 calculation can be initiated either via the simple input command ! VPT2 or via the VPT2 keyword in the %vpt2 block. Finer control can be achieved through the %VPT2 block, as exemplified in this analysis of water.
- [SyntaxParameter] <basename>.vpt2: After the analysis, a <basename>.vpt2 file should be present 

## [SyntaxOption] TolE @ 2 Essent
...CONTENT_TRUNCATED...
ibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0
Depending on your structure, you might want to experiment with the TolE, TolRMSG and TolMaxG keywords of the %geom block.

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxPattern] %GEOM EnforceStrictConvergence FALSE END @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0
setting %GEOM EnforceStrictConvergence FALSE END

## [SyntaxPattern] %DOCKER overrides %GEOM bias @ 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.8 Adding a bond bias to the docking process / ORCA_manual_6_1_0
If biases are added from the %DOCKER block, they will override any other bias from the %GEOM block.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:f6ab0a5ca9913f1f
- option:5c2c4dda2259d48c
- option:d12272aee6408cf7
- block:8b756fe2db814cfd
- pattern:7152aa45b38c7172
- pattern:fc9b8d3e61ef5a6d
- option:74b3525ab8365186: TolMaxG | SyntaxOption | 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0
- option:e33421cceed2e757: %irc | SyntaxOption | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tole, tolrmsg, tolmaxg, geom, tolerance
- matched: tolrmsg, tolmaxg, geom, tole
- missing: tolerance
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:74b3525ab8365186: TolMaxG
- block:8b756fe2db814cfd: %geom
- option:d12272aee6408cf7: TolRMSG
- option:5c2c4dda2259d48c: TolE

Sources:
{
  "citations": [
    {
      "uid": "section:f6ab0a5ca9913f1f"
    },
    {
      "uid": "option:5c2c4dda2259d48c"
    },
    {
      "uid": "option:d12272aee6408cf7"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "pattern:7152aa45b38c7172"
    },
    {
      "uid": "pattern:fc9b8d3e61ef5a6d"
    },
    {
      "uid": "option:74b3525ab8365186",
      "name": "TolMaxG",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:e33421cceed2e757",
      "name": "%irc",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 12,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "tole",
      "tolrmsg",
      "tolmaxg",
      "geom",
      "tolerance"
    ],
    "matched": [
      "tolrmsg",
      "tolmaxg",
      "geom",
      "tole"
    ],
    "missing": [
      "tolerance"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:74b3525ab8365186",
      "name": "TolMaxG",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0",
      "matched_literals": [
        "tolmaxg"
      ]
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
      ]
    },
    {
      "uid": "option:d12272aee6408cf7",
      "name": "TolRMSG",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0",
      "matched_literals": [
        "tolrmsg"
      ]
    },
    {
      "uid": "option:5c2c4dda2259d48c",
      "name": "TolE",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0",
      "matched_literals": [
        "tole"
      ]
    }
  ]
}


## output/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/evidence/kg_queries/20260910_145720_fd87bf0f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/evidence/kg_queries/20260910_145720_fd87bf0f/answer.md
Question: What are the exact %geom block keywords for maximum number of geometry optimization iterations and convergence tolerances on step/displacement in ORCA 6? Specifically MaxIter, TolE, TolRMSG, TolMaxG, TolRMSD, TolMaxD.
Answer excerpt:
# ORCA manual KG answer

## Question

What are the exact %geom block keywords for maximum number of geometry optimization iterations and convergence tolerances on step/displacement in ORCA 6? Specifically MaxIter, TolE, TolRMSG, TolMaxG, TolRMSD, TolMaxD.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run orca_vpt2 on the .vpt2 file: It is used as an input for the orca_vpt2 programme which is called automatically after the initial displacement calculations. The programme can also be called separately with the command orca_vpt2 <basename>.vpt2.
- [SyntaxOption] TolMaxG: Depending on your structure, you might want to experiment with the TolE, TolRMSG and TolMaxG keywords of the %geom block.
- [SyntaxOption] HessianCutoff: HessianCutoff 1e-12 # cut-off for Hessian elements, default is $10^{-10}$
- [SyntaxOption] AnharmDisp: AnharmDisp 0.05 # anharmonic displacement factor, default is 0.05
- [SyntaxOption] MinimiseOrcaPrint: MinimiseOrcaPrint True # Minimises the remaining orca output
- [SyntaxBlock] %vpt2: The VPT2 calculation can be initiated either via the simple input command ! VPT2 or via the VPT2 keyword in the %vpt2 block. Finer control can be achieved through the %VPT2 block, as exemplified in this analysis of water.
- [SyntaxParameter] <basename>.vpt2: After the analysis, a <basename>.vpt2 file should be pr
...CONTENT_TRUNCATED...
Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxOption] TolRMSG @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0
Depending on your structure, you might want to experiment with the TolE, TolRMSG and TolMaxG keywords of the %geom block.

## [SyntaxPattern] MaxIter in the %mdci block @ 5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.4 Some tips and tricks for EOM-CC calculation / ORCA_manual_6_1_0
setting MaxIter in the %mdci block to a larger value

## [UseCase] for i from 0 to maxIter do @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.12 GoTo / ORCA_manual_6_1_0
for i from 0 to maxIter do

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:f6ab0a5ca9913f1f
- block:8b756fe2db814cfd
- option:4508a9419f4e73e8
- option:d12272aee6408cf7
- pattern:18078816b26eb499
- usecase:c6256a83b2fde459
- option:74b3525ab8365186: TolMaxG | SyntaxOption | 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0
- option:e33421cceed2e757: %irc | SyntaxOption | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, maxiter, tole, tolrmsg, tolmaxg
- matched: tolrmsg, tolmaxg, maxiter, geom, tole
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:d12272aee6408cf7: TolRMSG
- option:74b3525ab8365186: TolMaxG
- option:4508a9419f4e73e8: MaxIter
- block:8b756fe2db814cfd: %geom

Sources:
{
  "citations": [
    {
      "uid": "section:f6ab0a5ca9913f1f"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "option:4508a9419f4e73e8"
    },
    {
      "uid": "option:d12272aee6408cf7"
    },
    {
      "uid": "pattern:18078816b26eb499"
    },
    {
      "uid": "usecase:c6256a83b2fde459"
    },
    {
      "uid": "option:74b3525ab8365186",
      "name": "TolMaxG",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:e33421cceed2e757",
      "name": "%irc",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 12,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "geom",
      "maxiter",
      "tole",
      "tolrmsg",
      "tolmaxg"
    ],
    "matched": [
      "tolrmsg",
      "tolmaxg",
      "maxiter",
      "geom",
      "tole"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:d12272aee6408cf7",
      "name": "TolRMSG",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0",
      "matched_literals": [
        "tolrmsg"
      ]
    },
    {
      "uid": "option:74b3525ab8365186",
      "name": "TolMaxG",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / ORCA_manual_6_1_0",
      "matched_literals": [
        "tolmaxg"
      ]
    },
    {
      "uid": "option:4508a9419f4e73e8",
      "name": "MaxIter",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0",
      "matched_literals": [
        "maxiter"
      ]
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
      ]
    }
  ]
}

