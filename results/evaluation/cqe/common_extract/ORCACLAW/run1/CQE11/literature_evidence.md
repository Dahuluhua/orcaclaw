## output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_111336_d06a86af/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_111336_d06a86af/answer.md
Question: What is the correct functional keyword for wB97X-D and how to specify integration grid (Grid4) and NoFinalGrid in ORCA 6.0 simple input vs %method blocks?
Answer excerpt:
# ORCA manual KG answer

## Question

What is the correct functional keyword for wB97X-D and how to specify integration grid (Grid4) and NoFinalGrid in ORCA 6.0 simple input vs %method blocks?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## wB97X-D: [WorkflowStep] Compute polarizability from finite differences @ 5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0
- Polarizability alpha(I,J). (D+(I)-D-(I))/(2Delta)

No direct graph match was found for: Grid4, NoFinalGrid

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- workflow:ed134e61a81bce5f
- option:7625ac700f09f214: functional | SyntaxOption | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0
- option:ea9f6aca279138c5: method | SyntaxOption | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
- param:e13961012a6758ba: &{method} | SyntaxParameter | 5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0
- environmentvariable:260001e310ae75df: WB97X | EnvironmentVariable | 3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.2 Non-Local Dispersion Correction (VV10)_ DFT-NL / ORCA_manual_6_1_0
- pattern:958bec7cc87c8b79: ORCA simple input line with method and basis placeholders | SyntaxPattern | 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.8 Gradient extrapolation / ORCA_manual_6_1_0
- pattern:e38967fbd5f7c91a: %method LibXC functional specification | SyntaxPattern | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
- command:c6c5fd2fca2844b6: Include Method | SyntaxCommand | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.16 orca__crystalprep / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: wb97xd, grid4, nofinalgrid, method, functional
- matched: functional, method
- missing: wb97xd, grid4, nofinalgrid
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:7625ac700f09f214: functional
- option:ea9f6aca279138c5: method
- workflow:ed134e61a81bce5f: Compute polarizability from finite differences
- param:e13961012a6758ba: &{method}

