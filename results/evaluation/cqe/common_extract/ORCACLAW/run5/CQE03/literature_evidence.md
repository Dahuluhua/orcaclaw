## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_024813_2/artifacts/evidence/kg_queries/20260910_184957_51f85319/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_024813_2/artifacts/evidence/kg_queries/20260910_184957_51f85319/answer.md
Question: For a UHF calculation, how do I request spin density and SOMO (alpha/beta molecular orbital) Gaussian cube plots? What is the %plots syntax for SOMO and spin density?
Answer excerpt:
# ORCA manual KG answer

## Question

For a UHF calculation, how do I request spin density and SOMO (alpha/beta molecular orbital) Gaussian cube plots? What is the %plots syntax for SOMO and spin density?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SOMO @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
SOMO

## [Conceptual context] UHF @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.6 List of Input Blocks / ORCA_manual_6_1_0
UHF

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

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- environmentvariable:0438d350b63a3e1e
- environmentvariable:6cfac57a7b2c0ad1
- pattern:41b2ba1a693944e3
- block:558fd7c7ca3faad9
- pattern:89876a990fa53f23
- block:2b3eab8361252805
- option:6cfac57a7b2c0ad1: UHF | SyntaxOption | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
- concept:73c9533e16d5d54e: plots | Concept | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: uhf, somo, plots
- matched: plots, somo, uhf
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- environmentvariable:0438d350b63a3e1e: SOMO
- environmentvariable:6cfac57a7b2c0ad1: UHF
- pattern:89876a990fa53f23: ! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:0438d350b63a3e1e"
    },
    {
      "uid": "environmentvariable:6cfac57a7b2c0ad1"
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
      "uid": "option:6cfac57a7b2c0ad1",
      "name": "UHF",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:73c9533e16d5d54e",
      "name": "plots",
      "kind": "Concept",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0"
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
    "status": "partial",
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "uhf",
      "somo",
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
      "uid": "pattern:89876a990fa53f23",
      "name": "! HF def2-SVP XYZFile %plots Format Cube MO(\"CO-4.cube\",4,0); MO(\"CO-8.cube\",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *",
      "kind": "SyntaxPattern",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_024813_2/artifacts/evidence/kg_queries/20260910_185007_b96b7517/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_024813_2/artifacts/evidence/kg_queries/20260910_185007_b96b7517/answer.md
Question: What is the %plots syntax to plot the spin density (difference of alpha and beta densities) and to plot a specific alpha or beta SOMO orbital in an unrestricted UHF calculation? What operator index corresponds to spin density?
Answer excerpt:
# ORCA manual KG answer

## Question

What is the %plots syntax to plot the spin density (difference of alpha and beta densities) and to plot a specific alpha or beta SOMO orbital in an unrestricted UHF calculation? What operator index corresponds to spin density?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

Knowledge-graph evidence retrieved separately for each compared concept:

## %plots: [Concept] Orbital and Density Plots @ 3 Model Chemistries / 3.1 Wavefunction Types_ RHF_RKS, UHF_UKS, ROKS and more / 3.1.2 UHF Natural Orbitals / ORCA_manual_6_1_0
The UNOs can also be plotted as described in the plots section Orbital and Density Plots.

No direct graph match was found for: SOMO, UHF

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:04a4b366891457bf
- concept:ec0be0be831a7cf7
- block:558fd7c7ca3faad9: [PLOTS] | SyntaxBlock | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
- environmentvariable:6cfac57a7b2c0ad1: UHF | EnvironmentVariable | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.6 List of Input Blocks / ORCA_manual_6_1_0
- environmentvariable:0438d350b63a3e1e: SOMO | EnvironmentVariable | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
- pattern:89876a990fa53f23: ! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 * | SyntaxPattern | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
- command:847276943caa810b: !UHF STEOM-CCSD ExtremeSCF nofrozencore usesym | SyntaxCommand | 5 Spectroscopy and Properties / 5.15 Core-Level Spectroscopy with Coupled Cluster Methods / 5.15.4 Core-Excitation (UHF) / ORCA_manual_6_1_0
- concept:73c9533e16d5d54e: plots | Concept | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: plots, somo, uhf
- matched: plots, somo, uhf
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- environmentvariable:6cfac57a7b2c0ad1: UHF
- environmentvariable:0438d350b63a3e1e: SOMO
- concept:ec0be0be831a7cf7: Orbital and Density Plots

Sources:
{
  "citations": [
    {
      "uid": "concept:04a4b366891457bf"
    },
    {
      "uid": "concept:ec0be0be831a7cf7"
    },
    {
      "uid": "block:558fd7c7ca3faad9",
      "name": "[PLOTS]",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:6cfac57a7b2c0ad1",
      "name": "UHF",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.6 List of Input Blocks / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:0438d350b63a3e1e",
      "name": "SOMO",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:89876a990fa53f23",
      "name": "! HF def2-SVP XYZFile %plots Format Cube MO(\"CO-4.cube\",4,0); MO(\"CO-8.cube\",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *",
      "kind": "SyntaxPattern",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:847276943caa810b",
      "name": "!UHF STEOM-CCSD ExtremeSCF nofrozencore usesym",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.15 Core-Level Spectroscopy with Coupled Cluster Methods /
...CONTENT_TRUNCATED...
: [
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
      "uid": "environmentvariable:6cfac57a7b2c0ad1",
      "name": "UHF",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.6 List of Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "uhf"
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
      "uid": "concept:ec0be0be831a7cf7",
      "name": "Orbital and Density Plots",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.1 Wavefunction Types_ RHF_RKS, UHF_UKS, ROKS and more / 3.1.2 UHF Natural Orbitals / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_024813_2/artifacts/evidence/kg_queries/20260910_185025_6a0989d3/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_024813_2/artifacts/evidence/kg_queries/20260910_185025_6a0989d3/answer.md
Question: In ORCA %plots block, what are the valid plot functions for electronic density and spin density in cube format? Specifically how to write Density("name.cube") for total, alpha, beta, and spin density. List the operator index meaning for MO function.
Answer excerpt:
# ORCA manual KG answer

## Question

In ORCA %plots block, what are the valid plot functions for electronic density and spin density in cube format? Specifically how to write Density("name.cube") for total, alpha, beta, and spin density. List the operator index meaning for MO function.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

Exact canonical literal coverage: partial; missing: namecube. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] 9.1 Orbital and Density Plots @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
9.1 Orbital and Density Plots

## [Conceptual context] canonical MO contribution @ 5 Spectroscopy and Properties / 5.2 Natural Bond Orbital (NBO) Analysis / 5.2.3 Natural Chemical Shielding Analysis (NCS) / ORCA_manual_6_1_0
MO ... to analyze the ... canonical MO contributions to the shielding tensors

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [SyntaxBlock] %plots: The graphics is controlled through the block %plots.
- [SyntaxPattern] plottable quantities: The quantities that can be plotted are the atomic orbitals, molecular orbitals, natural orbitals, the total electron density or the total spin density.
- [SyntaxPattern] graphics output types: There are two types of graphics output possible in ORCA - two dimensional contour plots and three dimensional surface plots.

## [SyntaxBlock] %plots @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
The graphics is controlled through the block %plots.

## [SyntaxCommand] ReducedPop @ 5 Spectroscopy and Properties / 5.1. Population Analysis 717 / 5.1.12 Keywords / ORCA_manual_6_1_0
Table 5.1: Simple input keywords for population analyses. :: ... ; ReducedPop | Prints reduced orbital populations per MO

## [SyntaxBlock] [PLOTS] @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
The relevant [PLOTS] section looks like this

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:04a4b366891457bf
- concept:d06d1bf779c74131
- concept:64d0385a4dfdc165
- section:fd381a1500f6820c
- block:2b3eab8361252805
- command:91ea1c2700af261b
- block:558fd7c7ca3faad9
- concept:26030b1f7119b26c: density plots | Concept | 3 Model Chemistries / 3.17 N-Electron Valence State Perturbation Theory (NEVPT2) / 3.17.10 Unrelaxed Densities and Natural Orbitals / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: plots, namecube, mo
- matched: plots, mo
- missing: namecube
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:2b3eab8361252805: %plots
- concept:64d0385a4dfdc165: canonical MO contribution
- command:91ea1c2700af261b: ReducedPop
- concept:26030b1f7119b26c: density plots

Sources:
{
  "citations": [
    {
      "uid": "concept:04a4b366891457bf"
    },
    {
      "uid": "concept:d06d1bf779c74131"
    },
    {
      "uid": "concept:64d0385a4dfdc165"
    },
    {
      "uid": "section:fd381a1500f6820c"
    },
    {
      "uid": "block:2b3eab8361252805"
    },
    {
      "uid": "command:91ea1c2700af261b"
    },
    {
      "uid": "block:558fd7c7ca3faad9"
    },
    {
      "uid": "concept:26030b1f7119b26c",
      "name": "density plots",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.17 N-Electron Valence State Perturbation Theory (NEVPT2) / 3.17.10 Unrelaxed Densities and Natural Orbitals / ORCA_manual_6_1_0"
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
    "source_count": 14,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
...CONTENT_TRUNCATED...
uested": [
      "plots",
      "namecube",
      "mo"
    ],
    "matched": [
      "plots",
      "mo"
    ],
    "missing": [
      "namecube"
    ],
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
      "uid": "concept:64d0385a4dfdc165",
      "name": "canonical MO contribution",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.2 Natural Bond Orbital (NBO) Analysis / 5.2.3 Natural Chemical Shielding Analysis (NCS) / ORCA_manual_6_1_0",
      "matched_literals": [
        "mo"
      ]
    },
    {
      "uid": "command:91ea1c2700af261b",
      "name": "ReducedPop",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.1. Population Analysis 717 / 5.1.12 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:26030b1f7119b26c",
      "name": "density plots",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.17 N-Electron Valence State Perturbation Theory (NEVPT2) / 3.17.10 Unrelaxed Densities and Natural Orbitals / ORCA_manual_6_1_0"
    }
  ]
}

