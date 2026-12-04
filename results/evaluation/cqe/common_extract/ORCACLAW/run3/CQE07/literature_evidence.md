## output/candidate_run_butadiene_20260910_230212_8ca6b2d9/artifacts/evidence/kg_queries/20260910_150312_37c7b51e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_230212_8ca6b2d9/artifacts/evidence/kg_queries/20260910_150312_37c7b51e/answer.md
Question: How to perform a relaxed surface scan (freezing a specific internal coordinate / dihedral and optimizing the rest) in ORCA 6.0 with CASSCF, including the %geom Scan syntax and constraint options
Answer excerpt:
# ORCA manual KG answer

## Question

How to perform a relaxed surface scan (freezing a specific internal coordinate / dihedral and optimizing the rest) in ORCA 6.0 with CASSCF, including the %geom Scan syntax and constraint options

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] QM/MM optimization through the pDynamo interface: After successful completion of the ORCA optimization run, the information will be relayed back the pDynamo library, which will report the total QM/MM energy of the system.
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"

## [SyntaxBlock] %casscf @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
%casscf nel 2 norb 2 mult 1 nroots 1 TrafoStep RI end

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxCommand] *Constraint* @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.3 Changes in ORCA 4.1 (Dec 2018) / ORCA_manual_6_1_0
Molecular dynamics simulation can now use Cartesian, distance, angle, and dihedral angle constraints. These are managed with the *Constraint* command.

## [SyntaxOption] constraints @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
constraints

## [SyntaxPattern] constraint entry: cartesian coordinate @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.3 Coordinate Systems for Optimizations / ORCA_manual_6_1_0
Constraining cartesian coordinates : { C N1 C }

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:db4956d643d590c1
- section:fa28e27a49676496
- block:9f6a9d7dc5557e60
- block:7423ba74f93a4aac
- command:0cf3cf5b4e956d11
- option:d178923285d63e99
- pattern:676c66e4f0f597f4
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: casscf, geom, constraint
- matched: geom, constraint, casscf
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- command:0cf3cf5b4e956d11: *Constraint*
- block:9f6a9d7dc5557e60: %casscf
- pattern:676c66e4f0f597f4: constraint entry: cartesian coordinate

Sources:
{
  "citations": [
    {
      "uid": "concept:db4956d643d590c1"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:9f6a9d7dc5557e60"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "command:0cf3cf5b4e956d11"
    },
    {
      "uid": "option:d178923285d63e99"
    },
    {
      "uid": "pattern:676c66e4f0f597f4"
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
  "version_evidence": [
    {
      "uid": "concept:db4956d643d590c1",
      "statement": "Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:",
      "name": "ORCA 6.1",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.19 CASSCF and DFT / ORCA_manual_6_1_0",
      "version_fields": []
    }
  ],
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
      "casscf",
...CONTENT_TRUNCATED...
": [
      "geom",
      "constraint",
      "casscf"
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
      "uid": "command:0cf3cf5b4e956d11",
      "name": "*Constraint*",
      "kind": "SyntaxCommand",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.3 Changes in ORCA 4.1 (Dec 2018) / ORCA_manual_6_1_0",
      "matched_literals": [
        "constraint"
      ]
    },
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0",
      "matched_literals": [
        "casscf"
      ]
    },
    {
      "uid": "pattern:676c66e4f0f597f4",
      "name": "constraint entry: cartesian coordinate",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.3 Coordinate Systems for Optimizations / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260910_230212_8ca6b2d9/artifacts/evidence/kg_queries/20260910_150322_d64ea6dd/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_230212_8ca6b2d9/artifacts/evidence/kg_queries/20260910_150322_d64ea6dd/answer.md
Question: surface scan relaxed optimized surface scan with Scan { D 0 1 2 3 = 0, 180, 25 } End and Opt option, using %geom with a scan block for a dihedral coordinate
Answer excerpt:
# ORCA manual KG answer

## Question

surface scan relaxed optimized surface scan with Scan { D 0 1 2 3 = 0, 180, 25 } End and Opt option, using %geom with a scan block for a dihedral coordinate

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] OPT @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0
OPT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] Geometry scan specification @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
Code block line "%geom scan B 4 0 = 2.0, 1.0, 15 end end"

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxCommand] ! Opt @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.1 Run Types / ORCA_manual_6_1_0
The type of calculation to be performed can be chosen via the simple input – for example, ! Opt – or via the RunTyp variable in %method:

## [SyntaxPattern] geometry scan computation sequence @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.4 Defining Geometry Parameters and Scanning Potential Energy Surfaces / ORCA_manual_6_1_0
(a) incrementing the value of the parameter to be scanned (b) evaluating the functions that assign values to parameters, and (c) evaluating functions that assign values to geometrical variables