Sources:
{
  "citations": [
    {
      "uid": "workflow:ed134e61a81bce5f"
    },
    {
      "uid": "option:7625ac700f09f214",
      "name": "functional",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:ea9f6aca279138c5",
      "name": "method",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:e13961012a6758ba",
      "name": "&{method}",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:260001e310ae75df",
      "name": "WB97X",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.2 Non-Local Dispersion Correction (VV10)_ DFT-NL / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:958bec7cc87c8b79",
      "name": "ORCA simple input line with method and basis placeholders",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.4 Compound Examples / 8.4.8 Gradient extrapolation / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:e38967fbd5f7c91a",
      "name": "%method LibXC functional specificat
...CONTENT_TRUNCATED...
"method"
    ],
    "missing": [
      "wb97xd",
      "grid4",
      "nofinalgrid"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:7625ac700f09f214",
      "name": "functional",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0",
      "matched_literals": [
        "functional"
      ]
    },
    {
      "uid": "option:ea9f6aca279138c5",
      "name": "method",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "method"
      ]
    },
    {
      "uid": "workflow:ed134e61a81bce5f",
      "name": "Compute polarizability from finite differences",
      "kind": "WorkflowStep",
      "source": "5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:e13961012a6758ba",
      "name": "&{method}",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_111349_469e798f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_111349_469e798f/answer.md
Question: In ORCA 6.0, what is the exact simple-input keyword string for the wB97X-D functional and the wB97X-D3BJ functional? How should dispersion correction be requested?
Answer excerpt:
# ORCA manual KG answer

## Question

In ORCA 6.0, what is the exact simple-input keyword string for the wB97X-D functional and the wB97X-D3BJ functional? How should dispersion correction be requested?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: wb97xd. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] simple input @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.7 Simple Keyword Lines / ORCA_manual_6_1_0
It is possible to give a line of keywords that assign certain variables that normally belong to different input blocks. The syntax for this "simple input" is line-oriented. A keyword line starts with the "!" sign and can contain any number of space-separated keywords.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.7 Simple Keyword Lines / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Specify multiple ORCA keywords on a simple input line: It is possible to give a line of keywords that assign certain variables that normally belong to different input blocks. The syntax for this "simple input" is line-oriented. A keyword line starts with the "!" sign and can contain any number of space-separated keywords.
- [TemplateVariable] Keyword1: ! Keyword1 Keyword2 ! Keyword3
- [SyntaxPattern] simple input keyword line: The syntax for this "simple input" is line-oriented. A keyword line starts with the "!" sign and can contain any number of space-separated keywords. The input file can contain any number
...CONTENT_TRUNCATED...
1_0
Table row: `ωB97X-D3(BJ) [212] | WB97X-D3BJ | 16.7 – 100 | 0.30 | —`

## [SyntaxPattern] simple input keyword line @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.7 Simple Keyword Lines / ORCA_manual_6_1_0
The syntax for this "simple input" is line-oriented. A keyword line starts with the "!" sign and can contain any number of space-separated keywords. The input file can contain any number of keyword lines and they do not need to be at the beginning

## [SyntaxPattern] !QMMM wB97X-D3BJ RIJCOSX FMM-QMMM @ 6 Multiscale Simulations / 6.5 Fast Multipole Method / 6.5.5 Some examples / ORCA_manual_6_1_0
Call the recommanded FMM parameters through the keyword line:

``` 
!QMMM wB97X-D3BJ RIJCOSX FMM-QMMM

## [SyntaxCommand] ! wB97X-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword:  
! wB97X-3c

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:f388c4f4d2256bb7
- section:ebc0665604a4f076
- option:4fdb348f6811ca63
- pattern:b3538df7567835c2
- pattern:eb88dca99a7ccb71
- command:85df97fc9f7337db
- pattern:f3713d718834af06: ! wB97X-3c / ! vDZP | SyntaxPattern | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
- usecase:794a749a1cb93917: Use ωB97X-3c | UseCase | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: wb97xd, wb97xd3bj, simpleinput
- matched: wb97xd3bj, simpleinput
- missing: wb97xd
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4fdb348f6811ca63: WB97X-D3BJ
- concept:f388c4f4d2256bb7: simple input
- command:85df97fc9f7337db: ! wB97X-3c
- pattern:b3538df7567835c2: simple input keyword line

Sources:
{
  "citations": [
    {
      "uid": "concept:f388c4f4d2256bb7"
    },
    {
      "uid": "section:ebc0665604a4f076"
    },
    {
      "uid": "option:4fdb348f6811ca63"
    },
    {
      "uid": "pattern:b3538df7567835c2"
    },
    {
      "uid": "pattern:eb88dca99a7ccb71"
    },
    {
      "uid": "command:85df97fc9f7337db"
    },
    {
      "uid": "pattern:f3713d718834af06",
      "name": "! wB97X-3c / ! vDZP",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:794a749a1cb93917",
      "name": "Use ωB97X-3c",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "wb97xd",
      "wb97xd3bj",
      "simpleinput"
    ],
    "matched": [
      "wb97xd3bj",
      "simpleinput"
    ],
    "missing": [
      "wb97xd"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:4fdb348f6811ca63",
      "name": "WB97X-D3BJ",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97xd3bj"
      ]
    },
    {
      "uid": "concept:f388c4f4d2256bb7",
      "name": "simple input",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.7 Simple Keyword Lines / ORCA_manual_6_1_0",
      "matched_literals": [
        "simpleinput"
      ]
    },
    {
      "uid": "command:85df97fc9f7337db",
      "name": "! wB97X-3c",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b3538df7567835c2",
      "name": "simple input keyword line",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.7 Simple Keyword Lines / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_112011_92843718/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_112011_92843718/answer.md
Question: How to enable LibXC in ORCA 6.0 so that range-separated wB97X-type functionals work? What is the exact input keyword or %method setting to use LibXC for the exchange-correlation functional?
Answer excerpt:
# ORCA manual KG answer

## Question

How to enable LibXC in ORCA 6.0 so that range-separated wB97X-type functionals work? What is the exact input keyword or %method setting to use LibXC for the exchange-correlation functional?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- CAM-type range-separated functionals are supported through the LibXC interface since ORCA 5.0.

Exact canonical literal coverage: partial; missing: wb97xtype. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] LibXC functional specification in ORCA input @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
Specification of LibXC functionals in the ORCA input follows the standard format: %method Method DFT Functional hyb_gga_xc_b3lyp end ... %method Method DFT Exchange mgga_x_m06_l Correlation mgga_c_m06_l end

## [Conceptual context] LibXC @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
It is possible to use the functionals provided by LibXC within the ORCA framework. The LibXC version used by ORCA is printed at the beginning of the output.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The default thresholds for different functionals are set by the LibXC developers, but may som...: The default thresholds for diff
...CONTENT_TRUNCATED...
arameter name in quotation marks, and finally the new value. ... ExtParamX "_bt" 0.00444 ... ExtParamX "_alpha" 19.823391 ... ExtParamX "_expo" 3.7868
- [SyntaxCommand] !LibXC(Keyword): Some LibXC functionals are accessible

## [SyntaxParameter] &{method} @ 5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0
!&{method} &{basis} &{restOfInput}

## [SyntaxPattern] %method LibXC functional specification @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
Specification of LibXC functionals in the ORCA input follows the standard format: ``` %method Method DFT Functional hyb_gga_xc_b3lyp end ```

## [SyntaxOption] method @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
``` %method
method HF
END ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:cf7131b890ee35ab
- concept:d76ee3914e719ee7
- module:2106586f83060567
- section:47a582007f7ce662
- param:e13961012a6758ba
- pattern:e38967fbd5f7c91a
- option:ea9f6aca279138c5
- option:7625ac700f09f214: functional | SyntaxOption | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- CAM-type range-separated functionals are supported through the LibXC interface since ORCA 5.0.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: libxc, wb97xtype, method
- matched: libxc, method
- missing: wb97xtype
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:ea9f6aca279138c5: method
- module:2106586f83060567: LibXC
- pattern:e38967fbd5f7c91a: %method LibXC functional specification
- param:e13961012a6758ba: &{method}

Sources:
{
  "citations": [
    {
      "uid": "concept:cf7131b890ee35ab"
    },
    {
      "uid": "concept:d76ee3914e719ee7"
    },
    {
      "uid": "module:2106586f83060567"
    },
    {
      "uid": "section:47a582007f7ce662"
    },
    {
      "uid": "param:e13961012a6758ba"
    },
    {
      "uid": "pattern:e38967fbd5f7c91a"
    },
    {
      "uid": "option:ea9f6aca279138c5"
    },
    {
      "uid": "option:7625ac700f09f214",
      "name": "functional",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:cf7131b890ee35ab",
      "statement": "CAM-type range-separated functionals are supported through the LibXC interface since ORCA 5.0.",
      "name": "CAM-type range-separated functionals",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "supported_since",
          "value": "ORCA 5.0"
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
": [
      "libxc",
      "wb97xtype",
      "method"
    ],
    "matched": [
      "libxc",
      "method"
    ],
    "missing": [
      "wb97xtype"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:ea9f6aca279138c5",
      "name": "method",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "method"
      ]
    },
    {
      "uid": "module:2106586f83060567",
      "name": "LibXC",
      "kind": "Module",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0",
      "matched_literals": [
        "libxc"
      ]
    },
    {
      "uid": "pattern:e38967fbd5f7c91a",
      "name": "%method LibXC functional specification",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:e13961012a6758ba",
      "name": "&{method}",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_112209_ab873852/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_112209_ab873852/answer.md
Question: What is the exact LibXC exchange and correlation functional names for wB97X-D3(BJ) in ORCA, and how to add D3BJ dispersion correction? Separate Exchange and Correlation lines in %method block.
Answer excerpt:
# ORCA manual KG answer

## Question

What is the exact LibXC exchange and correlation functional names for wB97X-D3(BJ) in ORCA, and how to add D3BJ dispersion correction? Separate Exchange and Correlation lines in %method block.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: method. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] LibXC @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
It is possible to use the functionals provided by LibXC within the ORCA framework. The LibXC version used by ORCA is printed at the beginning of the output.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Use ωB97X-3c: It is invoked with the simple keyword: ! wB97X-3c
- [SyntaxPattern] ! wB97X-3c / ! vDZP: It is invoked with the simple keyword:  
! wB97X-3c  
The vDZP basis set alone is utilized as follows (note that the corresponding large-core ECPs are called automatically):  
! vDZP
- [SyntaxCommand] ! vDZP: The vDZP basis set alone is utilized as follows (note that the corresponding large-core ECPs are called automatically):  
! vDZP

## [SyntaxOption] WB97X-D3BJ @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3(BJ) [212] | WB97X-D3BJ | 16.7 – 100 | 0.30 | —`

## [SyntaxCommand] !D3BJ @ 3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.1 Grimme's DFT-D3 and DFT-D4 / ORCA_manual_6_1_0
Table 3.16: DFT-D3(BJ) (!D3BJ) parameters used for various functionals.

## [SyntaxPattern] !QMMM wB97X-D3BJ RIJCOSX FMM-QMMM @ 6 Multiscale Simulations / 6.5 Fast Multipole Method / 6.5.5 Some examples / ORCA_manual_6_1_0
Call the recommanded FMM parameters through the keyword line:

``` 
!QMMM wB97X-D3BJ RIJCOSX FMM-QMMM

## [SyntaxCommand] ! wB97X-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword:  
! wB97X-3c

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- module:2106586f83060567
- section:9002cc947403c774
- option:4fdb348f6811ca63
- command:5bad5d9c74d7fd12
- pattern:eb88dca99a7ccb71
- command:85df97fc9f7337db
- option:29cc68380e0ee7a5: WB97X-D3 | SyntaxOption | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
- command:ad1ad5415c6ac2f5: !D3 | SyntaxCommand | 3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.1 Grimme's DFT-D3 and DFT-D4 / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: libxc, wb97xd3bj, d3bj, method
- matched: wb97xd3bj, d3bj, libxc
- missing: method
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4fdb348f6811ca63: WB97X-D3BJ
- command:5bad5d9c74d7fd12: !D3BJ
- module:2106586f83060567: LibXC
- command:85df97fc9f7337db: ! wB97X-3c

Sources:
{
  "citations": [
    {
      "uid": "module:2106586f83060567"
    },
    {
      "uid": "section:9002cc947403c774"
    },
    {
      "uid": "option:4fdb348f6811ca63"
    },
    {
      "uid": "command:5bad5d9c74d7fd12"
    },
    {
      "uid": "pattern:eb88dca99a7ccb71"
    },
    {
      "uid": "command:85df97fc9f7337db"
    },
    {
      "uid": "option:29cc68380e0ee7a5",
      "name": "WB97X-D3",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:ad1ad5415c6ac2f5",
      "name": "!D3",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.1 Grimme's DFT-D3 and DFT-D4 / ORCA_manual_6_1_0"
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
      "libxc",
      "wb97xd3bj",
      "d3bj",
      "method"
    ],
    "matched": [
      "wb97xd3bj",
      "d3bj",
      "libxc"
    ],
    "missing": [
      "method"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:4fdb348f6811ca63",
      "name": "WB97X-D3BJ",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97xd3bj"
      ]
    },
    {
      "uid": "command:5bad5d9c74d7fd12",
      "name": "!D3BJ",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.1 Grimme's DFT-D3 and DFT-D4 / ORCA_manual_6_1_0",
      "matched_literals": [
        "d3bj"
      ]
    },
    {
      "uid": "module:2106586f83060567",
      "name": "LibXC",
      "kind": "Module",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0",
      "matched_literals": [
        "libxc"
      ]
    },
    {
      "uid": "command:85df97fc9f7337db",
      "name": "! wB97X-3c",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_112406_48661810/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_112406_48661810/answer.md
Question: What is the exact syntax to specify a LibXC functional in ORCA 6.0? Show the complete %method block syntax with Exchange and Correlation keywords, and whether a "LibXC" prefix is required before the functional name.
Answer excerpt:
# ORCA manual KG answer

## Question

What is the exact syntax to specify a LibXC functional in ORCA 6.0? Show the complete %method block syntax with Exchange and Correlation keywords, and whether a "LibXC" prefix is required before the functional name.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] LibXC @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
It is possible to use the functionals provided by LibXC within the ORCA framework. The LibXC version used by ORCA is printed at the beginning of the output.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Select and configure a LibXC functional in ORCA: The complete list ... orca -libxcfunctionals ... Additional information ... orca -libxcinfo ... Specification of LibXC functionals in the ORCA input ... Modifying LibXC Functional Parameters ... Screening Thresholds
- [SyntaxOption] ExtParamXC: The syntax requires one of the ExtParamX, ExtParamC, or ExtParamXC keywords (depending on which functional is modified), followed by the parameter name in quotation marks, and finally the new value.
- [SyntaxOption] ExtParamC: The syntax requires one of the ExtParamX, ExtParamC, or ExtParamXC keywords ... followed by the parameter name in quotation marks
...CONTENT_TRUNCATED...
ture of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0
correlation C_LYP

## [Concept] LibXC functional specification in ORCA input @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
Specification of LibXC functionals in the ORCA input follows the standard format: %method Method DFT Functional hyb_gga_xc_b3lyp end ... %method Method DFT Exchange mgga_x_m06_l Correlation mgga_c_m06_l end

## [SyntaxPattern] %method LibXC functional specification @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
Specification of LibXC functionals in the ORCA input follows the standard format: ``` %method Method DFT Functional hyb_gga_xc_b3lyp end ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- module:2106586f83060567
- section:47a582007f7ce662
- option:ea9f6aca279138c5
- option:3ad312362de2d7af
- concept:d76ee3914e719ee7
- pattern:e38967fbd5f7c91a
- param:07957ff4f7f6beb2: simple input keywords | SyntaxParameter | 5 Spectroscopy and Properties / 5.37 Extended Transition State with Natural Orbitals for Chemical Valence (ETS-NOCV_EDA-NOCV) / 5.37.6 List of Related Keywords / ORCA_manual_6_1_0
- block:5c06ade2ef6da3b9: autoci | SyntaxBlock | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.6 List of Input Blocks / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: libxc, method, correlation
- matched: libxc, correlation, method
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3ad312362de2d7af: correlation
- option:ea9f6aca279138c5: method
- module:2106586f83060567: LibXC
- pattern:e38967fbd5f7c91a: %method LibXC functional specification

Sources:
{
  "citations": [
    {
      "uid": "module:2106586f83060567"
    },
    {
      "uid": "section:47a582007f7ce662"
    },
    {
      "uid": "option:ea9f6aca279138c5"
    },
    {
      "uid": "option:3ad312362de2d7af"
    },
    {
      "uid": "concept:d76ee3914e719ee7"
    },
    {
      "uid": "pattern:e38967fbd5f7c91a"
    },
    {
      "uid": "param:07957ff4f7f6beb2",
      "name": "simple input keywords",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.37 Extended Transition State with Natural Orbitals for Chemical Valence (ETS-NOCV_EDA-NOCV) / 5.37.6 List of Related Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:5c06ade2ef6da3b9",
      "name": "autoci",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.6 List of Input Blocks / ORCA_manual_6_1_0"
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
      "libxc",
      "method",
      "correlation"
    ],
    "matched": [
      "libxc",
      "correlation",
      "method"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:3ad312362de2d7af",
      "name": "correlation",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0",
      "matched_literals": [
        "correlation"
      ]
    },
    {
      "uid": "option:ea9f6aca279138c5",
      "name": "method",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "method"
      ]
    },
    {
      "uid": "module:2106586f83060567",
      "name": "LibXC",
      "kind": "Module",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0",
      "matched_literals": [
        "libxc"
      ]
    },
    {
      "uid": "pattern:e38967fbd5f7c91a",
      "name": "%method LibXC functional specification",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_113431_d53e9aa1/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_191115_281fdaea/artifacts/evidence/kg_queries/20260910_113431_d53e9aa1/answer.md
Question: What are the exact %method block keywords to set D3BJ dispersion parameters s6 s8 a1 a2 in ORCA 6.0? Is it D3S6 D3S8 D3A1 D3A2 or D3s6 D3s8 D3a1 D3a2?
Answer excerpt:
# ORCA manual KG answer

## Question

What are the exact %method block keywords to set D3BJ dispersion parameters s6 s8 a1 a2 in ORCA 6.0? Is it D3S6 D3S8 D3A1 D3A2 or D3s6 D3s8 D3a1 D3a2?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s6, s8, a1. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] D3BJ @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0
D3BJ

## [Conceptual context] optimize solute geometry in vacuum @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0
In order to calculate ∆Gsolv for the GVDW_nel scheme one has to do the following steps: 1. Optimizethe geometry of the solute (anisole in this case) in vacuum.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.37 Extended Transition State with Natural Orbitals for Chemical Valence (ETS-NOCV_EDA-NOCV) / 5.37.6 List of Related Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] FRAG2_METHODFILE " " | File that contains the method (simple and/or block) input for frag: FRAG2_METHODFILE " " | File that contains the method (simple and/or block) input for frag
- [SyntaxOption] FRAG1_METHODFILE: Keyword FRAG1_METHODFILE " " | File that contains the method (simple and/or block) input for frag ment 1
- [SyntaxOption] FRAG2_METHODFILE: Keyword FRAG2_METHODFILE " " | File that contains the method (simple and/or block) input for frag
- [SyntaxOp
...CONTENT_TRUNCATED...
ameter] simple input keywords: Method for fragment 1, given as simple input keywords ; FRAG2

## [SyntaxOption] method @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
``` %method
method HF
END ```

## [SyntaxCommand] ! B3LYP def2-TZVP D3BJ tightopt CPCM(Water) @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0
! B3LYP def2-TZVP D3BJ tightopt CPCM(Water)

## [SyntaxParameter] simple input keywords @ 5 Spectroscopy and Properties / 5.37 Extended Transition State with Natural Orbitals for Chemical Valence (ETS-NOCV_EDA-NOCV) / 5.37.6 List of Related Keywords / ORCA_manual_6_1_0
Method for fragment 1, given as simple input keywords ; FRAG2

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:d5b99657ed5924ad
- workflow:59acdeed6bb5e14f
- section:06d0e83e4ffa17e4
- option:ea9f6aca279138c5
- command:cb12639afd592615
- param:07957ff4f7f6beb2
- option:7c070ce5eb84aedc: CPCM(Water) | SyntaxOption | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0
- pattern:7c2feb82cea5f571: %method METHOD INDO_1 end | SyntaxPattern | 3 Model Chemistries / 3.6 Semiempirical Methods / 3.6.1 Neglect of Differential Overlap_ CNDO, INDO, NDDO / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: method, d3bj, s6, s8, a1
- matched: d3bj, method
- missing: s6, s8, a1
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:ea9f6aca279138c5: method
- environmentvariable:d5b99657ed5924ad: D3BJ
- command:cb12639afd592615: ! B3LYP def2-TZVP D3BJ tightopt CPCM(Water)
- param:07957ff4f7f6beb2: simple input keywords

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:d5b99657ed5924ad"
    },
    {
      "uid": "workflow:59acdeed6bb5e14f"
    },
    {
      "uid": "section:06d0e83e4ffa17e4"
    },
    {
      "uid": "option:ea9f6aca279138c5"
    },
    {
      "uid": "command:cb12639afd592615"
    },
    {
      "uid": "param:07957ff4f7f6beb2"
    },
    {
      "uid": "option:7c070ce5eb84aedc",
      "name": "CPCM(Water)",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:7c2feb82cea5f571",
      "name": "%method METHOD INDO_1 end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.6 Semiempirical Methods / 3.6.1 Neglect of Differential Overlap_ CNDO, INDO, NDDO / ORCA_manual_6_1_0"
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
      "method",
      "d3bj",
      "s6",
      "s8",
      "a1"
    ],
    "matched": [
      "d3bj",
      "method"
    ],
    "missing": [
      "s6",
      "s8",
      "a1"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:ea9f6aca279138c5",
      "name": "method",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "method"
      ]
    },
    {
      "uid": "environmentvariable:d5b99657ed5924ad",
      "name": "D3BJ",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "d3bj"
      ]
    },
    {
      "uid": "command:cb12639afd592615",
      "name": "! B3LYP def2-TZVP D3BJ tightopt CPCM(Water)",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:07957ff4f7f6beb2",
      "name": "simple input keywords",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.37 Extended Transition State with Natural Orbitals for Chemical Valence (ETS-NOCV_EDA-NOCV) / 5.37.6 List of Related Keywords / ORCA_manual_6_1_0"
    }
  ]
}

