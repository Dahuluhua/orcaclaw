## output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/evidence/kg_queries/20260910_152155_237db282/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/evidence/kg_queries/20260910_152155_237db282/answer.md
Question: How to specify deuterium isotope mass in an ORCA geometry optimization and frequency calculation? Does ORCA use default atomic isotope masses from the periodic table, and how do I set a specific isotope like deuterium mass=2 for a frequency calculation?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify deuterium isotope mass in an ORCA geometry optimization and frequency calculation? Does ORCA use default atomic isotope masses from the periodic table, and how do I set a specific isotope like deuterium mass=2 for a frequency calculation?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[UseCase] isotope shift prediction and custom mass adjustment @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0 | template=head_only | Use orca_vib with manual edits to the .hess file to predict isotope shifts or apply custom atomic mass adjustments. | source excerpt: orca\_vib is a small "standalone" program for performing vibrational analyses. It... | adaptive: fallback_evidence_neighbors | excerpt: orca\_vib is a small "standalone" program for performing vibrational analyses. It gives users control over parameters such as atomic masses, which influence...
[TemplateVariable] isotope_assignment @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0 | template=head_only | Isotopic mass or isotope specification applied to selected nuclei. | source excerpt: All properties tied to a given nucleus in the molecule (NMR shielding, hyperfine coupling, quadrupolar coupling) share a common... | adaptive: fallback_evidence_neighbors | excerpt: All properties tied to a given nucleus in the molecule (NMR shielding, hyperfine coupling, quadrupolar coupling) share a common input syntax. This syntax...
[UseCase] predict isotope shifts from an existing Hessian @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0 | template=content_cross_section_bridge | path: predict isotope shifts from an existing Hessian -[ALIAS_OF]-> isotope shift predictions (UseCase) [bridge] ; isotope shift predictions -[SUPPORTS]-> .hess file (FileType) [bridge] | Use an already calculated Hessian, edit atomic masses in the .hess file, and run orca_vib to obtain isotope-shifted vibrational frequencies without recalculating the Hessian. | path: predict isotope shifts from an... | adaptive: expanded_to_second_hop | excerpt: The calculated isotope shifts greatly aid in the identification of vibrations, the interpretation of experiments, and the assessment of the reliability of...
[SyntaxCommand] orca @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0 | template=generic_content | path: orca -[ALIAS_OF]-> ORCA (Program) [bridge] ; ORCA -[REFINES]-> ADFT in ORCA (Concept) [bridge] | ORCA command-line executable used to run a calculation. | path: orca -[ALIAS_OF]-> ORCA (Program) [bridge] ; ORCA -[REFINES]-> ADFT in ORCA (Concept) [bridge] | source excerpt: After *setting up ORCA correctly*, you... | adaptive: expanded_to_second_hop | excerpt: After *setting up ORCA correctly*, you are ready to perform your first calculation with ORCA! Here, we will exemplarily compute the energy of a water...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- usecase:cb8b756e8ae18005
- templatevar:fca934d0cabb8987
- usecase:2b56d1454db45849
- command:a753c3945400cd54
- program:a753c3945400cd54: ORCA | Program | 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0
- recommendation:d6488d0964249e56: Call serial ORCA with full path | Recommendation | 2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / ORCA_manual_6_1_0
- warning:92a169c2cb790b8a: Restart geometry must be identical | Warning | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
- concept:20858d5730222103: atomic weights | Concept | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "usecase:cb8b756e8ae18005"
    },
    {
      "uid": "templatevar:fca934d0cabb8987"
    },
    {
      "uid": "usecase:2b56d1454db45849"
    },
    {
      "uid": "command:a753c3945400cd54"
    },
    {
      "uid": "program:a753c3945400cd54",
      "name": "ORCA",
      "kind": "Program",
      "source": "1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0"
    },
    {
      "uid": "recommendation:d6488d0964249e56",
      "name": "Call serial ORCA with full path",
      "kind": "Recommendation",
      "source": "2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / ORCA_manual_6_1_0"
    },
    {
      "uid": "warning:92a169c2cb790b8a",
      "name": "Restart geometry must be identical",
      "kind": "Warning",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:20858d5730222103",
      "name": "atomic weights",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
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
  }
}


