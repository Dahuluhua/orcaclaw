## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_040614_c68ac8e4/artifacts/evidence/kg_queries/20260910_200622_acd32962/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_040614_c68ac8e4/artifacts/evidence/kg_queries/20260910_200622_acd32962/answer.md
Question: How to compute NMR chemical shifts (shielding tensors) in ORCA, including %NMR block syntax, reference compounds for 1H and 19F, and whether HF method supports NMR shielding calculations
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute NMR chemical shifts (shielding tensors) in ORCA, including %NMR block syntax, reference compounds for 1H and 19F, and whether HF method supports NMR shielding calculations

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: 19f. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

## [Conceptual context] 1h and 1p configurations @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
the final diagonalization space in MR-EOM-T|T*†* |SXD|U only includes the CAS configurations and 1h and 1p configurations

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Choose an ORCA calculation method: ORCA provides several classes of methods: Hartree–Fock (HF), Density functional theory (DFT), semi-empirical methods based on the NDDO approach, etc. This choice is controlled via the simple input, e.g. !HF, or via the method variable in the %method block
- [SyntaxCommand] !HF: This choice is controlled via the simple input, e.g. !HF
- [TemplateVariable] DFT: method DFT
- [SyntaxPattern] %method / method <value> / end: ```
%method
method DFT
end
```

## [SyntaxOption] NMRShielding @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword
2 # for all nuclei, equivalent to the 'NMR' simple input

## [SyntaxCommand] !HF @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
This choice is controlled via the simple input, e.g. !HF

