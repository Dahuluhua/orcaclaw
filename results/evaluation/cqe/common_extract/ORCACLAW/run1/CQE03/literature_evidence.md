## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/evidence/kg_queries/20260910_101258_83538fc9/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/evidence/kg_queries/20260910_101258_83538fc9/answer.md
Question: How to request and plot spin density and SOMO (unpaired electron orbital) Gaussian cube files for an unrestricted UHF wavefunction in ORCA 6.0 using %plots?
Answer excerpt:
# ORCA manual KG answer

## Question

How to request and plot spin density and SOMO (unpaired electron orbital) Gaussian cube files for an unrestricted UHF wavefunction in ORCA 6.0 using %plots?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] plots @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
plots

## [Conceptual context] SOMO @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
SOMO

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] MO("<filename>",<orbital>,<operator>); @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
MO("CO-4.plt",4,0); # orbital to plot MO("CO-8.plt",8,0); # orbital to plot

## [EnvironmentVariable] UHF @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.6 List of Input Blocks / ORCA_manual_6_1_0
UHF

## [SyntaxBlock] [PLOTS] @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
The relevant [PLOTS] section looks like this

## [SyntaxBlock] %plots @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
The graphics is controlled through the block %plots.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:73c9533e16d5d54e
- environmentvariable:0438d350b63a3e1e
- pattern:41b2ba1a693944e3
- environmentvariable:6cfac57a7b2c0ad1
- block:558fd7c7ca3faad9
- block:2b3eab8361252805
- option:6cfac57a7b2c0ad1: UHF | SyntaxOption | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
- pattern:0e68e2cfe536c130: None (UHF) | -54.9835 | SyntaxPattern | 3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.6 Correlation Energies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: somo, uhf, plots
- matched: plots, somo, uhf
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- environmentvariable:0438d350b63a3e1e: SOMO
- environmentvariable:6cfac57a7b2c0ad1: UHF
- pattern:41b2ba1a693944e3: MO("<filename>",<orbital>,<operator>);

