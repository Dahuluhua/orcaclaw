## output/candidate_run_acetic_acid_microsolvated_clusters_20260912_144423_ec99c93f/artifacts/evidence/kg_queries/20260912_064456_f7568010/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_microsolvated_clusters_20260912_144423_ec99c93f/artifacts/evidence/kg_queries/20260912_064456_f7568010/answer.md
Question: r2SCAN-3c keyword and CPCM implicit solvation in ORCA, plus how to compute free energy correction (Hessian/frequencies) and thermodynamic output
Answer excerpt:
# ORCA manual KG answer

## Question

r2SCAN-3c keyword and CPCM implicit solvation in ORCA, plus how to compute free energy correction (Hessian/frequencies) and thermodynamic output

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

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

## [SyntaxPattern] !QM/HF-3c CPCM(Water) @ 6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.3 Subtractive QM_QM2 Method (ONIOM2) / ORCA_manual_6_1_0
No XTB for the QM2 region: !QM/HF-3c CPCM(Water)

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
- pattern:0fa1affe3dc64118
- block:9d8189dbe55d65d9
- command:3326fbb0d00e1dcc: ! B3LYP-3c | SyntaxCommand | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.5 B3LYP-3c / ORCA_manual_6_1_0
- concept:2e560892a8aaee35: epsilon function type | Concept | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: r2scan3c, cpcm
- matched: r2scan3c, cpcm
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:25416972778af5ad: ! r2SCAN-3c
- concept:bac42d30d6424923: CPCM
- pattern:0fa1affe3dc64118: !QM/HF-3c CPCM(Water)
- section:96ab7ccf56a0be2b: Same-section syntax evidence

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
      "uid": "pattern:0fa1affe3dc64118"
    },
    {
      "uid": "block:9d8189dbe55d65d9"
    },
    {
      "uid": "command:3326fbb0d00e1dcc",
      "name": "! B3LYP-3c",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.5 B3LYP-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:2e560892a8aaee35",
      "name": "epsilon function type",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0"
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
      "r2scan3c",
      "cpcm"
    ],
    "matched": [
      "r2scan3c",
      "cpcm"
    ],
    "missing": [],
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
      "uid": "pattern:0fa1affe3dc64118",
      "name": "!QM/HF-3c CPCM(Water)",
      "kind": "SyntaxPattern",
      "source": "6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.3 Subtractive QM_QM2 Method (ONIOM2) / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:96ab7ccf56a0be2b",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_acetic_acid_microsolvated_clusters_20260912_144423_ec99c93f/artifacts/evidence/kg_queries/20260912_064520_de4dcca7/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_microsolvated_clusters_20260912_144423_ec99c93f/artifacts/evidence/kg_queries/20260912_064520_de4dcca7/answer.md
Question: CPCM(water) shortcut keyword for implicit solvation, and how to request frequency/Hessian calculation for thermochemistry Gibbs free energy; the NumFreq vs analytical frequency options and the output thermodynamic section
Answer excerpt:
# ORCA manual KG answer

## Question

CPCM(water) shortcut keyword for implicit solvation, and how to request frequency/Hessian calculation for thermochemistry Gibbs free energy; the NumFreq vs analytical frequency options and the output thermodynamic section

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## CPCM(water): [Concept] CPCM(Water) @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.7 Implicit Solvation in Coupled-Cluster Methods / ORCA_manual_6_1_0
! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water)

## NumFreq: [WorkflowStep] perform semi-numerical frequency calculations with AUTOCI-CCSD @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.3 Analytic Nuclear Gradients with AUTOCI / ORCA_manual_6_1_0
The analytic gradients can even be used to perform semi-numerical frequency calculations  
! AUTOCI-CCSD NumFreq

No direct graph match was found for: shortcut

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:7c070ce5eb84aedc
- workflow:e43a1877df154e2e
- command:e25658c37cbf8f65: !CPCM(water) | SyntaxCommand | 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
- command:9ff7b1a7a67e18fb: ! NumFreq | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
- pattern:cffdb8a6eed2f023: simple-input method frequency optimization line | SyntaxPattern | 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.7 Iterative optimization / ORCA_manual_6_1_0
- section:1b712c853a293802: Same-section syntax evidence | Section | 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
- command:cce74249e9a9b437: !CPCM(solvent) | SyntaxCommand | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0
- block:bc3cf07a8708c638: %mdci | SyntaxBlock | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: cpcmwater, numfreq, shortcut, frequency
- matched: cpcmwater, numfreq
- missing: shortcut, frequency
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:e25658c37cbf8f65: !CPCM(water)
- command:9ff7b1a7a67e18fb: ! NumFreq
- concept:7c070ce5eb84aedc: CPCM(Water)
- workflow:e43a1877df154e2e: perform semi-numerical frequency calculations with AUTOCI-CCSD