## output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/evidence/kg_queries/20260910_152204_b1035555/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_model_sn1_20260910_232146_1dc1911e/artifacts/evidence/kg_queries/20260910_152204_b1035555/answer.md
Question: For a vibrational frequency calculation, does ORCA use the atomic Mass field read from the geometry block (e.g. a Mass keyword line in the * xyz block) to compute zero-point vibrational energy and thermodynamic corrections? How do I specify a deuterium atom mass of 2.0141 in the xyz geometry input?
Answer excerpt:
# ORCA manual KG answer

## Question

For a vibrational frequency calculation, does ORCA use the atomic Mass field read from the geometry block (e.g. a Mass keyword line in the * xyz block) to compute zero-point vibrational energy and thermodynamic corrections? How do I specify a deuterium atom mass of 2.0141 in the xyz geometry input?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] geometry @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0
geometry

## [Conceptual context] MASS @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.8 Example_ Symmetry / ORCA_manual_6_1_0
MASS

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] *xyz coordinate block @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
```\n*xyz 0 1\nO ...\n*\n```

## [SyntaxBlock] *xyz @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
using the *xyz coordinate syntax

## [SyntaxParameter] 12.0 @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
C -0.00000000 -0.00000000 -1.14131773 M=12.0

## [SyntaxParameter] Geometry @ 9 Utilities and Visualization / 9.4 Property File / 9.4.2 JSON Format / ORCA_manual_6_1_0
{
"Geometry": {
"Coordinates": {

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:ed7daeb157cd9b31
- environmentvariable:d90ccffa01275a7a
- pattern:0ae5c6d3ff85f671
- block:82363d0e41b92717
- param:195863009ffa903e
- param:ed7daeb157cd9b31
- block:4b12deca195336e3: * xyz | SyntaxBlock | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.7 Implicit Solvation in Coupled-Cluster Methods / ORCA_manual_6_1_0
- concept:f69c72ca9c676e7a: 4.1 Geometry Optimizations | Concept | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.11 Optimization FAQs / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geometry, mass, xyz
- matched: geometry, mass, xyz
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:82363d0e41b92717: *xyz
- concept:ed7daeb157cd9b31: geometry
- environmentvariable:d90ccffa01275a7a: MASS
- param:195863009ffa903e: 12.0

Sources:
{
  "citations": [
    {
      "uid": "concept:ed7daeb157cd9b31"
    },
    {
      "uid": "environmentvariable:d90ccffa01275a7a"
    },
    {
      "uid": "pattern:0ae5c6d3ff85f671"
    },
    {
      "uid": "block:82363d0e41b92717"
    },
    {
      "uid": "param:195863009ffa903e"
    },
    {
      "uid": "param:ed7daeb157cd9b31"
    },
    {
      "uid": "block:4b12deca195336e3",
      "name": "* xyz",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.7 Implicit Solvation in Coupled-Cluster Methods / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:f69c72ca9c676e7a",
      "name": "4.1 Geometry Optimizations",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.11 Optimization FAQs / ORCA_manual_6_1_0"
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
      "geometry",
      "mass",
      "xyz"
    ],
    "matched": [
      "geometry",
      "mass",
      "xyz"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:82363d0e41b92717",
      "name": "*xyz",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0",
      "matched_literals": [
        "xyz"
      ]
    },
    {
      "uid": "concept:ed7daeb157cd9b31",
      "name": "geometry",
      "kind": "Concept",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0",
      "matched_literals": [
        "geometry"
      ]
    },
    {
      "uid": "environmentvariable:d90ccffa01275a7a",
      "name": "MASS",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.8 Example_ Symmetry / ORCA_manual_6_1_0",
      "matched_literals": [
        "mass"
      ]
    },
    {
      "uid": "param:195863009ffa903e",
      "name": "12.0",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    }
  ]
}