Sources:
{
  "citations": [
    {
      "uid": "concept:73c9533e16d5d54e"
    },
    {
      "uid": "environmentvariable:0438d350b63a3e1e"
    },
    {
      "uid": "pattern:41b2ba1a693944e3"
    },
    {
      "uid": "environmentvariable:6cfac57a7b2c0ad1"
    },
    {
      "uid": "block:558fd7c7ca3faad9"
    },
    {
      "uid": "block:2b3eab8361252805"
    },
    {
      "uid": "option:6cfac57a7b2c0ad1",
      "name": "UHF",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:0e68e2cfe536c130",
      "name": "None (UHF) | -54.9835",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.6 Correlation Energies / ORCA_manual_6_1_0"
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
      "somo",
      "uhf",
      "plots"
    ],
    "matched": [
      "plots",
      "somo",
      "uhf"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:558fd7c7ca3faad9",
      "name": "[PLOTS]",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "plots"
      ]
    },
    {
      "uid": "environmentvariable:0438d350b63a3e1e",
      "name": "SOMO",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0",
      "matched_literals": [
        "somo"
      ]
    },
    {
      "uid": "environmentvariable:6cfac57a7b2c0ad1",
      "name": "UHF",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.6 List of Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "uhf"
      ]
    },
    {
      "uid": "pattern:41b2ba1a693944e3",
      "name": "MO(\"<filename>\",<orbital>,<operator>);",
      "kind": "SyntaxPattern",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/evidence/kg_queries/20260910_101312_95282872/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/evidence/kg_queries/20260910_101312_95282872/answer.md
Question: What is the exact %plots syntax for SpinDens and for plotting the singly occupied molecular orbital (SOMO or "unpaired spin density" MO) surface plot in ORCA 6.0? Show SpinDens keyword and MO orbital plot operator numbers for alpha/beta unpaired orbital.
Answer excerpt:
# ORCA manual KG answer

## Question

What is the exact %plots syntax for SpinDens and for plotting the singly occupied molecular orbital (SOMO or "unpaired spin density" MO) surface plot in ORCA 6.0? Show SpinDens keyword and MO orbital plot operator numbers for alpha/beta unpaired orbital.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SPINDENS @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENS

## [Conceptual context] SOMO @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
SOMO

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.3 Reference List of CASSCF_ANISO Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The number of molecular multiplets (*i.e.* groups of spin-orbital eigenstates) for which *g*,...: The number of molecular multiplets (*i.e.* groups of spin-orbital eigenstates) for which *g*,...
- [SyntaxOption] MLTP: **MLTP**  
The number of molecular multiplets (*i.e.* groups of spin-orbital eigenstates) fo
...CONTENT_TRUNCATED...
rge request the computation of all 27 Crystal-Field parameters acting on the ground atomic multiplet of a lanthanide.
- [SyntaxOption] HINT: **HINT**  
Specifi

## [SyntaxBlock] [PLOTS] @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
The relevant [PLOTS] section looks like this

## [SyntaxPattern] XT_with_field_M_over_H.png @ 5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.3 Reference List of CASSCF_ANISO Keywords / ORCA_manual_6_1_0
This keyword together with the keyword PLOT will enable the generation of two additional plots: XT_with_field_dM_over_dH.png and XT_with_field_M_over_H.png

## [EnvironmentVariable] SPINDENSOO @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENSOO

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:04a4b366891457bf
- environmentvariable:31e49e43194dcbc4
- environmentvariable:0438d350b63a3e1e
- section:419c923d0f03c53c
- block:558fd7c7ca3faad9
- pattern:0108d2c92892f773
- environmentvariable:c4584b0da07cbf04
- block:2b3eab8361252805: %plots | SyntaxBlock | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: plots, spindens, somo, mo
- matched: spindens, plots, somo, mo
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- environmentvariable:31e49e43194dcbc4: SPINDENS
- environmentvariable:0438d350b63a3e1e: SOMO
- pattern:0108d2c92892f773: XT_with_field_M_over_H.png

Sources:
{
  "citations": [
    {
      "uid": "concept:04a4b366891457bf"
    },
    {
      "uid": "environmentvariable:31e49e43194dcbc4"
    },
    {
      "uid": "environmentvariable:0438d350b63a3e1e"
    },
    {
      "uid": "section:419c923d0f03c53c"
    },
    {
      "uid": "block:558fd7c7ca3faad9"
    },
    {
      "uid": "pattern:0108d2c92892f773"
    },
    {
      "uid": "environmentvariable:c4584b0da07cbf04"
    },
    {
      "uid": "block:2b3eab8361252805",
      "name": "%plots",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:04a4b366891457bf",
      "statement": "Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.",
      "name": "electrostatic potential plots",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "available_since",
          "value": "ORCA 6.1"
        }
      ]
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
    "reason"
...CONTENT_TRUNCATED...
"plots",
      "somo",
      "mo"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:558fd7c7ca3faad9",
      "name": "[PLOTS]",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "plots"
      ]
    },
    {
      "uid": "environmentvariable:31e49e43194dcbc4",
      "name": "SPINDENS",
      "kind": "EnvironmentVariable",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "spindens"
      ]
    },
    {
      "uid": "environmentvariable:0438d350b63a3e1e",
      "name": "SOMO",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0",
      "matched_literals": [
        "somo"
      ]
    },
    {
      "uid": "pattern:0108d2c92892f773",
      "name": "XT_with_field_M_over_H.png",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.3 Reference List of CASSCF_ANISO Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/evidence/kg_queries/20260910_102728_7603b64f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/evidence/kg_queries/20260910_102728_7603b64f/answer.md
Question: In ORCA 6.0 %plots block, do individual plot requests like SpinDens("file.cube") require a trailing semicolon? What is the exact example syntax for SpinDens and SpinDensOO with a filename?
Answer excerpt:
# ORCA manual KG answer

## Question

In ORCA 6.0 %plots block, do individual plot requests like SpinDens("file.cube") require a trailing semicolon? What is the exact example syntax for SpinDens and SpinDensOO with a filename?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

Exact canonical literal coverage: partial; missing: filecube. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SPINDENSOO @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENSOO

## [Conceptual context] SPINDENS @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENS

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] MO("<filename>",<orbital>,<operator>); @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
MO("CO-4.plt",4,0); # orbital to plot MO("CO-8.plt",8,0); # orbital to plot

## [SyntaxBlock] [PLOTS] @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
The relevant [PLOTS] section looks like this

## [TemplateVariable] SpinDens @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
`SpinDens("MySpinDens.plt");`

## [SyntaxPattern] ! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 * @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:04a4b366891457bf
- environmentvariable:c4584b0da07cbf04
- environmentvariable:31e49e43194dcbc4
- pattern:41b2ba1a693944e3
- block:558fd7c7ca3faad9
- templatevar:31e49e43194dcbc4
- pattern:89876a990fa53f23
- usecase:4fce44dc697650d7: Orbital plots | UseCase | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: plots, spindens, filecube, spindensoo
- matched: spindensoo, spindens, plots
- missing: filecube
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- environmentvariable:c4584b0da07cbf04: SPINDENSOO
- environmentvariable:31e49e43194dcbc4: SPINDENS
- pattern:89876a990fa53f23: ! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *

