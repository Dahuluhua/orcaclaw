## output/candidate_run_acoh-water-clusters_20260912_145906_8b453ed4/artifacts/evidence/kg_queries/20260912_065937_2e78522e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acoh-water-clusters_20260912_145906_8b453ed4/artifacts/evidence/kg_queries/20260912_065937_2e78522e/answer.md
Question: How to run r2SCAN-3c geometry optimization with CPCM implicit solvation (water) in ORCA, including the correct input keywords and block syntax
Answer excerpt:
# ORCA manual KG answer

## Question

How to run r2SCAN-3c geometry optimization with CPCM implicit solvation (water) in ORCA, including the correct input keywords and block syntax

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


## output/candidate_run_acoh-water-clusters_20260912_145906_8b453ed4/artifacts/evidence/kg_queries/20260912_070001_d0ff3876/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acoh-water-clusters_20260912_145906_8b453ed4/artifacts/evidence/kg_queries/20260912_070001_d0ff3876/answer.md
Question: What is the correct %cpcm block syntax to specify water solvent (epsilon) for CPCM solvation, and how to run a frequency calculation with r2SCAN-3c to obtain thermodynamic free energy corrections (Gibbs free energy)
Answer excerpt:
# ORCA manual KG answer

## Question

What is the correct %cpcm block syntax to specify water solvent (epsilon) for CPCM solvation, and how to run a frequency calculation with r2SCAN-3c to obtain thermodynamic free energy corrections (Gibbs free energy)

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CPCM @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
fepstype cpcm # Epsilon function type: cpcm, cosmo

## [Conceptual context] epsilon function type @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
fepstype cpcm # Epsilon function type: cpcm, cosmo

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.3 Subtractive QM_QM2 Method (ONIOM2) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Include implicit solvation in QM/QM2: Implicit Solvation effects can be included in QM/QM2 calculations.
- [SyntaxOption] CPCM_B: solv_scheme CPCM_B # CPCM_B (default)
- [SyntaxOption] CPCM_C: CPCM_C
- [SyntaxOption] solv_scheme: The user can choose one scheme or the other via the tag "solv_scheme" in the "qmmm" block
- [SyntaxOption] Mult_Total: Mult_Total 1 # multiplicity of the full system. Default 1.
- [SyntaxOption] Charge_Total: Charge_Total 0 # charge of the full system. Default 0.
- [TemplateVariable] *xyz charge and multiplicity: *xyz 0 1 # charge and mult. of the high level region, i.e. atoms 0 to 3
- [SyntaxPattern] !QM/XTB ALPB(Water): ```\n!QM/XTB ALPB(Water)\nor\n!QM/XTB DDCOSMO(Water)\nor\n!QM/XTB CPCMX(Water)\n```

## [SyntaxCommand] ! r2SCAN-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword  
! r2SCAN-3c

## [SyntaxPattern] !QM/HF-3c CPCM(Water) @ 6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.3 Subtractive QM_QM2 Method (ONIOM2) / ORCA_manual_6_1_0
No XTB for the QM2 region: !QM/HF-3c CPCM(Water)

## [SyntaxCommand] !CPCM(water) @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
!CPCM(water)

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:bac42d30d6424923
- concept:2e560892a8aaee35
- section:aef60d2a96bf312c
- command:25416972778af5ad
- pattern:0fa1affe3dc64118
- command:e25658c37cbf8f65
- block:9d8189dbe55d65d9: %cpcm | SyntaxBlock | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.5 Dynamic Radii Adjustment for Continuum Solvation (DRACO) / ORCA_manual_6_1_0
- concept:656116d413dd7337: r2SCAN-3c | Concept | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: cpcm, r2scan3c
- matched: r2scan3c, cpcm
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:25416972778af5ad: ! r2SCAN-3c
- concept:bac42d30d6424923: CPCM
- pattern:0fa1affe3dc64118: !QM/HF-3c CPCM(Water)
- command:e25658c37cbf8f65: !CPCM(water)

Sources:
{
  "citations": [
    {
      "uid": "concept:bac42d30d6424923"
    },
    {
      "uid": "concept:2e560892a8aaee35"
    },
    {
      "uid": "section:aef60d2a96bf312c"
    },
    {
      "uid": "command:25416972778af5ad"
    },
    {
      "uid": "pattern:0fa1affe3dc64118"
    },
    {
      "uid": "command:e25658c37cbf8f65"
    },
    {
      "uid": "block:9d8189dbe55d65d9",
      "name": "%cpcm",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.5 Dynamic Radii Adjustment for Continuum Solvation (DRACO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:656116d413dd7337",
      "name": "r2SCAN-3c",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.3 r 2SCAN-3c / ORCA_manual_6_1_0"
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
      "cpcm",
      "r2scan3c"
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
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_acoh-water-clusters_20260912_145906_8b453ed4/artifacts/evidence/kg_queries/20260912_084701_121dc3a1/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acoh-water-clusters_20260912_145906_8b453ed4/artifacts/evidence/kg_queries/20260912_084701_121dc3a1/answer.md
Question: ORCA %geom block MaxIter keyword syntax to increase number of geometry optimization cycles, and TightOpt convergence criteria
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %geom block MaxIter keyword syntax to increase number of geometry optimization cycles, and TightOpt convergence criteria

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TIGHTOPT @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0
TIGHTOPT

## [Conceptual context] SLOPPYOPT @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.8 Exploring geometrical diversity_ the GOAT-DIVERSITY option / ORCA_manual_6_1_0
SLOPPYOPT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxOption] tightopt @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0
! B3LYP def2-TZVP D3BJ tightopt

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:4a495c21dbfb5dac
- environmentvariable:a70e77855a9127ad
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- option:4508a9419f4e73e8
- option:4a495c21dbfb5dac
- option:d178923285d63e99: constraints | SyntaxOption | 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, maxiter, tightopt
- matched: tightopt, maxiter, geom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- option:4508a9419f4e73e8: MaxIter
- environmentvariable:4a495c21dbfb5dac: TIGHTOPT
- option:4a495c21dbfb5dac: tightopt

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:4a495c21dbfb5dac"
    },
    {
      "uid": "environmentvariable:a70e77855a9127ad"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:4508a9419f4e73e8"
    },
    {
      "uid": "option:4a495c21dbfb5dac"
    },
    {
      "uid": "option:d178923285d63e99",
      "name": "constraints",
      "kind": "SyntaxOption",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:7f021a1415b86f2d",
      "name": "end",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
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
      "tightopt"
    ],
    "matched": [
      "tightopt",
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
      "uid": "option:4508a9419f4e73e8",
      "name": "MaxIter",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0",
      "matched_literals": [
        "maxiter"
      ]
    },
    {
      "uid": "environmentvariable:4a495c21dbfb5dac",
      "name": "TIGHTOPT",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0",
      "matched_literals": [
        "tightopt"
      ]
    },
    {
      "uid": "option:4a495c21dbfb5dac",
      "name": "tightopt",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0"
    }
  ]
}

