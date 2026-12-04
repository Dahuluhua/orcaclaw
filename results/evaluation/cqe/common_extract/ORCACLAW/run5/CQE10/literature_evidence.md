## output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194008_16f273cc/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194008_16f273cc/answer.md
Question: How to run a geometry optimization and frequency calculation with HF/6-31G(d) to obtain Gibbs free energy (thermal corrections, zero point energy) using the ! Opt Freq keyword, and how are isotopes/deuterium mass specified for atoms in the input?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a geometry optimization and frequency calculation with HF/6-31G(d) to obtain Gibbs free energy (thermal corrections, zero point energy) using the ! Opt Freq keyword, and how are isotopes/deuterium mass specified for atoms in the input?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] FREQ @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
FREQ

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] !HF @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
This choice is controlled via the simple input, e.g. !HF

## [SyntaxPattern] 631GD @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0
TABLE[Parametrized basis set | Definition | HF | DFT] :: 6-31G(d) | 631GD | yes | yes

## [SyntaxPattern] ! OPT FREQ RHF STO-3G ; *xyz 0 1 ; C | 0.000000 | 0.000000 | -0.533905 @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.7 Animation of Vibrational Modes / ORCA_manual_6_1_0
TABLE[calculation on H2CO:] :: ! OPT FREQ RHF STO-3G ; *xyz 0 1 ; C | 0.000000 | 0.000000 | -0.533905

## [TemplateVariable] HF @ 1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0
! HF DEF2-SVP

