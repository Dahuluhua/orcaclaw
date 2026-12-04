## output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/evidence/kg_queries/20260910_143040_4cf99e57/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/evidence/kg_queries/20260910_143040_4cf99e57/answer.md
Question: How to run UHF calculation and plot spin density and SOMO (alpha/beta orbital) cube files with %plots block in ORCA
Answer excerpt:
# ORCA manual KG answer

## Question

How to run UHF calculation and plot spin density and SOMO (alpha/beta orbital) cube files with %plots block in ORCA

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

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [SyntaxBlock] %plots: The graphics is controlled through the block %plots.
- [SyntaxPattern] graphics output types: There are two types of graphics output possible in ORCA - two dimensional contour plots and three dimensional surface plots.
- [SyntaxPattern] plottable quantities: The quantities that can be plotted are the atomic orbitals, molecular orbitals, natural orbitals, the total electron density or the total spin density.

## [SyntaxBlock] %plots @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0
The graphics is controlled through the block %plots.

## [SyntaxBlock] [PLOTS] @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
The relevant [PLOTS] section looks like this

## [SyntaxOption] UHF @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! UHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:0438d350b63a3e1e
- environmentvariable:6cfac57a7b2c0ad1
- section:fd381a1500f6820c
- block:2b3eab8361252805
- block:558fd7c7ca3faad9
- option:6cfac57a7b2c0ad1
- option:41eeec129a02ae29: ICont | SyntaxOption | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
- option:1ddcb92ade31c8fb: FORMAT | SyntaxOption | 5 Spectroscopy and Properties / 5.2 Natural Bond Orbital (NBO) Analysis / ORCA_manual_6_1_0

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

- block:2b3eab8361252805: %plots
- environmentvariable:0438d350b63a3e1e: SOMO
- environmentvariable:6cfac57a7b2c0ad1: UHF
- section:fd381a1500f6820c: Same-section syntax evidence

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
      "uid": "section:fd381a1500f6820c"
    },
    {
      "uid": "block:2b3eab8361252805"
    },
    {
      "uid": "block:558fd7c7ca3faad9"
    },
    {
      "uid": "option:6cfac57a7b2c0ad1"
    },
    {
      "uid": "option:41eeec129a02ae29",
      "name": "ICont",
      "kind": "SyntaxOption",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:1ddcb92ade31c8fb",
      "name": "FORMAT",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.2 Natural Bond Orbital (NBO) Analysis / ORCA_manual_6_1_0"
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
      "uid": "environmentvariable:6cfac57a7b2c0ad1",
      "name": "UHF",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.6 List of Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "uhf"
      ]
    },
    {
      "uid": "section:fd381a1500f6820c",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/evidence/kg_queries/20260910_143051_d201825e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/evidence/kg_queries/20260910_143051_d201825e/answer.md
Question: %plots block syntax for Surface plots, SpinDens, orbital plot, and names of plot lines, Quantity, min max values
Answer excerpt:
# ORCA manual KG answer

## Question

%plots block syntax for Surface plots, SpinDens, orbital plot, and names of plot lines, Quantity, min max values

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SPINDENS @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENS

## [Conceptual context] SPINDENSOO @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENSOO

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

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- concept:04a4b366891457bf
- environmentvariable:31e49e43194dcbc4
- environmentvariable:c4584b0da07cbf04
- pattern:41b2ba1a693944e3
- block:558fd7c7ca3faad9
- templatevar:31e49e43194dcbc4
- pattern:89876a990fa53f23
- block:2b3eab8361252805: %plots | SyntaxBlock | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: plots, spindens
- matched: spindens, plots
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- environmentvariable:31e49e43194dcbc4: SPINDENS
- pattern:89876a990fa53f23: ! HF def2-SVP XYZFile %plots Format Cube MO("CO-4.cube",4,0); MO("CO-8.cube",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *
- templatevar:31e49e43194dcbc4: SpinDens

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
      "uid": "environmentvariable:c4584b0da07cbf04"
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
    "source_count": 6,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 3
  },
  "literal_match": {
    "status": "partial",
    "reason": "reques
...CONTENT_TRUNCATED...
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
      "uid": "pattern:89876a990fa53f23",
      "name": "! HF def2-SVP XYZFile %plots Format Cube MO(\"CO-4.cube\",4,0); MO(\"CO-8.cube\",8,0); end *xyz 0 1 C 0 0 0 O 0 0 1.13 *",
      "kind": "SyntaxPattern",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:31e49e43194dcbc4",
      "name": "SpinDens",
      "kind": "TemplateVariable",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0",
      "matched_literals": [
        "spindens"
      ]
    }
  ]
}


## output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/evidence/kg_queries/20260910_143128_a80128bf/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/evidence/kg_queries/20260910_143128_a80128bf/answer.md
Question: UHF unrestricted calculation with UKS vs UHF keyword, and how to specify multiplicity 2 doublet for open shell radical, and spin density cube plot SpinDens format Cube
Answer excerpt:
# ORCA manual KG answer

## Question

UHF unrestricted calculation with UKS vs UHF keyword, and how to specify multiplicity 2 doublet for open shell radical, and spin density cube plot SpinDens format Cube

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## UHF: [Concept] UHF/UKS @ 3 Model Chemistries / 3.1 Wavefunction Types_ RHF_RKS, UHF_UKS, ROKS and more / ORCA_manual_6_1_0
for open shell molecules with multiplicity larger than 1, UHF/UKS is invoked

