## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_003913_7/artifacts/evidence/kg_queries/20260910_164350_b3a2b2e3/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_003913_7/artifacts/evidence/kg_queries/20260910_164350_b3a2b2e3/answer.md
Question: How to generate Gaussian cube files for spin density and SOMO (alpha and beta HOMO orbitals) using %plots block in ORCA 6.0?
Answer excerpt:
# ORCA manual KG answer

## Question

How to generate Gaussian cube files for spin density and SOMO (alpha and beta HOMO orbitals) using %plots block in ORCA 6.0?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SOMO @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
SOMO

## [Conceptual context] HOMO @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
HOMO

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [SyntaxBlock] %plots: The graphics is controlled through the block %plots.
- [SyntaxPattern] graphics output types: There are two types of graphics output possible in ORCA - two dimensional contour plots and three dimensional surface plots.
- [SyntaxPattern] plottable quantities: The quantities that can be plotted are the atomic orbitals, molecular orbitals, natural orbitals, the total electron density or the total spin density.

## [SyntaxBlock] %plots @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
The graphics is controlled through the block %plots.

## [SyntaxPattern] FRONTIER MOLECULAR ORBITAL POPULATION ANALYSIS output @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.3 Frontier Molecular Orbital Populations / ORCA_manual_6_1_0
FRONTIER MOLECULAR ORBITAL POPULATION ANALYSIS
ANALYZING ORBITALS: HOMO= 6 LUMO= 7
Atom Q(Mulliken) Q(Loewdin) Q(Mulliken) Q(Loewdin)
<<<<<<<<<<<<HOMO>>>>>>>>>>>> <<<<<<<<<<<<LUMO>>>>>>>>>>>>

## [SyntaxOption] ICont @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
ICont 0 # Draw NCont equally space contours
1 # Start with 1/NCont and the double the
value for each additional contour

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:0438d350b63a3e1e
- environmentvariable:d855ac619827b58d
- section:fd381a1500f6820c
- block:2b3eab8361252805
- pattern:0ebe9f7388ff49f3
- option:41eeec129a02ae29
- option:1ddcb92ade31c8fb: FORMAT | SyntaxOption | 5 Spectroscopy and Properties / 5.2 Natural Bond Orbital (NBO) Analysis / ORCA_manual_6_1_0
- concept:b635a4ac418ba15a: core-valence separation | Concept | 5 Spectroscopy and Properties / 5.15 Core-Level Spectroscopy with Coupled Cluster Methods / 5.15.3 Core-Excitation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: somo, homo, plots
- matched: plots, somo, homo
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:2b3eab8361252805: %plots
- environmentvariable:0438d350b63a3e1e: SOMO
- environmentvariable:d855ac619827b58d: HOMO
- pattern:0ebe9f7388ff49f3: FRONTIER MOLECULAR ORBITAL POPULATION ANALYSIS output

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:0438d350b63a3e1e"
    },
    {
      "uid": "environmentvariable:d855ac619827b58d"
    },
    {
      "uid": "section:fd381a1500f6820c"
    },
    {
      "uid": "block:2b3eab8361252805"
    },
    {
      "uid": "pattern:0ebe9f7388ff49f3"
    },
    {
      "uid": "option:41eeec129a02ae29"
    },
    {
      "uid": "option:1ddcb92ade31c8fb",
      "name": "FORMAT",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.2 Natural Bond Orbital (NBO) Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:b635a4ac418ba15a",
      "name": "core-valence separation",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.15 Core-Level Spectroscopy with Coupled Cluster Methods / 5.15.3 Core-Excitation / ORCA_manual_6_1_0"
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
      "somo",
      "homo",
      "plots"
    ],
    "matched": [
      "plots",
      "somo",
      "homo"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:2b3eab8361252805",
      "name": "%plots",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0",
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
      "uid": "environmentvariable:d855ac619827b58d",
      "name": "HOMO",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0",
      "matched_literals": [
        "homo"
      ]
    },
    {
      "uid": "pattern:0ebe9f7388ff49f3",
      "name": "FRONTIER MOLECULAR ORBITAL POPULATION ANALYSIS output",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.3 Frontier Molecular Orbital Populations / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_003913_7/artifacts/evidence/kg_queries/20260910_164846_96013195/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_003913_7/artifacts/evidence/kg_queries/20260910_164846_96013195/answer.md
Question: Exact syntax of the %plots block to plot a specific molecular orbital (MolOrb) with a given orbital index and spin (alpha/beta) to a Gaussian cube file in ORCA 6.0
Answer excerpt:
# ORCA manual KG answer

## Question

Exact syntax of the %plots block to plot a specific molecular orbital (MolOrb) with a given orbital index and spin (alpha/beta) to a Gaussian cube file in ORCA 6.0

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

Exact canonical literal coverage: partial; missing: molorb. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] PLOTS @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
PLOTS

## [Conceptual context] plots @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
plots

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] MO("<filename>",<orbital>,<operator>); @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
MO("CO-4.plt",4,0); # orbital to plot MO("CO-8.plt",8,0); # orbital to plot

## [SyntaxBlock] [PLOTS] @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
The relevant [PLOTS] section looks like this

## [SyntaxPattern] ! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 * @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *

## [SyntaxBlock] %plots @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
The graphics is controlled through the block %plots.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- concept:04a4b366891457bf
- environmentvariable:73c9533e16d5d54e
- concept:73c9533e16d5d54e
- pattern:41b2ba1a693944e3
- block:558fd7c7ca3faad9
- pattern:89876a990fa53f23
- block:2b3eab8361252805
- pattern:c830d80b8b428383: MO("<file>",<mo_number>,<operator>); | SyntaxPattern | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: plots, molorb
- matched: plots
- missing: molorb
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- pattern:89876a990fa53f23: ! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *
- block:2b3eab8361252805: %plots
- environmentvariable:73c9533e16d5d54e: PLOTS

Sources:
{
  "citations": [
    {
      "uid": "concept:04a4b366891457bf"
    },
    {
      "uid": "environmentvariable:73c9533e16d5d54e"
    },
    {
      "uid": "concept:73c9533e16d5d54e"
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
      "uid": "block:2b3eab8361252805"
    },
    {
      "uid": "pattern:c830d80b8b428383",
      "name": "MO(\"<file>\",<mo_number>,<operator>);",
      "kind": "SyntaxPattern",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0"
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
    "source_count": 6,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 3
  },
  "literal_match": {
    "s
...CONTENT_TRUNCATED...
hed": [
      "plots"
    ],
    "missing": [
      "molorb"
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
      "uid": "pattern:89876a990fa53f23",
      "name": "! HF def2-SVP XYZFile %plots Format Cube MO(\"CO-4.cube\",4,0); MO(\"CO-8.cube\",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *",
      "kind": "SyntaxPattern",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:2b3eab8361252805",
      "name": "%plots",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "plots"
      ]
    },
    {
      "uid": "environmentvariable:73c9533e16d5d54e",
      "name": "PLOTS",
      "kind": "EnvironmentVariable",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "plots"
      ]
    }
  ]
}