## [SyntaxPattern] %GEOM EnforceStrictConvergence FALSE END @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0
setting %GEOM EnforceStrictConvergence FALSE END

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:4d29ea5f748c4cfd
- pattern:e06eecdc5dc3d344
- block:8b756fe2db814cfd
- command:7a9bb82ff23c9754
- pattern:7d9a69df98900b73
- pattern:7152aa45b38c7172
- option:53aefec08170b2eb: scan | SyntaxOption | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
- templatevar:53aefec08170b2eb: Scan | TemplateVariable | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, opt, scan
- matched: scan, opt, geom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:53aefec08170b2eb: scan
- block:8b756fe2db814cfd: %geom
- environmentvariable:4d29ea5f748c4cfd: OPT
- command:7a9bb82ff23c9754: ! Opt

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:4d29ea5f748c4cfd"
    },
    {
      "uid": "pattern:e06eecdc5dc3d344"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "command:7a9bb82ff23c9754"
    },
    {
      "uid": "pattern:7d9a69df98900b73"
    },
    {
      "uid": "pattern:7152aa45b38c7172"
    },
    {
      "uid": "option:53aefec08170b2eb",
      "name": "scan",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:53aefec08170b2eb",
      "name": "Scan",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0"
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
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "geom",
      "opt",
      "scan"
    ],
    "matched": [
      "scan",
      "opt",
      "geom"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:53aefec08170b2eb",
      "name": "scan",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0",
      "matched_literals": [
        "scan"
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
      "uid": "environmentvariable:4d29ea5f748c4cfd",
      "name": "OPT",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0",
      "matched_literals": [
        "opt"
      ]
    },
    {
      "uid": "command:7a9bb82ff23c9754",
      "name": "! Opt",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.1 Run Types / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260910_230212_8ca6b2d9/artifacts/evidence/kg_queries/20260910_150825_559b7c82/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_230212_8ca6b2d9/artifacts/evidence/kg_queries/20260910_150825_559b7c82/answer.md
Question: What run type keyword is required to run a %geom Scan relaxed surface scan? Does a scan require Opt, and what is the exact Scan block syntax with a dihedral like D 0 1 2 3 = 0, 180, 36, and do scan atom indices use 0-based numbering?
Answer excerpt:
# ORCA manual KG answer

## Question

What run type keyword is required to run a %geom Scan relaxed surface scan? Does a scan require Opt, and what is the exact Scan block syntax with a dihedral like D 0 1 2 3 = 0, 180, 36, and do scan atom indices use 0-based numbering?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: type. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] 0.500000: while for atoms three bonds apart depends on the type of force field, and in this case is 0.5
- [SyntaxCommand] QCModelORCA: qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxOption] scan @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
Code block line "%geom scan B 4 0 = 2.0, 1.0, 15 end end"

## [SyntaxPattern] { C 2 3 4.0 } @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.6 Constant External Force - Mechanochemistry / ORCA_manual_6_1_0
The potential
...CONTENT_TRUNCATED...
.```\n! def2-svp OPT\n%geom\nPOTENTIALS\n{ C 2 3 4.0 }\nend\nend\n* xyz 0 1\nO 0.73020 -0.07940 -0.00000\nO -0.73020 0.07940 -0.00000\nH 1.21670 0.75630 0.00000\nH -1.21670 -0.75630 -0.00000\n*\n```

## [SyntaxPattern] simultaneous multidimensional scan input @ 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0
%geom
Scan B 0 1 = 3, 1, 15 end
Scan B 1 2 = 1, 3, 15 end
Simul_Scan true
end

## [SyntaxPattern] geometry scan computation sequence @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.4 Defining Geometry Parameters and Scanning Potential Energy Surfaces / ORCA_manual_6_1_0
(a) incrementing the value of the parameter to be scanned (b) evaluating the functions that assign values to parameters, and (c) evaluating functions that assign values to geometrical variables

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:fa28e27a49676496
- block:7423ba74f93a4aac
- option:53aefec08170b2eb
- pattern:dbeb46de1e3951be
- pattern:4548fea5884222d1
- pattern:7d9a69df98900b73
- option:d178923285d63e99: constraints | SyntaxOption | 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: geom, type, scan
- matched: scan, geom
- missing: type
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- option:53aefec08170b2eb: scan
- pattern:dbeb46de1e3951be: { C 2 3 4.0 }
- pattern:4548fea5884222d1: simultaneous multidimensional scan input

Sources:
{
  "citations": [
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:53aefec08170b2eb"
    },
    {
      "uid": "pattern:dbeb46de1e3951be"
    },
    {
      "uid": "pattern:4548fea5884222d1"
    },
    {
      "uid": "pattern:7d9a69df98900b73"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "geom",
      "type",
      "scan"
    ],
    "matched": [
      "scan",
      "geom"
    ],
    "missing": [
      "type"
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
      "uid": "option:53aefec08170b2eb",
      "name": "scan",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0",
      "matched_literals": [
        "scan"
      ]
    },
    {
      "uid": "pattern:dbeb46de1e3951be",
      "name": "{ C 2 3 4.0 }",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.6 Constant External Force - Mechanochemistry / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:4548fea5884222d1",
      "name": "simultaneous multidimensional scan input",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0"
    }
  ]
}

