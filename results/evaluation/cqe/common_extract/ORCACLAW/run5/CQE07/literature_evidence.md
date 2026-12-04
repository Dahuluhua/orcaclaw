## output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192028_53a8d5a8/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192028_53a8d5a8/answer.md
Question: How to run a relaxed surface scan (PES) along an internal coordinate (dihedral angle) in ORCA using %geom Scan with constraints, especially with CASSCF, and how to identify TS at the maximum
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a relaxed surface scan (PES) along an internal coordinate (dihedral angle) in ORCA using %geom Scan with constraints, especially with CASSCF, and how to identify TS at the maximum

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: casscf, ts. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] PES @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
PES

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [TemplateVariable] potential energy surface (PES) @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / ORCA_manual_6_1_0
start from somewhere on the potential energy surface (PES; red ball on Fig. 4.6)

## [SyntaxCommand] !NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (corresponds to IDPP-TS defined in the NEB-TS␣\n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

## [SyntaxCommand] ! NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
! NEB-TS

## [UseCase] Find a transition state with NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
The most common use of the NEB method is to find the highest energy saddle point on the potential energy surface specifying the transition state ... Another method for finding a first-order saddle point is the NEB-TS ... Next a TS optimization is performed on the CI from the NEB run.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:bb4e1313cdd8219f
- block:8b756fe2db814cfd
- templatevar:3af1761562e6f585
- command:1ae2919ce3f92f91
- command:8067af91a7135baf
- usecase:7bf3bc0f935c7dd4
- pattern:7152aa45b38c7172: %GEOM EnforceStrictConvergence FALSE END | SyntaxPattern | 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0
- pattern:fc9b8d3e61ef5a6d: %DOCKER overrides %GEOM bias | SyntaxPattern | 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.8 Adding a bond bias to the docking process / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: pes, geom, casscf, ts
- matched: geom, pes
- missing: casscf, ts
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:8b756fe2db814cfd: %geom
- environmentvariable:bb4e1313cdd8219f: PES
- command:1ae2919ce3f92f91: !NEB-TS
- command:8067af91a7135baf: ! NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:bb4e1313cdd8219f"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "templatevar:3af1761562e6f585"
    },
    {
      "uid": "command:1ae2919ce3f92f91"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "usecase:7bf3bc0f935c7dd4"
    },
    {
      "uid": "pattern:7152aa45b38c7172",
      "name": "%GEOM EnforceStrictConvergence FALSE END",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:fc9b8d3e61ef5a6d",
      "name": "%DOCKER overrides %GEOM bias",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.8 Adding a bond bias to the docking process / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 14,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "pes",
      "geom",
      "casscf",
      "ts"
    ],
    "matched": [
      "geom",
      "pes"
    ],
    "missing": [
      "casscf",
      "ts"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "environmentvariable:bb4e1313cdd8219f",
      "name": "PES",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0",
      "matched_literals": [
        "pes"
      ]
    },
    {
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:8067af91a7135baf",
      "name": "! NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192036_a0389e70/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192036_a0389e70/answer.md
Question: %geom Scan B and D dihedral angle internal coordinate relaxed surface scan syntax in ORCA, Scan with End and number of steps
Answer excerpt:
# ORCA manual KG answer

## Question

%geom Scan B and D dihedral angle internal coordinate relaxed surface scan syntax in ORCA, Scan with End and number of steps

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"

## [SyntaxPattern] %geom / InHessName Hessian input pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom
inhess Read # this command comes with:
InHessName "yourHessian.hess" # filename of Hessian input file
end

## [SyntaxOption] constraints @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
constraints

## [SyntaxParameter] "chignolin.pc" @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% pointcharges "chignolin.pc"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- block:7423ba74f93a4aac
- block:8b756fe2db814cfd
- section:fa28e27a49676496
- pattern:e8805ea217b62936
- option:d178923285d63e99
- param:6bd2bf0f50891ce2
- param:976100ed69c7a1a0: "chignolin.lj" | SyntaxParameter | 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: geom
- matched: geom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- block:7423ba74f93a4aac: % geom
- block:8b756fe2db814cfd: %geom

### Related alternatives

- section:fa28e27a49676496: Same-section syntax evidence
- pattern:e8805ea217b62936: %geom / InHessName Hessian input pattern
- param:6bd2bf0f50891ce2: "chignolin.pc"
- param:976100ed69c7a1a0: "chignolin.lj"

Sources:
{
  "citations": [
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "pattern:e8805ea217b62936"
    },
    {
      "uid": "option:d178923285d63e99"
    },
    {
      "uid": "param:6bd2bf0f50891ce2"
    },
    {
      "uid": "param:976100ed69c7a1a0",
      "name": "\"chignolin.lj\"",
      "kind": "SyntaxParameter",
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
    "source_count": 8,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 4
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "geom"
    ],
    "matched": [
      "geom"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. Thi
...CONTENT_TRUNCATED...
ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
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
  ],
  "related_evidence": [
    {
      "uid": "section:fa28e27a49676496",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:e8805ea217b62936",
      "name": "%geom / InHessName Hessian input pattern",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:6bd2bf0f50891ce2",
      "name": "\"chignolin.pc\"",
      "kind": "SyntaxParameter",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:976100ed69c7a1a0",
      "name": "\"chignolin.lj\"",
      "kind": "SyntaxParameter",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192106_1e0ac1e2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192106_1e0ac1e2/answer.md
Question: Scan internal coordinate dihedral constraint relaxed surface scan %geom Scan B 0 1 2 3 = value End number of steps syntax
Answer excerpt:
# ORCA manual KG answer

## Question

Scan internal coordinate dihedral constraint relaxed surface scan %geom Scan B 0 1 2 3 = value End number of steps syntax

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"

## [SyntaxPattern] %geom / InHessName Hessian input pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom
inhess Read # this command comes with:
InHessName "yourHessian.hess" # filename of Hessian input file
end

## [SyntaxOption] constraints @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
constraints

## [SyntaxParameter] "chignolin.pc" @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% pointcharges "chignolin.pc"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- block:7423ba74f93a4aac
- block:8b756fe2db814cfd
- section:fa28e27a49676496
- pattern:e8805ea217b62936
- option:d178923285d63e99
- param:6bd2bf0f50891ce2
- param:976100ed69c7a1a0: "chignolin.lj" | SyntaxParameter | 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: geom
- matched: geom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- block:7423ba74f93a4aac: % geom
- block:8b756fe2db814cfd: %geom

### Related alternatives

- section:fa28e27a49676496: Same-section syntax evidence
- pattern:e8805ea217b62936: %geom / InHessName Hessian input pattern
- param:6bd2bf0f50891ce2: "chignolin.pc"
- param:976100ed69c7a1a0: "chignolin.lj"

Sources:
{
  "citations": [
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "pattern:e8805ea217b62936"
    },
    {
      "uid": "option:d178923285d63e99"
    },
    {
      "uid": "param:6bd2bf0f50891ce2"
    },
    {
      "uid": "param:976100ed69c7a1a0",
      "name": "\"chignolin.lj\"",
      "kind": "SyntaxParameter",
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
    "source_count": 8,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 4
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "geom"
    ],
    "matched": [
      "geom"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. Thi
...CONTENT_TRUNCATED...
ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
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
  ],
  "related_evidence": [
    {
      "uid": "section:fa28e27a49676496",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:e8805ea217b62936",
      "name": "%geom / InHessName Hessian input pattern",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:6bd2bf0f50891ce2",
      "name": "\"chignolin.pc\"",
      "kind": "SyntaxParameter",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:976100ed69c7a1a0",
      "name": "\"chignolin.lj\"",
      "kind": "SyntaxParameter",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192602_e5a741e1/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192602_e5a741e1/answer.md
Question: relaxed surface scan along internal coordinate %geom Scan B 0 1 2 3 = 0, 180, 19 end constrained optimization syntax exact format
Answer excerpt:
# ORCA manual KG answer

## Question

relaxed surface scan along internal coordinate %geom Scan B 0 1 2 3 = 0, 180, 19 end constrained optimization syntax exact format

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"

## [SyntaxPattern] %geom / InHessName Hessian input pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom
inhess Read # this command comes with:
InHessName "yourHessian.hess" # filename of Hessian input file
end

## [SyntaxOption] constraints @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
constraints

## [SyntaxParameter] "chignolin.pc" @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% pointcharges "chignolin.pc"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- block:7423ba74f93a4aac
- block:8b756fe2db814cfd
- section:fa28e27a49676496
- pattern:e8805ea217b62936
- option:d178923285d63e99
- param:6bd2bf0f50891ce2
- param:976100ed69c7a1a0: "chignolin.lj" | SyntaxParameter | 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: geom
- matched: geom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- block:7423ba74f93a4aac: % geom
- block:8b756fe2db814cfd: %geom

### Related alternatives

- section:fa28e27a49676496: Same-section syntax evidence
- pattern:e8805ea217b62936: %geom / InHessName Hessian input pattern
- param:6bd2bf0f50891ce2: "chignolin.pc"
- param:976100ed69c7a1a0: "chignolin.lj"

Sources:
{
  "citations": [
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "pattern:e8805ea217b62936"
    },
    {
      "uid": "option:d178923285d63e99"
    },
    {
      "uid": "param:6bd2bf0f50891ce2"
    },
    {
      "uid": "param:976100ed69c7a1a0",
      "name": "\"chignolin.lj\"",
      "kind": "SyntaxParameter",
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
    "source_count": 8,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 4
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "geom"
    ],
    "matched": [
      "geom"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. Thi
...CONTENT_TRUNCATED...
ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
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
  ],
  "related_evidence": [
    {
      "uid": "section:fa28e27a49676496",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:e8805ea217b62936",
      "name": "%geom / InHessName Hessian input pattern",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:6bd2bf0f50891ce2",
      "name": "\"chignolin.pc\"",
      "kind": "SyntaxParameter",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:976100ed69c7a1a0",
      "name": "\"chignolin.lj\"",
      "kind": "SyntaxParameter",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192616_04a15f09/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192616_04a15f09/answer.md
Question: %geom Scan dihedral relaxed PES scan coordinate range start stop number of steps keyword syntax parameter definition
Answer excerpt:
# ORCA manual KG answer

## Question

%geom Scan dihedral relaxed PES scan coordinate range start stop number of steps keyword syntax parameter definition

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] PES @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
PES

## [Conceptual context] STEPS @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.8 Gradient extrapolation / ORCA_manual_6_1_0
STEPS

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

## [SyntaxOption] GFNUPHILL @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.10 Some general observations / ORCA_manual_6_1_0
use GFNUPHILL GFNFF to use the GFN-FF force-field PES during the uphill steps.

## [SyntaxOption] constraints @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
constraints

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:bb4e1313cdd8219f
- environmentvariable:fca3ffea65341764
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- option:e409255440f9eafa
- option:d178923285d63e99
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
- templatevar:3af1761562e6f585: potential energy surface (PES) | TemplateVariable | 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, pes, steps
- matched: geom, pes, steps
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- environmentvariable:bb4e1313cdd8219f: PES
- environmentvariable:fca3ffea65341764: STEPS
- option:e409255440f9eafa: GFNUPHILL

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:bb4e1313cdd8219f"
    },
    {
      "uid": "environmentvariable:fca3ffea65341764"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:e409255440f9eafa"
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
      "uid": "templatevar:3af1761562e6f585",
      "name": "potential energy surface (PES)",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / ORCA_manual_6_1_0"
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
      "pes",
      "steps"
    ],
    "matched": [
      "geom",
      "pes",
      "steps"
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
      "uid": "environmentvariable:bb4e1313cdd8219f",
      "name": "PES",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0",
      "matched_literals": [
        "pes"
      ]
    },
    {
      "uid": "environmentvariable:fca3ffea65341764",
      "name": "STEPS",
      "kind": "EnvironmentVariable",
      "source": "8 Workflows and Automatization / 8.4 Compound Examples / 8.4.8 Gradient extrapolation / ORCA_manual_6_1_0",
      "matched_literals": [
        "steps"
      ]
    },
    {
      "uid": "option:e409255440f9eafa",
      "name": "GFNUPHILL",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.10 Some general observations / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192618_2f51b3c2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_192618_2f51b3c2/answer.md
Question: geometry internal coordinate types B bond A angle D dihedral I improper torsion definition
Answer excerpt:
# ORCA manual KG answer

## Question

geometry internal coordinate types B bond A angle D dihedral I improper torsion definition

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[Concept] Internal coordinates @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0 | template=content_cross_section_bridge | path: Internal coordinates -[SUPPORTS]-> Monitor_Internals (Concept) [bridge] ; Monitor_Internals -[ASSOCIATED_WITH]-> angle (Concept) [bridge] | The non-Cartesian coordinate form used alongside Cartesian coordinates in the mixed coordinate input example. | path: Internal coordinates -[SUPPORTS]-> Monitor_Internals (Concept) [bridge] ; Monitor_Internals... | adaptive: expanded_to_second_hop | excerpt: In some cases it may be practical to define some atomic positions in Cartesian and some in internal coordinates. This can be achieved by specifying all...
[Concept] Internal coordinates @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0 | template=content_cross_section_bridge | path: Internal coordinates -[ALIAS_OF]-> internal (Concept) [bridge] ; internal -[PART_OF_SECTION]-> 2.2.5 Mixing internal and Cartesian coordinates (Concept) [bridge] | The non-Cartesian coordinate form used alongside Cartesian coordinates in the mixed coordinate input example. | path: Internal coordinates -[ALIAS_OF]-> internal (Concept) [bridge] ; internal -[PART_OF_SECTION]->... | adaptive: expanded_to_second_hop | excerpt: In some cases it may be practical to define some atomic positions in Cartesian and some in internal coordinates. This can be achieved by specifying all...
[Concept] Hessian value of an internal coordinate @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0 | template=content_cross_section_bridge |
...CONTENT_TRUNCATED...
mplate=content_cross_section_bridge | path: Hessian value of an internal coordinate -[REFINES]-> Furthermore, the internal coordinate, for which the diagonal Hessian value has to be calculat... (UseCase) [bridge] ; Furthermore, the internal coordinate, for which the diagonal Hessian value has to be calculat... -[SUITABLE_FOR]-> Hess_Internal exact diagonal Hessian specification for a scanned coordinate (ExampleTemplate) | A Hessian approximation where only the second derivative of one internal coordinate is calculated exactly, suitable for very local TS modes such as bond cleavage or bond formation. | path: Hessian value of an internal... | adaptive: expanded_to_second_hop | excerpt: If you provide a good estimate for the structure of the transition state (TS) structure, then you can find the respective transition state with the following...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:0878194652685c78
- concept:e20986a588fe9f4b
- concept:4301bbf6e0503a0b: Internal coordinate | Concept | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.3 ScanTS option / ORCA_manual_6_1_0
- concept:edbfe9d7a489ebb2: redundant internal coordinate system | Concept | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.3 Coordinate Systems for Optimizations / ORCA_manual_6_1_0
- concept:19531d1a80de6fe3: Monitor_Internals | Concept | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
- concept:d1efad72dc5b17dc: internal | Concept | 10 Architecture of ORCA / 10.2 The Architecture of ORCA / ORCA_manual_6_1_0
- usecase:f1fd2079897e03be: Furthermore, the internal coordinate, for which the diagonal Hessian value has to be calculat... | UseCase | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.3 ScanTS option / ORCA_manual_6_1_0
- concept:e56b70f5e02da1a3: Hess_Internal keyword | Concept | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.3 ScanTS option / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "concept:0878194652685c78"
    },
    {
      "uid": "concept:e20986a588fe9f4b"
    },
    {
      "uid": "concept:4301bbf6e0503a0b",
      "name": "Internal coordinate",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.3 ScanTS option / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:edbfe9d7a489ebb2",
      "name": "redundant internal coordinate system",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.3 Coordinate Systems for Optimizations / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:19531d1a80de6fe3",
      "name": "Monitor_Internals",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:d1efad72dc5b17dc",
      "name": "internal",
      "kind": "Concept",
      "source": "10 Architecture of ORCA / 10.2 The Architecture of ORCA / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:f1fd2079897e03be",
      "name": "Furthermore, the internal coordinate, for which the diagonal Hessian value has to be calculat...",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.3 ScanTS option / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:e56b70f5e02da1a3",
      "name": "Hess_Internal keyword",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.3 ScanTS option / ORCA_manual_6_1_0"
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
  }
}


## output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_193003_fd7af89c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_193003_fd7af89c/answer.md
Question: %geom Scan relaxed surface scan example input file B A D coordinate value range NSteps end block
Answer excerpt:
# ORCA manual KG answer

## Question

%geom Scan relaxed surface scan example input file B A D coordinate value range NSteps end block

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nsteps. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] Geometry scan specification @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
Code block line "%geom scan B 4 0 = 2.0, 1.0, 15 end end"

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxOption] end @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
end

## [SyntaxPattern] %geom / InHessName Hessian input pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom
inhess Read # this command comes with:
InHessName "yourHessian.hess" # filename of Hessian input file
end

## [SyntaxOption] %end @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
%end

## [SyntaxBlock] %...end input block @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0
one or more input blocks enclosed between an "%" sign and "end" that provide finer control over specific aspects of the calculation

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:e06eecdc5dc3d344
- block:7423ba74f93a4aac
- option:7f021a1415b86f2d
- pattern:e8805ea217b62936
- option:27a92721ceb171a0
- block:bad979c26a1d7880
- templatevar:a37f040bed058f3c: Scan range and step count | TemplateVariable | 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.3 Complex Example / ORCA_manual_6_1_0
- usecase:abe9117338e65524: Perform a multidimensional relaxed surface scan | UseCase | 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: geom, nsteps, end
- matched: geom, end
- missing: nsteps
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- option:27a92721ceb171a0: %end
- block:bad979c26a1d7880: %...end input block
- templatevar:a37f040bed058f3c: Scan range and step count

Sources:
{
  "citations": [
    {
      "uid": "pattern:e06eecdc5dc3d344"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:7f021a1415b86f2d"
    },
    {
      "uid": "pattern:e8805ea217b62936"
    },
    {
      "uid": "option:27a92721ceb171a0"
    },
    {
      "uid": "block:bad979c26a1d7880"
    },
    {
      "uid": "templatevar:a37f040bed058f3c",
      "name": "Scan range and step count",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.3 Complex Example / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:abe9117338e65524",
      "name": "Perform a multidimensional relaxed surface scan",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0"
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
      "geom",
      "nsteps",
      "end"
    ],
    "matched": [
      "geom",
      "end"
    ],
    "missing": [
      "nsteps"
    ],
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
      "uid": "option:27a92721ceb171a0",
      "name": "%end",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0",
      "matched_literals": [
        "end"
      ]
    },
    {
      "uid": "block:bad979c26a1d7880",
      "name": "%...end input block",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:a37f040bed058f3c",
      "name": "Scan range and step count",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.3 Complex Example / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_193005_ca6b0781/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_193005_ca6b0781/answer.md
Question: relaxed surface scan TSSCAN Scan keyword changeScanParam bonded atoms angle dihedral step number example
Answer excerpt:
# ORCA manual KG answer

## Question

relaxed surface scan TSSCAN Scan keyword changeScanParam bonded atoms angle dihedral step number example

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: changescanparam. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Relaxed surface scan @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
Consider, for example, the relaxed surface scan from section *Theory, where the methyl group is given first in an arbitrary Cartesian reference frame and then the water molecule is specified in internal coordinates

## [Conceptual context] transition state scan @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
Scan | Must include !ScanTS for transition state scan.

Related or per-literal evidence (must not be combined into the requested structure):

## [Concept] scan @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
scan

## [SyntaxPattern] scan_1D_1M_1P.cmp @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.5 Scan / ORCA_manual_6_1_0
Filename  scan\_1D\_1M\_1P.cmp

## [SyntaxPattern] simultaneous multidimensional scan input @ 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0
%geom
Scan B 0 1 = 3, 1, 15 end
Scan B 1 2 = 1, 3, 15 end
Simul_Scan true
end

## [SyntaxOption] scan @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
Code block line "%geom scan B 4 0 = 2.0, 1.0, 15 end end"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- workflow:79d318657e855358
- concept:cc1900d3074cadb3
- concept:53aefec08170b2eb
- pattern:bae95afcb49fb3ec
- pattern:4548fea5884222d1
- option:53aefec08170b2eb
- usecase:e731adfee32a9b98: Relaxed surface scan with mixed coordinate specification | UseCase | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
- usecase:461cb56155447854: Consider, for example, the relaxed surface scan from section *Theory*, where the methyl group... | UseCase | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tsscan, changescanparam, scan
- matched: scan, tsscan
- missing: changescanparam
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:53aefec08170b2eb: scan
- concept:cc1900d3074cadb3: transition state scan
- pattern:bae95afcb49fb3ec: scan_1D_1M_1P.cmp
- usecase:e731adfee32a9b98: Relaxed surface scan with mixed coordinate specification

Sources:
{
  "citations": [
    {
      "uid": "workflow:79d318657e855358"
    },
    {
      "uid": "concept:cc1900d3074cadb3"
    },
    {
      "uid": "concept:53aefec08170b2eb"
    },
    {
      "uid": "pattern:bae95afcb49fb3ec"
    },
    {
      "uid": "pattern:4548fea5884222d1"
    },
    {
      "uid": "option:53aefec08170b2eb"
    },
    {
      "uid": "usecase:e731adfee32a9b98",
      "name": "Relaxed surface scan with mixed coordinate specification",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:461cb56155447854",
      "name": "Consider, for example, the relaxed surface scan from section *Theory*, where the methyl group...",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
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
      "tsscan",
      "changescanparam",
      "scan"
    ],
    "matched": [
      "scan",
      "tsscan"
    ],
    "missing": [
      "changescanparam"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:53aefec08170b2eb",
      "name": "scan",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0",
      "matched_literals": [
        "scan"
      ]
    },
    {
      "uid": "concept:cc1900d3074cadb3",
      "name": "transition state scan",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "tsscan"
      ]
    },
    {
      "uid": "pattern:bae95afcb49fb3ec",
      "name": "scan_1D_1M_1P.cmp",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.4 Compound Examples / 8.4.5 Scan / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:e731adfee32a9b98",
      "name": "Relaxed surface scan with mixed coordinate specification",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_200938_52d4f13a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_032012_7db03262/artifacts/evidence/kg_queries/20260910_200938_52d4f13a/answer.md
Question: relaxed surface scan dihedral angle from 0 to 180 degrees, constraint optimization, Scan D syntax and step count
Answer excerpt:
# ORCA manual KG answer

## Question

relaxed surface scan dihedral angle from 0 to 180 degrees, constraint optimization, Scan D syntax and step count

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Nevertheless you do not need to calculate the full Hessian when starting such a calculation.: Nevertheless you do not need to calculate the full Hessian when starting such a calculation.
- [SyntaxCommand] numerical evaluation: "In other cases (e.g. CAS-SCF), the numerical evaluation is necessary."
- [TemplateVariable] relaxed surface scan: directly combine the TS optimization with the results of a relaxed surface scan
- [SyntaxPattern] relaxed surface scan: "directly combine the TS optimization with the results of a relaxed surface scan"
- [SyntaxCommand] analytic Hessian: "The best choice is analytic Hessian, available for HF, DFT and MP2."
- [SyntaxCommand] COPT: "you may try to use COPT (optimization in Cartesian coordinates)"
- [SyntaxCommand] InHess read: "use InHess read in order to improve convergence"
- [SyntaxCommand] Hybrid Hessian: "use the Hybrid Hessian as the initial Hessian"

## [SyntaxPattern] relaxed surface scan @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
"directly combine the TS optimization with the results of a relaxed surface scan"

## [SyntaxPattern] ****ORCA TERMINATED NORMALLY**** @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
"the ORCA output may still end with \"****ORCA TERMINATED NORMALLY****\""

## [SyntaxPattern] ***********************HURRAY******************** *** THE OPTIMIZATION HAS CONVERGED *** ************************************************* @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
"***********************HURRAY********************\n*** THE OPTIMIZATION HAS CONVERGED ***\n*************************************************"

## [SyntaxOption] Simul_Scan @ 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0
Simul_Scan true

## [SyntaxOption] D @ 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0
ORCA supports scans over bond lengths (B), bond angles (A), and dihedral angles (D).

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- section:78b2bb9a0e8c971f
- pattern:79d318657e855358
- pattern:73eee56efc958163
- pattern:3d858f0bc21e3d7f
- option:239c5d3a6fef1e1d
- option:8277e0910d750195
- pattern:767e2028956b4143: constraint entry: dihedral angle | SyntaxPattern | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.3 Coordinate Systems for Optimizations / ORCA_manual_6_1_0
- option:1d5d61315871bd3d: Density Relaxed | SyntaxOption | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "section:78b2bb9a0e8c971f"
    },
    {
      "uid": "pattern:79d318657e855358"
    },
    {
      "uid": "pattern:73eee56efc958163"
    },
    {
      "uid": "pattern:3d858f0bc21e3d7f"
    },
    {
      "uid": "option:239c5d3a6fef1e1d"
    },
    {
      "uid": "option:8277e0910d750195"
    },
    {
      "uid": "pattern:767e2028956b4143",
      "name": "constraint entry: dihedral angle",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.3 Coordinate Systems for Optimizations / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:1d5d61315871bd3d",
      "name": "Density Relaxed",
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
  }
}