Sources:
{
  "citations": [
    {
      "uid": "concept:04a4b366891457bf"
    },
    {
      "uid": "environmentvariable:c4584b0da07cbf04"
    },
    {
      "uid": "environmentvariable:31e49e43194dcbc4"
    },
    {
      "uid": "pattern:41b2ba1a693944e3"
    },
    {
      "uid": "block:558fd7c7ca3faad9"
    },
    {
      "uid": "templatevar:31e49e43194dcbc4"
    },
    {
      "uid": "pattern:89876a990fa53f23"
    },
    {
      "uid": "usecase:4fce44dc697650d7",
      "name": "Orbital plots",
      "kind": "UseCase",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:04a4b366891457bf",
      "statement": "Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.",
      "name": "electrostatic potential plots",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "available_since",
          "value": "ORCA 6.1"
        }
      ]
    }
  ],
  "stats": {
    "source_count": 8,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 4
  },
  "literal_match": {
    "status": "partial",
    "r
...CONTENT_TRUNCATED...
"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:558fd7c7ca3faad9",
      "name": "[PLOTS]",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "plots"
      ]
    },
    {
      "uid": "environmentvariable:c4584b0da07cbf04",
      "name": "SPINDENSOO",
      "kind": "EnvironmentVariable",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "spindensoo"
      ]
    },
    {
      "uid": "environmentvariable:31e49e43194dcbc4",
      "name": "SPINDENS",
      "kind": "EnvironmentVariable",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "spindens"
      ]
    },
    {
      "uid": "pattern:89876a990fa53f23",
      "name": "! HF def2-SVP XYZFile %plots Format Cube MO(\"CO-4.cube\",4,0); MO(\"CO-8.cube\",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *",
      "kind": "SyntaxPattern",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/evidence/kg_queries/20260910_104304_a4a8394b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/evidence/kg_queries/20260910_104304_a4a8394b/answer.md
Question: What are the recognized plot request types/names for the %plots block in ORCA 6.0 for generating Gaussian cube files for SOMO (singly occupied molecular orbital) and spin density? What are the exact plot request keywords like "SOMO", "HOMO", "LUMO", "SpinDens" and their default output filenames?
Answer excerpt:
# ORCA manual KG answer

## Question

What are the recognized plot request types/names for the %plots block in ORCA 6.0 for generating Gaussian cube files for SOMO (singly occupied molecular orbital) and spin density? What are the exact plot request keywords like "SOMO", "HOMO", "LUMO", "SpinDens" and their default output filenames?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

Exact canonical literal coverage: partial; missing: somo, homo. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SPINDENS @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENS

## [Conceptual context] pi-star LUMO @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
"the HOMO/LUMO transition on formaldehyde populates the *π ∗* LUMO"

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] MO("<filename>",<orbital>,<operator>); @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
MO("CO-4.plt",4,0); # orbital to plot MO("CO-8.plt",8,0); # orbital to plot

## [SyntaxBlock] [PLOTS] @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
The relevant [PLOTS] section looks like this

## [SyntaxPattern] ! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 * @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *

## [EnvironmentVariable] SPINDENSOO @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENSOO

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:04a4b366891457bf
- environmentvariable:31e49e43194dcbc4
- concept:c46f12e48855503b
- pattern:41b2ba1a693944e3
- block:558fd7c7ca3faad9
- pattern:89876a990fa53f23
- environmentvariable:c4584b0da07cbf04
- block:2b3eab8361252805: %plots | SyntaxBlock | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: plots, somo, homo, lumo, spindens
- matched: spindens, plots, lumo
- missing: somo, homo
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- environmentvariable:31e49e43194dcbc4: SPINDENS
- concept:c46f12e48855503b: pi-star LUMO
- pattern:89876a990fa53f23: ! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *

Sources:
{
  "citations": [
    {
      "uid": "concept:04a4b366891457bf"
    },
    {
      "uid": "environmentvariable:31e49e43194dcbc4"
    },
    {
      "uid": "concept:c46f12e48855503b"
    },
    {
      "uid": "pattern:41b2ba1a693944e3"
    },
    {
      "uid": "block:558fd7c7ca3faad9"
    },
    {
      "uid": "pattern:89876a990fa53f23"
    },
    {
      "uid": "environmentvariable:c4584b0da07cbf04"
    },
    {
      "uid": "block:2b3eab8361252805",
      "name": "%plots",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:04a4b366891457bf",
      "statement": "Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.",
      "name": "electrostatic potential plots",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "available_since",
          "value": "ORCA 6.1"
        }
      ]
    }
  ],
  "stats": {
    "source_count": 8,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 4
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_reque
...CONTENT_TRUNCATED...
"missing": [
      "somo",
      "homo"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:558fd7c7ca3faad9",
      "name": "[PLOTS]",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "plots"
      ]
    },
    {
      "uid": "environmentvariable:31e49e43194dcbc4",
      "name": "SPINDENS",
      "kind": "EnvironmentVariable",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "spindens"
      ]
    },
    {
      "uid": "concept:c46f12e48855503b",
      "name": "pi-star LUMO",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0",
      "matched_literals": [
        "lumo"
      ]
    },
    {
      "uid": "pattern:89876a990fa53f23",
      "name": "! HF def2-SVP XYZFile %plots Format Cube MO(\"CO-4.cube\",4,0); MO(\"CO-8.cube\",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *",
      "kind": "SyntaxPattern",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    }
  ]
}