## [TemplateVariable] HF @ 1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0
! HF DEF2-SVP

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:3acc04fb854f7a37
- concept:f9eee72f3ec2264a
- section:e16c1f3e29a969ff
- option:4fd82e1e4943608b
- command:6f2eb2e74e3c691b
- templatevar:ff4827739b75d73e
- command:4509dd8d760bcf9f: ! HF pcSseg-1 Mass2016 Bohrs | SyntaxCommand | 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
- pattern:83e529f215fa20ae: !TPSS pcSseg-3 autoaux tightscf NMR | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, 1h, 19f, hf
- matched: nmr, hf, 1h
- missing: 19f
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:6f2eb2e74e3c691b: !HF
- environmentvariable:3acc04fb854f7a37: NMR
- concept:f9eee72f3ec2264a: 1h and 1p configurations
- option:4fd82e1e4943608b: NMRShielding

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "concept:f9eee72f3ec2264a"
    },
    {
      "uid": "section:e16c1f3e29a969ff"
    },
    {
      "uid": "option:4fd82e1e4943608b"
    },
    {
      "uid": "command:6f2eb2e74e3c691b"
    },
    {
      "uid": "templatevar:ff4827739b75d73e"
    },
    {
      "uid": "command:4509dd8d760bcf9f",
      "name": "! HF pcSseg-1 Mass2016 Bohrs",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:83e529f215fa20ae",
      "name": "!TPSS pcSseg-3 autoaux tightscf NMR",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0"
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
      "nmr",
      "1h",
      "19f",
      "hf"
    ],
    "matched": [
      "nmr",
      "hf",
      "1h"
    ],
    "missing": [
      "19f"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "concept:f9eee72f3ec2264a",
      "name": "1h and 1p configurations",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0",
      "matched_literals": [
        "1h"
      ]
    },
    {
      "uid": "option:4fd82e1e4943608b",
      "name": "NMRShielding",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_040614_c68ac8e4/artifacts/evidence/kg_queries/20260910_200633_cfd37735/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_040614_c68ac8e4/artifacts/evidence/kg_queries/20260910_200633_cfd37735/answer.md
Question: NMR shielding GIAO calculation: %NMR block syntax with Nuclei list, how to select specific nuclei, and how chemical shifts are reported relative to reference (isotropic shielding)
Answer excerpt:
# ORCA manual KG answer

## Question

NMR shielding GIAO calculation: %NMR block syntax with Nuclei list, how to select specific nuclei, and how chemical shifts are reported relative to reference (isotropic shielding)

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## %NMR: [UseCase] GIAO-RI-MP2 NMR shielding calculation @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.9 RI-MP2 and Double-Hybrid DFT Response Properties / ORCA_manual_6_1_0
Consider the following input for a GIAO-RI-MP2 NMR shielding calculation:

## GIAO: [WorkflowStep] compute NMR shieldings with GIAOs @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
ORCA automatically computes the NMR shieldings with GIAOs as well

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- usecase:b3260ad7d202f25b
- workflow:2cd501e63ac8d079
- environmentvariable:3acc04fb854f7a37: NMR | EnvironmentVariable | 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
- environmentvariable:9e9deabf6b67216c: GIAO | EnvironmentVariable | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0
- pattern:b4dfbb955cc66961: NMR Shielding (GIAO) | SyntaxPattern | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
- option:4fd82e1e4943608b: NMRShielding | SyntaxOption | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
- section:b3e900677bcd5b07: Same-section syntax evidence | Section | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
- block:59557b3bea7a4fff: %autoci | SyntaxBlock | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.2 Basis Usage _ List of Features / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, giao
- matched: nmr, giao
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:3acc04fb854f7a37: NMR
- environmentvariable:9e9deabf6b67216c: GIAO
- usecase:b3260ad7d202f25b: GIAO-RI-MP2 NMR shielding calculation
- workflow:2cd501e63ac8d079: compute NMR shieldings with GIAOs

Sources:
{
  "citations": [
    {
      "uid": "usecase:b3260ad7d202f25b"
    },
    {
      "uid": "workflow:2cd501e63ac8d079"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c",
      "name": "GIAO",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b4dfbb955cc66961",
      "name": "NMR Shielding (GIAO)",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:4fd82e1e4943608b",
      "name": "NMRShielding",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:b3e900677bcd5b07",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI R
...CONTENT_TRUNCATED...
tity",
    "requested": [
      "nmr",
      "giao"
    ],
    "matched": [
      "nmr",
      "giao"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c",
      "name": "GIAO",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0",
      "matched_literals": [
        "giao"
      ]
    },
    {
      "uid": "usecase:b3260ad7d202f25b",
      "name": "GIAO-RI-MP2 NMR shielding calculation",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.9 RI-MP2 and Double-Hybrid DFT Response Properties / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflow:2cd501e63ac8d079",
      "name": "compute NMR shieldings with GIAOs",
      "kind": "WorkflowStep",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_040614_c68ac8e4/artifacts/evidence/kg_queries/20260910_200635_c548196e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_040614_c68ac8e4/artifacts/evidence/kg_queries/20260910_200635_c548196e/answer.md
Question: ORCA aug-cc-pVTZ basis set availability and HF NMR shielding with diffuse basis sets; also NMR reference shielding for TMS 1H and CFCl3 or C6F6 19F
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA aug-cc-pVTZ basis set availability and HF NMR shielding with diffuse basis sets; also NMR reference shielding for TMS 1H and CFCl3 or C6F6 19F

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: augccpvtz, hf, nmr, 1h. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TMS @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
TMS

## [Conceptual context] Add citype mrcepa_0 to %mrci @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0
This MR-CEPA(0) shift can easily be activated by adding the line citype mrcepa_0 to the beginning of the %mrci block.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] O2 dimer size-consistency test: To illustrate this, let us consider the O2—O2 dimer where the O2 molecules are separated by a large distance... Table 3.55: Test for size consistency in MR-EOM-CC... The results were obtained in an aug-cc-pVTZ basis using minimal active spaces.
- [SyntaxCommand] !MR-EOM AUG-CC-PVTZ EXTREMESCF: ``` !MR-EOM AUG-CC-PVTZ EXTREMESCF
- [SyntaxParameter] 300: MaxIter 300
- [SyntaxPar
...CONTENT_TRUNCATED...
end` ... `refs cas(4,4) end`
- [TemplateVariable] geometry_charge_multiplicity: `* xyz 0 3` ... `* xyz 0 5`
- [SyntaxPattern] refs cas(2,2) end: refs cas(2,2) end

## [SyntaxCommand] !MR-EOM AUG-CC-PVTZ EXTREMESCF @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0
``` !MR-EOM AUG-CC-PVTZ EXTREMESCF

## [SyntaxCommand] ! aug-cc-pVDZ IH-FSMR-CCSD @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
! aug-cc-pVDZ IH-FSMR-CCSD

## [SyntaxBlock] %mrci @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
%mrci tsel 1e-10 tpre 1e-10 end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:77ac309c0e78ae7e
- workflow:5b8c6d83b0fb0cb3
- section:69ab98a00af88b6a
- command:0c9c2e89c604f5d2
- command:230d88a7085028e6
- block:3f2c2033f26213ae
- block:bc3cf07a8708c638: %mdci | SyntaxBlock | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0
- block:9f6a9d7dc5557e60: %casscf | SyntaxBlock | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: augccpvtz, hf, nmr, tms, 1h
- matched: tms
- missing: augccpvtz, hf, nmr, 1h
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:77ac309c0e78ae7e: TMS
- command:0c9c2e89c604f5d2: !MR-EOM AUG-CC-PVTZ EXTREMESCF
- section:69ab98a00af88b6a: Same-section syntax evidence
- block:3f2c2033f26213ae: %mrci

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:77ac309c0e78ae7e"
    },
    {
      "uid": "workflow:5b8c6d83b0fb0cb3"
    },
    {
      "uid": "section:69ab98a00af88b6a"
    },
    {
      "uid": "command:0c9c2e89c604f5d2"
    },
    {
      "uid": "command:230d88a7085028e6"
    },
    {
      "uid": "block:3f2c2033f26213ae"
    },
    {
      "uid": "block:bc3cf07a8708c638",
      "name": "%mdci",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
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
      "augccpvtz",
      "hf",
      "nmr",
      "tms",
      "1h"
    ],
    "matched": [
      "tms"
    ],
    "missing": [
      "augccpvtz",
      "hf",
      "nmr",
      "1h"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:77ac309c0e78ae7e",
      "name": "TMS",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0",
      "matched_literals": [
        "tms"
      ]
    },
    {
      "uid": "command:0c9c2e89c604f5d2",
      "name": "!MR-EOM AUG-CC-PVTZ EXTREMESCF",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:69ab98a00af88b6a",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:3f2c2033f26213ae",
      "name": "%mrci",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_040614_c68ac8e4/artifacts/evidence/kg_queries/20260910_200822_4f53833b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_040614_c68ac8e4/artifacts/evidence/kg_queries/20260910_200822_4f53833b/answer.md
Question: NMR simple keyword syntax: does "! NMR" compute shielding for all nuclei, and is there a Nuclei sub-keyword to select specific atoms; what is the exact %NMR block format
Answer excerpt:
# ORCA manual KG answer

## Question

NMR simple keyword syntax: does "! NMR" compute shielding for all nuclei, and is there a Nuclei sub-keyword to select specific atoms; what is the exact %NMR block format

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] simple model @ 5 Spectroscopy and Properties / 5.16 Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Prof / 5.16.1 General Description of the Program / ORCA_manual_6_1_0
The current implementation features so called "simple" ... models.

## [Conceptual context] orca_asa @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.5 Resonance Raman Spectra / ORCA_manual_6_1_0
Resonance Raman spectra (NRVS) and excitation profiles can be predicted or fitted using the procedures described in section *Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Profiles and Spectra with the orca_asa Program*.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Strictly speaking, only for IONIC-CRYSTAL-QMMM calculations with DLPNO methods (e.g.: Strictly speaking, only for IONIC-CRYSTAL-QMMM calculations with DLPNO methods (e.g.
- [SyntaxOption] Charge_HFLayer: `Charge_HFLayer 10 # by default it is computed automatically based on the formal charges from
...CONTENT_TRUNCATED...
round the QM region. Default is 3.`
- [SyntaxOption] OuterPCLayers: `OuterPCLayers 0 # default 0, i.e. charge shifting for all MM atoms`
- [SyntaxCommand] ! NMR: `! NMR`
- [SyntaxParameter] {29:35}: `HFLayerAtoms {29:35} end`

## [SyntaxCommand] ! NMR @ 6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0
`! NMR`

## [SyntaxOption] NMRShielding @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword
2 # for all nuclei, equivalent to the 'NMR' simple input

## [SyntaxCommand] ! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:a2d49344a3456e56
- program:461aea817d0fac74
- section:ca076a8a7c815a00
- command:6038da487cdbd258
- option:4fd82e1e4943608b
- command:952964292ccd059c
- block:1ed9b8a9f5d53404: %qmmm | SyntaxBlock | 3 Model Chemistries / 3.24 Molecular Mechanics / 3.24.1 Combining the MM module with other ORCA Features / ORCA_manual_6_1_0
- command:0830719175f84ae7: ! PBE pcSseg-2 def2/JK def2-svp/C | SyntaxCommand | 6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, simple
- matched: nmr, simple
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:6038da487cdbd258: ! NMR
- concept:a2d49344a3456e56: simple model
- section:ca076a8a7c815a00: Same-section syntax evidence
- option:4fd82e1e4943608b: NMRShielding

Sources:
{
  "citations": [
    {
      "uid": "concept:a2d49344a3456e56"
    },
    {
      "uid": "program:461aea817d0fac74"
    },
    {
      "uid": "section:ca076a8a7c815a00"
    },
    {
      "uid": "command:6038da487cdbd258"
    },
    {
      "uid": "option:4fd82e1e4943608b"
    },
    {
      "uid": "command:952964292ccd059c"
    },
    {
      "uid": "block:1ed9b8a9f5d53404",
      "name": "%qmmm",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.24 Molecular Mechanics / 3.24.1 Combining the MM module with other ORCA Features / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:0830719175f84ae7",
      "name": "! PBE pcSseg-2 def2/JK def2-svp/C",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0"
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
      "nmr",
      "simple"
    ],
    "matched": [
      "nmr",
      "simple"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:6038da487cdbd258",
      "name": "! NMR",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "concept:a2d49344a3456e56",
      "name": "simple model",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.16 Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Prof / 5.16.1 General Description of the Program / ORCA_manual_6_1_0",
      "matched_literals": [
        "simple"
      ]
    },
    {
      "uid": "section:ca076a8a7c815a00",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:4fd82e1e4943608b",
      "name": "NMRShielding",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    }
  ]
}