## [SyntaxCommand] ! HF pcSseg-1 Mass2016 Bohrs @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
```\n! HF pcSseg-1 Mass2016 Bohrs\n*xyz 0 1\n...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 16
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:b0038f6cab2d16eb
- command:6f2eb2e74e3c691b
- pattern:6b0eceb9269fae5e
- pattern:a2daa09f2efbd213
- templatevar:ff4827739b75d73e
- command:4509dd8d760bcf9f
- option:bd3b54e0ba6d56da: 6-31G | SyntaxOption | 5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.2 Running SINGLE__ANISO Calculations / ORCA_manual_6_1_0
- command:68d090c3b5271011: ! RHF cc-PVDZ VeryTightSCF PModel | SyntaxCommand | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: hf, 631gd, freq
- matched: 631gd, freq, hf
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- pattern:6b0eceb9269fae5e: 631GD
- command:6f2eb2e74e3c691b: !HF
- environmentvariable:b0038f6cab2d16eb: FREQ
- option:bd3b54e0ba6d56da: 6-31G

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:b0038f6cab2d16eb"
    },
    {
      "uid": "command:6f2eb2e74e3c691b"
    },
    {
      "uid": "pattern:6b0eceb9269fae5e"
    },
    {
      "uid": "pattern:a2daa09f2efbd213"
    },
    {
      "uid": "templatevar:ff4827739b75d73e"
    },
    {
      "uid": "command:4509dd8d760bcf9f"
    },
    {
      "uid": "option:bd3b54e0ba6d56da",
      "name": "6-31G",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.2 Running SINGLE__ANISO Calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:68d090c3b5271011",
      "name": "! RHF cc-PVDZ VeryTightSCF PModel",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 16,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "hf",
      "631gd",
      "freq"
    ],
    "matched": [
      "631gd",
      "freq",
      "hf"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "pattern:6b0eceb9269fae5e",
      "name": "631GD",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "631gd"
      ]
    },
    {
      "uid": "command:6f2eb2e74e3c691b",
      "name": "!HF",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0",
      "matched_literals": [
        "hf"
      ]
    },
    {
      "uid": "environmentvariable:b0038f6cab2d16eb",
      "name": "FREQ",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "freq"
      ]
    },
    {
      "uid": "option:bd3b54e0ba6d56da",
      "name": "6-31G",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.2 Running SINGLE__ANISO Calculations / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194157_25f52db8/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194157_25f52db8/answer.md
Question: How to specify an isotope mass for individual atoms (e.g. deuterium mass 2.014) in the input geometry, using the atom mass suffix in the xyz coordinate block or the %coords block, for a frequency calculation that needs correct isotope masses?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify an isotope mass for individual atoms (e.g. deuterium mass 2.014) in the input geometry, using the atom mass suffix in the xyz coordinate block or the %coords block, for a frequency calculation that needs correct isotope masses?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] COORDS @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
COORDS

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Import JSON data into ORCA as an orbital file: Some information like geometry, basis set and Molecular orbitals stored in the json format written by orca_2json can be used to create a new gbw-file to be specified as an orbital file in the orca input.
- [SyntaxOption] CoordinateUnits: "CoordinateUnits": "Angs"
- [SyntaxOption] Coords: "Coords": [0.0,0.0,0.0]
- [SyntaxOption] Coefficients: "Coefficients": [0.1543289707029839,0.5353281424384732,0.44463454202535485]
- [SyntaxOption] Exponents: "Exponents": [3.42525091,0.62391373,0.1688554]
- [SyntaxOption] NuclearCharge: "NuclearCharge": 1.0
- [SyntaxCommand] orca_2json filename.json -gbw: running then the command orca_2json filename.json -gbw should create a gbw file that ORCA can read.

## [SyntaxOption] Coords @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
"Coords": [0.0,0.0,0.0]

## [SyntaxBlock] %coords @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0
the specification of the coordinates, total charge, and spin multiplicity for the system, either with a %coords block

## [SyntaxBlock] [COORDS] ... [END] @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
Missing geometry:  
You must have a [COORDS] ... [END] block in your input

## [SyntaxParameter] Atom2 x2 y2 z2 @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.1 Reading coordinates from the input file / ORCA_manual_6_1_0
Atom2 x2 y2 z2

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:fb1b8c2e2fd04e6d
- section:1a5de055736c16a6
- option:fb1b8c2e2fd04e6d
- block:1c790099e03a8655
- block:9bc2ef509436fda8
- param:2eaa5de87d88451d
- concept:f5d7aa3ba4929cc1: coordinate | Concept | 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0
- usecase:cb8b756e8ae18005: isotope shift prediction and custom mass adjustment | UseCase | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: coords, coordinate
- matched: coords, coordinate
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:f5d7aa3ba4929cc1: coordinate
- environmentvariable:fb1b8c2e2fd04e6d: COORDS
- option:fb1b8c2e2fd04e6d: Coords
- block:9bc2ef509436fda8: [COORDS] ... [END]

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:fb1b8c2e2fd04e6d"
    },
    {
      "uid": "section:1a5de055736c16a6"
    },
    {
      "uid": "option:fb1b8c2e2fd04e6d"
    },
    {
      "uid": "block:1c790099e03a8655"
    },
    {
      "uid": "block:9bc2ef509436fda8"
    },
    {
      "uid": "param:2eaa5de87d88451d"
    },
    {
      "uid": "concept:f5d7aa3ba4929cc1",
      "name": "coordinate",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:cb8b756e8ae18005",
      "name": "isotope shift prediction and custom mass adjustment",
      "kind": "UseCase",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0"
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
      "coords",
      "coordinate"
    ],
    "matched": [
      "coords",
      "coordinate"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:f5d7aa3ba4929cc1",
      "name": "coordinate",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0",
      "matched_literals": [
        "coordinate"
      ]
    },
    {
      "uid": "environmentvariable:fb1b8c2e2fd04e6d",
      "name": "COORDS",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0",
      "matched_literals": [
        "coords"
      ]
    },
    {
      "uid": "option:fb1b8c2e2fd04e6d",
      "name": "Coords",
      "kind": "SyntaxOption",
      "source": "9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:9bc2ef509436fda8",
      "name": "[COORDS] ... [END]",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194214_b7b896d4/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194214_b7b896d4/answer.md
Question: In the XYZ coordinate block, how to append an isotope mass to an atom symbol to specify deuterium, e.g. writing "H" with mass 2 using the syntax where the atom type includes the isotope mass in parentheses or the special element label for deuterium?
Answer excerpt:
# ORCA manual KG answer

## Question

In the XYZ coordinate block, how to append an isotope mass to an atom symbol to specify deuterium, e.g. writing "H" with mass 2 using the syntax where the atom type includes the isotope mass in parentheses or the special element label for deuterium?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: coordinate. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxBlock] *xyz @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
using the *xyz coordinate syntax

## [SyntaxPattern] *xyz coordinate block @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
```\n*xyz 0 1\nO ...\n*\n```

## [SyntaxPattern] * xyz / *xyz / *xyzfile @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
ORCA-specific extraction priorities: 1. Preserve explicit ORCA input language: simple-input keyword lines beginning with !, input blocks beginning with %, nested sub-blocks, single-variable pseudo-blocks such as %maxcore / %moinp style assignments, coordinate forms such as * xyz / *xyz / *xyzfile, and command-line invocations.

## [SyntaxPattern] * xyz charge multiplicity @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
coordinate input forms such as * xyz charge mult, *xyz, *xyzfile

## [SyntaxBlock] * xyz @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.7 Implicit Solvation in Coupled-Cluster Methods / ORCA_manual_6_1_0
Code block: `* xyz 0 1 O ... H ... H ... *`

## [SyntaxBlock] *XYZ 0 1 @ 1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0
An example, using Hartee-Fock theory and a def2-SVP basis set for the neutral, singlet dihydrogen molecule looks like this:

``` 
! HF DEF2-SVP
*XYZ 0 1
H 0 0 0
H 0.74 0 0
*
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- block:82363d0e41b92717
- pattern:0ae5c6d3ff85f671
- pattern:f6239ebefcd2bda3
- pattern:58ef1fff1aab095f
- block:4b12deca195336e3
- block:4a44f654f9e726ad
- pattern:6a43104de5966c68: O -0.00000000 -0.00000000 1.13863731 M=16.999131 | SyntaxPattern | 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
- pattern:5e83d9693729acc3: * int 0 2 | SyntaxPattern | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: xyz, coordinate
- matched: xyz
- missing: coordinate
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:82363d0e41b92717: *xyz
- pattern:0ae5c6d3ff85f671: *xyz coordinate block
- pattern:f6239ebefcd2bda3: * xyz / *xyz / *xyzfile
- pattern:58ef1fff1aab095f: * xyz charge multiplicity

