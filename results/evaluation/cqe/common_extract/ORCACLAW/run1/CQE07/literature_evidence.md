## output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/evidence/kg_queries/20260910_104442_0d41f6c1/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/evidence/kg_queries/20260910_104442_0d41f6c1/answer.md
Question: CASSCF relaxed surface scan (RelaScan) over a dihedral angle using %geom Scan with a constrained torsion, with CASSCF(4,4) nel norb settings
Answer excerpt:
# ORCA manual KG answer

## Question

CASSCF relaxed surface scan (RelaScan) over a dihedral angle using %geom Scan with a constrained torsion, with CASSCF(4,4) nel norb settings

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: relascan. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Diagnose whether an ORCA geometry optimization actually converged: do not rely on the presence of this line as an indicator of whether the geometry optimization is converged! Rather, one should instead rely on the fact that ... will generate the following output message ... While a successfully converged job will generate the following message instead
- [SyntaxCommand] numerical evaluation: "In other cases (e.g. CAS-SCF), the numerical evaluation is necessary."
- [TemplateVariable] relaxed surface scan: directly combine the TS optimization with the results of a relaxed surface scan
- [SyntaxPattern] relaxed surface scan: "directly combine the TS optimization with the results of a relaxed surface scan"
- [SyntaxCommand] analytic Hessian: "The best choice is analytic Hessian, available for HF, DFT and MP2."
- [SyntaxCommand] COPT: "you may try to use COPT (optimization in Cartesian coordinates)"
- [SyntaxCommand] InHess read: "use InHess read in order to improve convergence"
- [SyntaxCommand] Hybrid Hessian: "use the Hybri

## [SyntaxBlock] %casscf @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1
...CONTENT_TRUNCATED...
ts / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxPattern] %GEOM EnforceStrictConvergence FALSE END @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0
setting %GEOM EnforceStrictConvergence FALSE END

## [SyntaxPattern] relaxed surface scan @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
"directly combine the TS optimization with the results of a relaxed surface scan"

