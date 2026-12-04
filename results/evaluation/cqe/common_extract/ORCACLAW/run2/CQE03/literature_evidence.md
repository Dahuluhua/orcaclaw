## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_202108_7/artifacts/evidence/kg_queries/20260910_122150_2cc7c95c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_202108_7/artifacts/evidence/kg_queries/20260910_122150_2cc7c95c/answer.md
Question: How to run an unrestricted UHF/cc-pVDZ calculation and plot the SOMO and spin density using %plots with UHF natural orbitals or spin density cubes
Answer excerpt:
# ORCA manual KG answer

## Question

How to run an unrestricted UHF/cc-pVDZ calculation and plot the SOMO and spin density using %plots with UHF natural orbitals or spin density cubes

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: uhf, somo. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Optimize an excited-state geometry with DeltaSCF: Let's begin by trying to converge to the first excited state of formaldehyde and optimize the geometry in that electronic state ... !PBE DEF2-TZVP OPT FREQ DELTASCF UHF
- [SyntaxCommand] !wB97M-D4: !wB97M-D4 DEF2-TZVP DELTASCF UHF OPT FREQ %SCF ALPHACONF 0,1 END * XYZ 0 1 C 0.00000 0.00000 -0.60298 O -0.74131 -0.10909 0.45746 H 0.00000 0.93467 -1.18217 H 0.00000 -0.93467 -1.18217 *
- [SyntaxCommand] !UKS: !UKS aug-cc-pVDZ PBE DeltaSCF
- [SyntaxCommand] !SOSCF: !SOSCF NoDIIS NoTRAH
- [SyntaxCommand] !SCFCheckGrad: !SCFCheckGrad

## [SyntaxParameter] cc-pVDZ @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0
! RI-MP2 cc-pVDZ cc-pVDZ/C CIM

## [SyntaxBlock] [PLOTS] @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
The relevant [PLOTS] section looks like this

## [SyntaxPattern] ---------------------- UHF SPIN CONTAMINATION ---------------------- @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
``` ---------------------- UHF SPIN CONTAMINATION ---------------------- ... ```

## [SyntaxCommand] ! cc-pVDZ VeryTightSCF @ 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.8 Excited States / ORCA_manual_6_1_0
! cc-pVDZ VeryTightSCF

## [SyntaxPattern] !PBE DEF2-TZVP OPT FREQ DELTASCF UHF %SCF ALPHACONF 0,1 END * XYZ 0 1 @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
!PBE DEF2-TZVP OPT FREQ DELTASCF UHF %SCF ALPHACONF 0,1 END * XYZ 0 1 C 0.000000 0.000000 -0.602985 O 0.000000 0.000000 0.605394 H 0.000000 0.934673 -1.182175 H 0.000000 -0.934673 -1.182175 *

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- section:cc5f443adbe114fb
- param:378c34e5f395706d
- block:558fd7c7ca3faad9
- pattern:60bff9a3573a25f5
- command:896957be818a56c2
- pattern:333b1dbbf98758f1
- pattern:64cd49ad37a2ea35: !PBE DEF2-TZVP OPT FREQ DELTASCF UHF | SyntaxPattern | 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
- command:00639f0c5e6f0f4d: !bt-PNO-IP-EOM-CCSD | SyntaxCommand | 5 Spectroscopy and Properties / 5.15 Core-Level Spectroscopy with Coupled Cluster Methods / 5.15.1 Core-Ionization / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: uhf, ccpvdz, somo, plots
- matched: ccpvdz, plots
- missing: uhf, somo
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:378c34e5f395706d: cc-pVDZ
- block:558fd7c7ca3faad9: [PLOTS]
- pattern:60bff9a3573a25f5: ---------------------- UHF SPIN CONTAMINATION ----------------------
- section:cc5f443adbe114fb: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "section:cc5f443adbe114fb"
    },
    {
      "uid": "param:378c34e5f395706d"
    },
    {
      "uid": "block:558fd7c7ca3faad9"
    },
    {
      "uid": "pattern:60bff9a3573a25f5"
    },
    {
      "uid": "command:896957be818a56c2"
    },
    {
      "uid": "pattern:333b1dbbf98758f1"
    },
    {
      "uid": "pattern:64cd49ad37a2ea35",
      "name": "!PBE DEF2-TZVP OPT FREQ DELTASCF UHF",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:00639f0c5e6f0f4d",
      "name": "!bt-PNO-IP-EOM-CCSD",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.15 Core-Level Spectroscopy with Coupled Cluster Methods / 5.15.1 Core-Ionization / ORCA_manual_6_1_0"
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
      "uhf",
      "ccpvdz",
      "somo",
      "plots"
    ],
    "matched": [
      "ccpvdz",
      "plots"
    ],
    "missing": [
      "uhf",
      "somo"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "param:378c34e5f395706d",
      "name": "cc-pVDZ",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0",
      "matched_literals": [
        "ccpvdz"
      ]
    },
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
      "uid": "pattern:60bff9a3573a25f5",
      "name": "---------------------- UHF SPIN CONTAMINATION ----------------------",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:cc5f443adbe114fb",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_202108_7/artifacts/evidence/kg_queries/20260910_122527_60b736b2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_202108_7/artifacts/evidence/kg_queries/20260910_122527_60b736b2/answer.md
Question: exact %plots block syntax in ORCA 6.0 for plotting spin density (SpinDens) and a specific molecular orbital (MO index) to Gaussian cube files, including the file name and keyword ordering
Answer excerpt:
# ORCA manual KG answer

## Question

exact %plots block syntax in ORCA 6.0 for plotting spin density (SpinDens) and a specific molecular orbital (MO index) to Gaussian cube files, including the file name and keyword ordering

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 6.1, the electrostatic potential (ESP) can be generated in orca_plot for any state density available in the density container.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SPINDENS @ 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
SPINDENS

## [Conceptual context] canonical MO contribution @ 5 Spectroscopy and Properties / 5.2 Natural Bond Orbital (NBO) Analysis / 5.2.3 Natural Chemical Shielding Analysis (NCS) / ORCA_manual_6_1_0
MO ... to analyze the ... canonical MO contributions to the shielding tensors

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.3 Reference List of CASSCF_ANISO Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] compute experimental-point magnetisation: The three keywords HEXP_temp, HEXP_H and HEXP_M enable the computation of the molar magnetisation Mmol(H) at experimental points.
- [SyntaxOption] MLTP: **MLTP**  
The number of molecular multiplets (*i.e.* groups of spin
...CONTENT_TRUNCATED...
est the computation of all 27 Crystal-Field parameters acting on the ground atomic multiplet of a lanthanide.
- [SyntaxOption] HINT: **HINT**  
Specifies the field points for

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
- concept:64d0385a4dfdc165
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
- requested: plots, spindens, mo
- matched: spindens, plots, mo
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:558fd7c7ca3faad9: [PLOTS]
- environmentvariable:31e49e43194dcbc4: SPINDENS
- concept:64d0385a4dfdc165: canonical MO contribution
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
      "uid": "concept:64d0385a4dfdc165"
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
    "reason": "requested
...CONTENT_TRUNCATED...
"plots",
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
      "uid": "concept:64d0385a4dfdc165",
      "name": "canonical MO contribution",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.2 Natural Bond Orbital (NBO) Analysis / 5.2.3 Natural Chemical Shielding Analysis (NCS) / ORCA_manual_6_1_0",
      "matched_literals": [
        "mo"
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