Sources:
{
  "citations": [
    {
      "uid": "concept:7c070ce5eb84aedc"
    },
    {
      "uid": "workflow:e43a1877df154e2e"
    },
    {
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:9ff7b1a7a67e18fb",
      "name": "! NumFreq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:cffdb8a6eed2f023",
      "name": "simple-input method frequency optimization line",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.4 Compound Examples / 8.4.7 Iterative optimization / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:1b712c853a293802",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:cce74249e9a9b437",
      "name": "!CPCM(solvent)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:
...CONTENT_TRUNCATED...
ct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcmwater"
      ]
    },
    {
      "uid": "command:9ff7b1a7a67e18fb",
      "name": "! NumFreq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "numfreq"
      ]
    },
    {
      "uid": "concept:7c070ce5eb84aedc",
      "name": "CPCM(Water)",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.7 Implicit Solvation in Coupled-Cluster Methods / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcmwater"
      ]
    },
    {
      "uid": "workflow:e43a1877df154e2e",
      "name": "perform semi-numerical frequency calculations with AUTOCI-CCSD",
      "kind": "WorkflowStep",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.3 Analytic Nuclear Gradients with AUTOCI / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_acetic_acid_microsolvated_clusters_20260912_144423_ec99c93f/artifacts/evidence/kg_queries/20260912_082257_c087defd/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_microsolvated_clusters_20260912_144423_ec99c93f/artifacts/evidence/kg_queries/20260912_082257_c087defd/answer.md
Question: ORCA %geom block: how to set MaxIter (maximum number of geometry optimization cycles) and Calc_Hess (compute initial Hessian) keywords, and the syntax for a two-step optimize-then-frequency workflow. Also confirm NumFreq keyword for numerical frequencies
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %geom block: how to set MaxIter (maximum number of geometry optimization cycles) and Calc_Hess (compute initial Hessian) keywords, and the syntax for a two-step optimize-then-frequency workflow. Also confirm NumFreq keyword for numerical frequencies

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] NumFreq @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0
you have to switch on NumFreq for the MP2-Hessian

## [Conceptual context] Analytical (RI-)MP2-Hessians @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0
Please note that you have to switch on NumFreq for the MP2-Hessian, as the analytical (RI-)MP2-Hessians are no longer available.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] - For TS optimization (in contrast to geometry optimization) an exact Hessian, a Hybrid Hessi...: - For TS optimization (in contrast to geometry optimization) an exact Hessian, a Hybrid Hessi...
- [SyntaxOption] Calc_Hess: Calc_Hess true # calculation of the exact Hessian before the first optimization step
- [SyntaxOption] Recalc_Hess: Recalc_Hess 5 # calculate the Hessian at the beginning
and recalculate i
...CONTENT_TRUNCATED...
pdate
- [SyntaxOption] TS_Mode: "you can either choose the number of the mode or you can give an internal coordinate that should be strongly involved in this mode using the TS_Mode keyword"
- [SyntaxCommand] ! OptTS: ``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxOption] Calc_Hess @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
Calc_Hess true # calculation of the exact Hessian before the first optimization step

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:3bef005fc446492f
- concept:5d5cffe9317a1215
- section:1dad1ec6e0b15ccb
- block:8b756fe2db814cfd
- option:4508a9419f4e73e8
- option:25cb21a483cece3e
- command:697dfe5b77277310: ! OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
- option:2b1e231ce85a01b9: StoreDLPNOData | SyntaxOption | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, maxiter, calchess, numfreq, hessian
- matched: calchess, numfreq, maxiter, geom, hessian
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:25cb21a483cece3e: Calc_Hess
- option:4508a9419f4e73e8: MaxIter
- block:8b756fe2db814cfd: %geom
- concept:3bef005fc446492f: NumFreq

Sources:
{
  "citations": [
    {
      "uid": "concept:3bef005fc446492f"
    },
    {
      "uid": "concept:5d5cffe9317a1215"
    },
    {
      "uid": "section:1dad1ec6e0b15ccb"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "option:4508a9419f4e73e8"
    },
    {
      "uid": "option:25cb21a483cece3e"
    },
    {
      "uid": "command:697dfe5b77277310",
      "name": "! OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:2b1e231ce85a01b9",
      "name": "StoreDLPNOData",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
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
      "calchess",
      "numfreq",
      "hessian"
    ],
    "matched": [
      "calchess",
      "numfreq",
      "maxiter",
      "geom",
      "hessian"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
      ]
    },
    {
      "uid": "concept:3bef005fc446492f",
      "name": "NumFreq",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0",
      "matched_literals": [
        "numfreq"
      ]
    }
  ]
}