## [SyntaxOption] Density Relaxed @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
%MP2 Density Relaxed

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- section:78b2bb9a0e8c971f
- block:9f6a9d7dc5557e60
- block:8b756fe2db814cfd
- pattern:7152aa45b38c7172
- pattern:79d318657e855358
- option:1d5d61315871bd3d
- pattern:73eee56efc958163: ****ORCA TERMINATED NORMALLY**** | SyntaxPattern | 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
- pattern:3d858f0bc21e3d7f: ***********************HURRAY******************** *** THE OPTIMIZATION HAS CONVERGED *** ************************************************* | SyntaxPattern | 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: casscf, relascan, geom
- matched: geom, casscf
- missing: relascan
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:8b756fe2db814cfd: %geom
- block:9f6a9d7dc5557e60: %casscf
- pattern:79d318657e855358: relaxed surface scan
- section:78b2bb9a0e8c971f: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "section:78b2bb9a0e8c971f"
    },
    {
      "uid": "block:9f6a9d7dc5557e60"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "pattern:7152aa45b38c7172"
    },
    {
      "uid": "pattern:79d318657e855358"
    },
    {
      "uid": "option:1d5d61315871bd3d"
    },
    {
      "uid": "pattern:73eee56efc958163",
      "name": "****ORCA TERMINATED NORMALLY****",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:3d858f0bc21e3d7f",
      "name": "***********************HURRAY******************** *** THE OPTIMIZATION HAS CONVERGED *** *************************************************",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0"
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
      "casscf",
      "relascan",
      "geom"
    ],
    "matched": [
      "geom",
      "casscf"
    ],
    "missing": [
      "relascan"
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
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0",
      "matched_literals": [
        "casscf"
      ]
    },
    {
      "uid": "pattern:79d318657e855358",
      "name": "relaxed surface scan",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:78b2bb9a0e8c971f",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/evidence/kg_queries/20260910_104450_999e3c17/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/evidence/kg_queries/20260910_104450_999e3c17/answer.md
Question: geometry optimization Scan constrained dihedral torsion angle syntax %geom Scan B 0 1 2 3 = 180, 0, 13 end for relaxed potential energy surface scan
Answer excerpt:
# ORCA manual KG answer

## Question

geometry optimization Scan constrained dihedral torsion angle syntax %geom Scan B 0 1 2 3 = 180, 0, 13 end for relaxed potential energy surface scan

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


## output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/evidence/kg_queries/20260910_104706_aded1b56/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/evidence/kg_queries/20260910_104706_aded1b56/answer.md
Question: relaxed surface scan %geom Scan B 0 1 2 3 = 180, 0, 19 end constrained dihedral torsion relaxed scan syntax
Answer excerpt:
# ORCA manual KG answer

## Question

relaxed surface scan %geom Scan B 0 1 2 3 = 180, 0, 19 end constrained dihedral torsion relaxed scan syntax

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


## output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/evidence/kg_queries/20260910_105007_370fcb87/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_184410_13367baf/artifacts/evidence/kg_queries/20260910_105007_370fcb87/answer.md
Question: relaxed surface scan requires Opt keyword with %geom Scan; how to run a constrained dihedral relaxed scan
Answer excerpt:
# ORCA manual KG answer

## Question

relaxed surface scan requires Opt keyword with %geom Scan; how to run a constrained dihedral relaxed scan

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] OPT @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0
OPT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] QM/MM optimization through the pDynamo interface: After successful completion of the ORCA optimization run, the information will be relayed back the pDynamo library, which will report the total QM/MM energy of the system.
- [SyntaxBlock] % geom: % geom
- [SyntaxOption] constraints: constraints
- [SyntaxCommand] QCModelORCA: qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxPattern] ! opt %geom inhess read inhessname "h2o.hess" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258 0.000000 * @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.7 Printing Hessian in Internal Coordinates / ORC
...CONTENT_TRUNCATED...
ternalHess true
end
*xyz 0 1
O 0.000000 0.000000 0.000000
H 0.968700 0.000000 0.000000
H -0.233013 0.940258 0.000000
*
```

## [SyntaxCommand] ! def2-svp OPT @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.6 Constant External Force - Mechanochemistry / ORCA_manual_6_1_0
```\n! def2-svp OPT\n%geom\nPOTENTIALS\n{ C 2 3 4.0 }\nend\nend\n* xyz 0 1\nO 0.73020 -0.07940 -0.00000\nO -0.73020 0.07940 -0.00000\nH 1.21670 0.75630 0.00000\nH -1.21670 -0.75630 0.00000\n*\n```

## [SyntaxOption] InHessName @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.8 Using model Hessian from previous calculations / ORCA_manual_6_1_0
InHessName "basename.carthess"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:4d29ea5f748c4cfd
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- pattern:47456cce42a26868
- command:1dc133a6034ee960
- option:887067b0471df025
- option:d178923285d63e99: constraints | SyntaxOption | 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, opt
- matched: opt, geom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- environmentvariable:4d29ea5f748c4cfd: OPT
- pattern:47456cce42a26868: ! opt %geom inhess read inhessname "h2o.hess" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258
- section:fa28e27a49676496: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:4d29ea5f748c4cfd"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "pattern:47456cce42a26868"
    },
    {
      "uid": "command:1dc133a6034ee960"
    },
    {
      "uid": "option:887067b0471df025"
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
      "opt"
    ],
    "matched": [
      "opt",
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
      "uid": "environmentvariable:4d29ea5f748c4cfd",
      "name": "OPT",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0",
      "matched_literals": [
        "opt"
      ]
    },
    {
      "uid": "pattern:47456cce42a26868",
      "name": "! opt %geom inhess read inhessname \"h2o.hess\" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.7 Printing Hessian in Internal Coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:fa28e27a49676496",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}