Sources:
{
  "citations": [
    {
      "uid": "block:82363d0e41b92717"
    },
    {
      "uid": "pattern:0ae5c6d3ff85f671"
    },
    {
      "uid": "pattern:f6239ebefcd2bda3"
    },
    {
      "uid": "pattern:58ef1fff1aab095f"
    },
    {
      "uid": "block:4b12deca195336e3"
    },
    {
      "uid": "block:4a44f654f9e726ad"
    },
    {
      "uid": "pattern:6a43104de5966c68",
      "name": "O -0.00000000 -0.00000000 1.13863731 M=16.999131",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:5e83d9693729acc3",
      "name": "* int 0 2",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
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
      "xyz",
      "coordinate"
    ],
    "matched": [
      "xyz"
    ],
    "missing": [
      "coordinate"
    ],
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
      "uid": "pattern:0ae5c6d3ff85f671",
      "name": "*xyz coordinate block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:f6239ebefcd2bda3",
      "name": "* xyz / *xyz / *xyzfile",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:58ef1fff1aab095f",
      "name": "* xyz charge multiplicity",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194215_1749f135/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194215_1749f135/answer.md
Question: How does ORCA specify non-default isotope masses for a frequency calculation, using the "M" flag or isotope mass appended to the element in the coordinate line, and what is the exact format of the atom line when a custom isotope mass is given?
Answer excerpt:
# ORCA manual KG answer

## Question

How does ORCA specify non-default isotope masses for a frequency calculation, using the "M" flag or isotope mass appended to the element in the coordinate line, and what is the exact format of the atom line when a custom isotope mass is given?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[UseCase] isotope shift prediction and custom mass adjustment @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0 | template=head_only | Use orca_vib with manual edits to the .hess file to predict isotope shifts or apply custom atomic mass adjustments. | source excerpt: orca\_vib is a small "standalone" program for performing vibrational analyses. It... | adaptive: fallback_evidence_neighbors | excerpt: orca\_vib is a small "standalone" program for performing vibrational analyses. It gives users control over parameters such as atomic masses, which influence...
[TemplateVariable] isotope_assignment @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0 | template=head_only | Isotopic mass or isotope specification applied to selected nuclei. | same section also has: same isotopic mass per line (Warning) | source excerpt: All properties tied to a given nucleus in the molecule (NMR... | adaptive: fallback_same_section_support | same section: same isotopic mass per line (Warning) | excerpt: All properties tied to a given nucleus in the molecule (NMR shielding, hyperfine coupling, quadrupolar coupling) share a common input syntax. This syntax...
[Warning] same isotopic mass per line @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0 | template=content_local_enrichment | path: same isotopic mass per line -[ALIAS_OF]-> **Warning:** All nuclei specified on one line will be assigned with the same isotopic mass (a... (Problem) | All nuclei specified on one line are assigned the sam
...CONTENT_TRUNCATED...
pe_assignment (TemplateVariable) | excerpt: All properties tied to a given nucleus in the molecule (NMR shielding, hyperfine coupling, quadrupolar coupling) share a common input syntax. This syntax...
[Warning] same isotopic mass per line @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0 | template=content_local_enrichment | path: same isotopic mass per line -[ALIAS_OF]-> All nuclei specified on one line will be assigned with the same isotopic mass (and other parameters)! (SyntaxPattern) | All nuclei specified on one line are assigned the same isotopic mass and other parameters. | path: same isotopic mass per line -[ALIAS_OF]-> All nuclei specified on one line will be assigned with the same isotopic... | adaptive: fallback_same_section_support | same section: isotope_assignment (TemplateVariable) | excerpt: All properties tied to a given nucleus in the molecule (NMR shielding, hyperfine coupling, quadrupolar coupling) share a common input syntax. This syntax...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- usecase:cb8b756e8ae18005
- templatevar:fca934d0cabb8987
- warning:5888ee50f3d34035
- command:a753c3945400cd54: orca | SyntaxCommand | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- program:a753c3945400cd54: ORCA | Program | 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0
- recommendation:d6488d0964249e56: Call serial ORCA with full path | Recommendation | 2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / ORCA_manual_6_1_0
- recommendation:102422a2adadf6ac: Do not recalculate the Hessian for isotope-shift analysis | Recommendation | 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0
- workflow:5be861edb12b0cea: Edit masses in the .hess file by hand | WorkflowStep | 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0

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
      "uid": "warning:5888ee50f3d34035"
    },
    {
      "uid": "command:a753c3945400cd54",
      "name": "orca",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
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
      "uid": "recommendation:102422a2adadf6ac",
      "name": "Do not recalculate the Hessian for isotope-shift analysis",
      "kind": "Recommendation",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflow:5be861edb12b0cea",
      "name": "Edit masses in the .hess file by hand",
      "kind": "WorkflowStep",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0"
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


## output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194353_d243104e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_benzyl_chloride_para-substituted_sn1_kie_study_20260911_033915_19c707e3/artifacts/evidence/kg_queries/20260910_194353_d243104e/answer.md
Question: How to specify implicit water solvation using CPCM in a simple input line, e.g. "! HF 6-31G(d) Opt Freq CPCM(water)" for a geometry optimization and frequency calculation in water solvent?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify implicit water solvation using CPCM in a simple input line, e.g. "! HF 6-31G(d) Opt Freq CPCM(water)" for a geometry optimization and frequency calculation in water solvent?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: hf, 31gd. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] AVAS(Double-D) @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0
AVAS can be also used very conveniently in the same fashion for double-d shell calculations with transition-metal complexes (! AVAS(Double-D)). For each 3d transition-metal center in a molecule all 3d and 4d target functions are considered.

## [Conceptual context] Then, by the help of linear algebra (singular-value decomposition) AVAS rotates the starting... @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0
Then, by the help of linear algebra (singular-value decomposition) AVAS rotates the starting...

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Choose an ORCA calculation method: ORCA provides several classes of methods: Hartree–Fock (HF), Density functional theory (DFT), semi-empirical methods based on the NDDO approa
...CONTENT_TRUNCATED...
the method variable in the %method block
- [SyntaxCommand] !HF: This choice is controlled via the simple input, e.g. !HF
- [TemplateVariable] DFT: method DFT
- [SyntaxPattern] %method / method <value> / end: ```
%method
method DFT
end
```

## [Concept] CPCM @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
fepstype cpcm # Epsilon function type: cpcm, cosmo

## [SyntaxCommand] !HF @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
This choice is controlled via the simple input, e.g. !HF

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

- concept:397a1b87048d5e94
- workflowstep:0e41e4fa439b9712
- section:e16c1f3e29a969ff
- concept:bac42d30d6424923
- command:6f2eb2e74e3c691b
- command:e25658c37cbf8f65
- command:a076083ddce28bcb: ! AVAS(Double-D) | SyntaxCommand | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0
- command:cce74249e9a9b437: !CPCM(solvent) | SyntaxCommand | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: cpcm, hf, 31gd, cpcmwater
- matched: cpcmwater, cpcm
- missing: hf, 31gd
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:e25658c37cbf8f65: !CPCM(water)
- concept:bac42d30d6424923: CPCM
- command:a076083ddce28bcb: ! AVAS(Double-D)
- command:6f2eb2e74e3c691b: !HF

Sources:
{
  "citations": [
    {
      "uid": "concept:397a1b87048d5e94"
    },
    {
      "uid": "workflowstep:0e41e4fa439b9712"
    },
    {
      "uid": "section:e16c1f3e29a969ff"
    },
    {
      "uid": "concept:bac42d30d6424923"
    },
    {
      "uid": "command:6f2eb2e74e3c691b"
    },
    {
      "uid": "command:e25658c37cbf8f65"
    },
    {
      "uid": "command:a076083ddce28bcb",
      "name": "! AVAS(Double-D)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:cce74249e9a9b437",
      "name": "!CPCM(solvent)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0"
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
      "cpcm",
      "hf",
      "31gd",
      "cpcmwater"
    ],
    "matched": [
      "cpcmwater",
      "cpcm"
    ],
    "missing": [
      "hf",
      "31gd"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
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
      "uid": "concept:bac42d30d6424923",
      "name": "CPCM",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcm"
      ]
    },
    {
      "uid": "command:a076083ddce28bcb",
      "name": "! AVAS(Double-D)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:6f2eb2e74e3c691b",
      "name": "!HF",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0"
    }
  ]
}