## UKS: [UseCase] UHF # unrestricted open-shell (UKS for DFT) @ 3 Model Chemistries / 3.1 Wavefunction Types_ RHF_RKS, UHF_UKS, ROKS and more / ORCA_manual_6_1_0
UHF # unrestricted open-shell (UKS for DFT)

## SpinDens: [WorkflowStep] - The ELDENS (plot of the total electron density) and SPINDENS (plot of the total spin densit... @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
- The ELDENS (plot of the total electron density) and SPINDENS (plot of the total spin densit...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:ec00d5e00ab300a6
- usecase:7847a360124c1cec
- workflowstep:f7d2c4bee9c97671
- environmentvariable:31e49e43194dcbc4: SPINDENS | EnvironmentVariable | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
- command:e07d7a828c501bb8: ! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO | SyntaxCommand | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
- environmentvariable:c4584b0da07cbf04: SPINDENSOO | EnvironmentVariable | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
- environmentvariable:f259ae73ba70b41d: SPINDENSMP2UR | EnvironmentVariable | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
- pattern:713570651046bf6e: !UKS aug-cc-pVDZ PBE DeltaSCF FreezeAndRelease | SyntaxPattern | 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: uhf, uks, spindens
- matched: spindens, uks, uhf
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:31e49e43194dcbc4: SPINDENS
- concept:ec00d5e00ab300a6: UHF/UKS
- usecase:7847a360124c1cec: UHF # unrestricted open-shell (UKS for DFT)
- workflowstep:f7d2c4bee9c97671: - The ELDENS (plot of the total electron density) and SPINDENS (plot of the total spin densit...

Sources:
{
  "citations": [
    {
      "uid": "concept:ec00d5e00ab300a6"
    },
    {
      "uid": "usecase:7847a360124c1cec"
    },
    {
      "uid": "workflowstep:f7d2c4bee9c97671"
    },
    {
      "uid": "environmentvariable:31e49e43194dcbc4",
      "name": "SPINDENS",
      "kind": "EnvironmentVariable",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:e07d7a828c501bb8",
      "name": "! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:c4584b0da07cbf04",
      "name": "SPINDENSOO",
      "kind": "EnvironmentVariable",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:f259ae73ba70b41d",
      "name": "SPINDENSMP2UR",
      "kind": "EnvironmentVariable",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:713570651046bf6e",
      "name": "!UKS aug-cc-pVDZ PBE DeltaSCF FreezeAndRelease",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and ex
...CONTENT_TRUNCATED...
tched": [
      "spindens",
      "uks",
      "uhf"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "concept:ec00d5e00ab300a6",
      "name": "UHF/UKS",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.1 Wavefunction Types_ RHF_RKS, UHF_UKS, ROKS and more / ORCA_manual_6_1_0",
      "matched_literals": [
        "uhf",
        "uks"
      ]
    },
    {
      "uid": "usecase:7847a360124c1cec",
      "name": "UHF # unrestricted open-shell (UKS for DFT)",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.1 Wavefunction Types_ RHF_RKS, UHF_UKS, ROKS and more / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflowstep:f7d2c4bee9c97671",
      "name": "- The ELDENS (plot of the total electron density) and SPINDENS (plot of the total spin densit...",
      "kind": "WorkflowStep",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/evidence/kg_queries/20260910_144423_c9aa20d4/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/evidence/kg_queries/20260910_144423_c9aa20d4/answer.md
Question: surface plot line types in %plots block: what are the valid plot request keywords like SpinDens, MO, molecule, and their exact names for spin density, orbital, electron density plots
Answer excerpt:
# ORCA manual KG answer

## Question

surface plot line types in %plots block: what are the valid plot request keywords like SpinDens, MO, molecule, and their exact names for spin density, orbital, electron density plots

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SPINDENS @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENS

## [Conceptual context] SPINDENSOO @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENSOO

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] MO("<filename>",<orbital>,<operator>); @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
MO("CO-4.plt",4,0); # orbital to plot MO("CO-8.plt",8,0); # orbital to plot

## [SyntaxBlock] [PLOTS] @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
The relevant [PLOTS] section looks like this

## [Concept] Request @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.11 Keywords / ORCA_manual_6_1_0
Request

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
- environmentvariable:31e49e43194dcbc4
- environmentvariable:c4584b0da07cbf04
- pattern:41b2ba1a693944e3
- block:558fd7c7ca3faad9
- concept:10573b873d2fa5a3
- pattern:89876a990fa53f23
- block:2b3eab8361252805: %plots | SyntaxBlock | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: plots, spindens, mo, request
- matched: spindens, plots, request, mo
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- environmentvariable:31e49e43194dcbc4: SPINDENS
- concept:10573b873d2fa5a3: Request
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
      "uid": "environmentvariable:c4584b0da07cbf04"
    },
    {
      "uid": "pattern:41b2ba1a693944e3"
    },
    {
      "uid": "block:558fd7c7ca3faad9"
    },
    {
      "uid": "concept:10573b873d2fa5a3"
    },
    {
      "uid": "pattern:89876a990fa53f23"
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
    "reason": "requested_
...CONTENT_TRUNCATED...
ssing": [],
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
      "uid": "concept:10573b873d2fa5a3",
      "name": "Request",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.11 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "request"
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

