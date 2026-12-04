## output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121150_cf48c99d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121150_cf48c99d/answer.md
Question: How to compute NMR chemical shielding constants in ORCA, including ZORA relativistic NMR and the shielding tensor output keywords
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute NMR chemical shielding constants in ORCA, including ZORA relativistic NMR and the shielding tensor output keywords

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

## [Conceptual context] ZORA @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
ZORA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute relaxed or unrelaxed AUTOCI response properties: For single-reference methods (CCSD and CCSD(T)), some response properties could be calculated via the analytic derivative scheme... Tasks labelled with (*†*) are optional - they are only required for the "relaxed" scheme of computing response properties... Generally, we believe that for electricfield dependent properties like polarizabilities, inclusion of orbital relaxation does not necessarily lead to more accurate values compared with experiments. However it is generally regarded essential to
- [SyntaxOption] NMRShielding: NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword
2 # for all nuclei, equival
...CONTENT_TRUNCATED...
Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword
2 # for all nuclei, equivalent to the 'NMR' simple input

## [SyntaxBlock] %output @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0
Using !LargePrint or %output Print[P_gCP] 2 end states the gCP level, the 4 parameters mentioned above, and the computed correction.

## [SyntaxPattern] !TPSS pcSseg-3 autoaux tightscf NMR @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0
```\n!TPSS pcSseg-3 autoaux tightscf NMR\n```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:3acc04fb854f7a37
- environmentvariable:a797e9c9e3179d88
- section:b3e900677bcd5b07
- option:4fd82e1e4943608b
- block:b05923d18df30213
- pattern:83e529f215fa20ae
- command:885def0a5c7675fa: ! TightSCF NMR PBE def2-TZVP RI def2/J | SyntaxCommand | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.5 Nucleus-independent chemical shielding / ORCA_manual_6_1_0
- templatevar:a797e9c9e3179d88: ZORA | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, zora, output
- matched: nmr, zora, output
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:b05923d18df30213: %output
- environmentvariable:3acc04fb854f7a37: NMR
- environmentvariable:a797e9c9e3179d88: ZORA
- option:4fd82e1e4943608b: NMRShielding

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "environmentvariable:a797e9c9e3179d88"
    },
    {
      "uid": "section:b3e900677bcd5b07"
    },
    {
      "uid": "option:4fd82e1e4943608b"
    },
    {
      "uid": "block:b05923d18df30213"
    },
    {
      "uid": "pattern:83e529f215fa20ae"
    },
    {
      "uid": "command:885def0a5c7675fa",
      "name": "! TightSCF NMR PBE def2-TZVP RI def2/J",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.5 Nucleus-independent chemical shielding / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:a797e9c9e3179d88",
      "name": "ZORA",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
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
      "nmr",
      "zora",
      "output"
    ],
    "matched": [
      "nmr",
      "zora",
      "output"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:b05923d18df30213",
      "name": "%output",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "output"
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
      "uid": "environmentvariable:a797e9c9e3179d88",
      "name": "ZORA",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0",
      "matched_literals": [
        "zora"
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


## output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121204_48bbe822/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121204_48bbe822/answer.md
Question: ZORA NMR shielding calculation: does ORCA compute NMR chemical shielding with ZORA relativistic Hamiltonian automatically, and how to print the full shielding tensor with isotropic and principal components
Answer excerpt:
# ORCA manual KG answer

## Question

ZORA NMR shielding calculation: does ORCA compute NMR chemical shielding with ZORA relativistic Hamiltonian automatically, and how to print the full shielding tensor with isotropic and principal components

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

## [Conceptual context] ZORA @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
ZORA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute relaxed or unrelaxed AUTOCI response properties: For single-reference methods (CCSD and CCSD(T)), some response properties could be calculated via the analytic derivative scheme... Tasks labelled with (*†*) are optional - they are only required for the "relaxed" scheme of computing response properties... Generally, we believe that for electricfield dependent properties like polarizabilities, inclusion of orbital relaxation does not necessarily lead to more accurate values compared with experiments. However it is generally regarded essential to
- [SyntaxOption] NMRShielding: NMRShielding 1 # for c
...CONTENT_TRUNCATED...
with the Nuclei keyword
2 # for all nuclei, equivalent to the 'NMR' simple input

## [SyntaxPattern] NMR Shielding (GIAO) @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
TABLE[Response Property | Reference | Correlation | Orbital Response] :: ... ; NMR Shielding (GIAO) | RHF<br>RHF | CCSD<br>CCSD(T) | Unrelaxed / Relaxed<br>Unrelaxed / Relaxed ; UHF | CCSD | Unrelaxed / Relaxed

## [SyntaxPattern] !TPSS pcSseg-3 autoaux tightscf NMR @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0
```\n!TPSS pcSseg-3 autoaux tightscf NMR\n```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:3acc04fb854f7a37
- environmentvariable:a797e9c9e3179d88
- section:b3e900677bcd5b07
- option:4fd82e1e4943608b
- pattern:b4dfbb955cc66961
- pattern:83e529f215fa20ae
- block:59557b3bea7a4fff: %autoci | SyntaxBlock | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.2 Basis Usage _ List of Features / ORCA_manual_6_1_0
- command:b430340724d40128: ! UHF cc-pVTZ G-Tensor ExtremeSCF AUTOCI-CCSD(T) | SyntaxCommand | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: zora, nmr
- matched: nmr, zora
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:3acc04fb854f7a37: NMR
- environmentvariable:a797e9c9e3179d88: ZORA
- pattern:b4dfbb955cc66961: NMR Shielding (GIAO)
- section:b3e900677bcd5b07: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "environmentvariable:a797e9c9e3179d88"
    },
    {
      "uid": "section:b3e900677bcd5b07"
    },
    {
      "uid": "option:4fd82e1e4943608b"
    },
    {
      "uid": "pattern:b4dfbb955cc66961"
    },
    {
      "uid": "pattern:83e529f215fa20ae"
    },
    {
      "uid": "block:59557b3bea7a4fff",
      "name": "%autoci",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.2 Basis Usage _ List of Features / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:b430340724d40128",
      "name": "! UHF cc-pVTZ G-Tensor ExtremeSCF AUTOCI-CCSD(T)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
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
      "zora",
      "nmr"
    ],
    "matched": [
      "nmr",
      "zora"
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
      "uid": "environmentvariable:a797e9c9e3179d88",
      "name": "ZORA",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0",
      "matched_literals": [
        "zora"
      ]
    },
    {
      "uid": "pattern:b4dfbb955cc66961",
      "name": "NMR Shielding (GIAO)",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:b3e900677bcd5b07",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121222_1c09adf3/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121222_1c09adf3/answer.md
Question: How to activate the ZORA scalar relativistic Hamiltonian in ORCA and use ZORA-def2-TZVP basis for NMR shielding; is the ZORA keyword required separately from the ZORA-def2 basis name
Answer excerpt:
# ORCA manual KG answer

## Question

How to activate the ZORA scalar relativistic Hamiltonian in ORCA and use ZORA-def2-TZVP basis for NMR shielding; is the ZORA keyword required separately from the ZORA-def2 basis name

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nmr, zoradef2. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Use ZORA with ZORA-def2-TZVP and SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
! ZORA ZORA-def2-TZVP SARC/J

## [Conceptual context] ZORA @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
ZORA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Use ZORA with ZORA-def2-TZVP and SARC/J: ! ZORA ZORA-def2-TZVP SARC/J
- [SyntaxOption] ModelDens: ModelDens rhoZORA
- [SyntaxOption] ModelPot: ModelPot 1,1,1,1
- [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J: ``` ! ZORA ZORA-def2-TZVP SARC/J
- [TemplateVariable] IntAcc parameter: higher IntAcc parameter

## [SyntaxOption] ZORA @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxCommand] ! NMR @ 6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0
`! NMR`

## [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
``` ! ZORA ZORA-def2-TZVP SARC/J

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- workflow:40806e1bdf40c247
- environmentvariable:a797e9c9e3179d88
- section:f58417501a125f27
- option:a797e9c9e3179d88
- command:6038da487cdbd258
- command:9e70cf51fe31a141
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
- templatevar:a797e9c9e3179d88: ZORA | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: zora, zoradef2tzvp, nmr, zoradef2
- matched: zoradef2tzvp, zora
- missing: nmr, zoradef2
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- environmentvariable:a797e9c9e3179d88: ZORA
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J
- command:6038da487cdbd258: ! NMR

Sources:
{
  "citations": [
    {
      "uid": "workflow:40806e1bdf40c247"
    },
    {
      "uid": "environmentvariable:a797e9c9e3179d88"
    },
    {
      "uid": "section:f58417501a125f27"
    },
    {
      "uid": "option:a797e9c9e3179d88"
    },
    {
      "uid": "command:6038da487cdbd258"
    },
    {
      "uid": "command:9e70cf51fe31a141"
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:a797e9c9e3179d88",
      "name": "ZORA",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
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
      "zora",
      "zoradef2tzvp",
      "nmr",
      "zoradef2"
    ],
    "matched": [
      "zoradef2tzvp",
      "zora"
    ],
    "missing": [
      "nmr",
      "zoradef2"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "zoradef2tzvp"
      ]
    },
    {
      "uid": "environmentvariable:a797e9c9e3179d88",
      "name": "ZORA",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0",
      "matched_literals": [
        "zora"
      ]
    },
    {
      "uid": "command:9e70cf51fe31a141",
      "name": "! ZORA ZORA-def2-TZVP SARC/J",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:6038da487cdbd258",
      "name": "! NMR",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121509_82b7c560/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121509_82b7c560/answer.md
Question: ZORA-def2-TZVP basis set usage in ORCA: must it be specified per element in %basis block or can it be used as a single keyword; is SARC/J the correct auxiliary basis for ZORA-def2-TZVP RIJCOSX
Answer excerpt:
# ORCA manual KG answer

## Question

ZORA-def2-TZVP basis set usage in ORCA: must it be specified per element in %basis block or can it be used as a single keyword; is SARC/J the correct auxiliary basis for ZORA-def2-TZVP RIJCOSX

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: basis, single. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SARC/J @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0
e.g. ! def2/J SARC/J

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] **Note:** *SARC/J is the general-purpose Coulomb-fitting auxiliary for all SARC orbital basis...: **Note:** *SARC/J is the general-purpose Coulomb-fitting auxiliary for all SARC orbital basis...
- [SyntaxOption] -s: The "-s" variants, e.g. x2c-TZVPall-s, are augmented with additional tight functions for NMR shielding calculations.
- [SyntaxOption] -2c: The "- 2c" variants, e.g. x2c-TZVPall-2c, are intended for two-component calculations including spin-orbit coupling
- [SyntaxOption] /JK: Each basis set has a large dedicated /JK auxiliary basis set for simultaneous Coulomb and exchange fitting
- [SyntaxOption] old-: the origin of the legacy definitions with the prefix "old-"
- [SyntaxOption] finite nucleus: optimized for the DKH3 Hamiltonian and finite nucleus
- [TemplateVariable] AutoAux: Suitable auxiliary basis options like SARC
...CONTENT_TRUNCATED...
plateVariable] ZORA-def2-TZVP @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxCommand] !RIJCOSX @ 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / 2.8.4 RIJCOSX / ORCA_manual_6_1_0
The RIJCOSX approximation can be invoked by the !RIJCOSX keyword:

## [SyntaxOption] SARC/J @ 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0
When scalar relativistic Hamiltonians are used with all-electron basis sets, then SARC/J can be chosen as a general-purpose auxiliary basis set.

## [SyntaxCommand] ! RIJCOSX @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
! RHF RI-MP2 RIJCOSX def2-TZVP def2/J def2-TZVP/C TightSCF

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:53ac355e8355d0a0
- section:675c910eced6e742
- templatevar:930b2c7de7b9e72c
- command:3c6b93b685f76706
- option:53ac355e8355d0a0
- command:2d6d3a9d30bda3a5
- pattern:48d9b11d285af2ab: SARC basis-set family | SyntaxPattern | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
- command:2339a713e6cc9d8d: ! RIJCOSX def2-TZVP/C NOTRAH | SyntaxCommand | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: zoradef2tzvp, basis, sarcj, rijcosx, single
- matched: sarcj, zoradef2tzvp, rijcosx
- missing: basis, single
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:2d6d3a9d30bda3a5: ! RIJCOSX
- concept:53ac355e8355d0a0: SARC/J
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- pattern:48d9b11d285af2ab: SARC basis-set family

Sources:
{
  "citations": [
    {
      "uid": "concept:53ac355e8355d0a0"
    },
    {
      "uid": "section:675c910eced6e742"
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c"
    },
    {
      "uid": "command:3c6b93b685f76706"
    },
    {
      "uid": "option:53ac355e8355d0a0"
    },
    {
      "uid": "command:2d6d3a9d30bda3a5"
    },
    {
      "uid": "pattern:48d9b11d285af2ab",
      "name": "SARC basis-set family",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:2339a713e6cc9d8d",
      "name": "! RIJCOSX def2-TZVP/C NOTRAH",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0"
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
      "zoradef2tzvp",
      "basis",
      "sarcj",
      "rijcosx",
      "single"
    ],
    "matched": [
      "sarcj",
      "zoradef2tzvp",
      "rijcosx"
    ],
    "missing": [
      "basis",
      "single"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:2d6d3a9d30bda3a5",
      "name": "! RIJCOSX",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0",
      "matched_literals": [
        "rijcosx"
      ]
    },
    {
      "uid": "concept:53ac355e8355d0a0",
      "name": "SARC/J",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0",
      "matched_literals": [
        "sarcj"
      ]
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "zoradef2tzvp"
      ]
    },
    {
      "uid": "pattern:48d9b11d285af2ab",
      "name": "SARC basis-set family",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121524_3ee634a8/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121524_3ee634a8/answer.md
Question: Does ORCA automatically recontract standard def2-TZVP basis sets for ZORA when the ZORA scalar relativistic Hamiltonian is active, so that ! ZORA PBE0 def2-TZVP works for heavy elements like Pt
Answer excerpt:
# ORCA manual KG answer

## Question

Does ORCA automatically recontract standard def2-TZVP basis sets for ZORA when the ZORA scalar relativistic Hamiltonian is active, so that ! ZORA PBE0 def2-TZVP works for heavy elements like Pt

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: zora, pbe0. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Optimize an excited-state geometry with DeltaSCF: Let's begin by trying to converge to the first excited state of formaldehyde and optimize the geometry in that electronic state ... !PBE DEF2-TZVP OPT FREQ DELTASCF UHF
- [SyntaxCommand] !wB97M-D4: !wB97M-D4 DEF2-TZVP DELTASCF UHF OPT FREQ %SCF ALPHACONF 0,1 END * XYZ 0 1 C 0.00000 0.00000 -0.60298 O -0.74131 -0.10909 0.45746 H 0.00000 0.93467 -1.18217 H 0.00000 -0.93467 -1.18217 *
- [SyntaxCommand] !UKS: !UKS aug-cc-pVDZ PBE DeltaSCF
- [SyntaxCommand] !SOSCF: !SOSCF NoDIIS NoTRAH
- [SyntaxCommand] !SCFCheckGrad: !SCFCheckGrad

## [SyntaxCommand] ! def2-TZVP @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
! def2-TZVP

## [SyntaxCommand] !PBE0 @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0
!PBE0 DEF2-SVP TIGHTSCF

## [SyntaxPattern] !PBE0 DEF2-TZVP DELTASCF NODIIS UHF @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
!PBE0 DEF2-TZVP DELTASCF NODIIS UHF

## [SyntaxParameter] PBE0-D3/def2-TZVP @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.2 Example_ LED analysis of intermolecular interactions / ORCA_manual_6_1_0
optimized at the PBE0-D3/def2-TZVP level

## [SyntaxPattern] !PBE DEF2-TZVP OPT FREQ DELTASCF UHF %SCF ALPHACONF 0,1 END * XYZ 0 1 @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
!PBE DEF2-TZVP OPT FREQ DELTASCF UHF %SCF ALPHACONF 0,1 END * XYZ 0 1 C 0.000000 0.000000 -0.602985 O 0.000000 0.000000 0.605394 H 0.000000 0.934673 -1.182175 H 0.000000 -0.934673 -1.182175 *

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:cc5f443adbe114fb
- command:cca72a980e7b8602
- command:82b9c8f2e6db93d8
- pattern:a1884b98e57e2fa4
- param:b177666a669f0f39
- pattern:333b1dbbf98758f1
- pattern:64cd49ad37a2ea35: !PBE DEF2-TZVP OPT FREQ DELTASCF UHF | SyntaxPattern | 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
- option:d7c95dd61cc35884: Basis | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: def2tzvp, zora, pbe0
- matched: def2tzvp
- missing: zora, pbe0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:cca72a980e7b8602: ! def2-TZVP
- pattern:a1884b98e57e2fa4: !PBE0 DEF2-TZVP DELTASCF NODIIS UHF
- section:cc5f443adbe114fb: Same-section syntax evidence
- pattern:64cd49ad37a2ea35: !PBE DEF2-TZVP OPT FREQ DELTASCF UHF

Sources:
{
  "citations": [
    {
      "uid": "section:cc5f443adbe114fb"
    },
    {
      "uid": "command:cca72a980e7b8602"
    },
    {
      "uid": "command:82b9c8f2e6db93d8"
    },
    {
      "uid": "pattern:a1884b98e57e2fa4"
    },
    {
      "uid": "param:b177666a669f0f39"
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
      "uid": "option:d7c95dd61cc35884",
      "name": "Basis",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0"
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
      "def2tzvp",
      "zora",
      "pbe0"
    ],
    "matched": [
      "def2tzvp"
    ],
    "missing": [
      "zora",
      "pbe0"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:cca72a980e7b8602",
      "name": "! def2-TZVP",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "def2tzvp"
      ]
    },
    {
      "uid": "pattern:a1884b98e57e2fa4",
      "name": "!PBE0 DEF2-TZVP DELTASCF NODIIS UHF",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:cc5f443adbe114fb",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:64cd49ad37a2ea35",
      "name": "!PBE DEF2-TZVP OPT FREQ DELTASCF UHF",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121718_024f3d74/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/evidence/kg_queries/20260910_121718_024f3d74/answer.md
Question: SARC-ZORA-TZVP basis set for heavy transition metals: all-electron basis compatible with ZORA scalar relativistic Hamiltonian for Pt, and SARC/J auxiliary basis for RIJCOSX
Answer excerpt:
# ORCA manual KG answer

## Question

SARC-ZORA-TZVP basis set for heavy transition metals: all-electron basis compatible with ZORA scalar relativistic Hamiltonian for Pt, and SARC/J auxiliary basis for RIJCOSX

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: rijcosx. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SARC/J @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0
e.g. ! def2/J SARC/J

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Choose a relativistic basis set for a scalar-relativistic ORCA calculation: Scalar-relativistic calculations with the DKH, ZORA or X2C approaches typically require specifically optimized or recontracted basis sets... ORCA provides various suitable basis sets for such calculations like the recontracted Karlsruhe, the SARC, and SARC2, and various optimized all-electron correlation-consistent basis sets.
- [SyntaxOption] -s: The "-s" variants, e.g. x2c-TZVPall-s, are augmented with additional tight functions for NMR shielding calculations.
- [SyntaxOption] -2c: The "- 2c" variants, e.g. x2c-TZVPall-2c, are intended for two-component calculations including spin-orbit coupling
- [SyntaxOption] /JK: Each basis set has a large dedicated /JK auxiliary basis set for simultaneous Coulomb and exchange fitting
- [SyntaxOption] old-: the origin of the legacy definition
...CONTENT_TRUNCATED...
ments / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
SARC-DKH-SVP | Hf–Hg | DKH2 ; SARC-DKH-TZVP | Rb–Rn, | DKH2 ; SARC-ZORA-SVP ... | ZORA

## [SyntaxOption] ZORA @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxOption] SARC/J @ 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0
When scalar relativistic Hamiltonians are used with all-electron basis sets, then SARC/J can be chosen as a general-purpose auxiliary basis set.

## [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
``` ! ZORA ZORA-def2-TZVP SARC/J

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:53ac355e8355d0a0
- section:675c910eced6e742
- pattern:48d9b11d285af2ab
- option:a797e9c9e3179d88
- option:53ac355e8355d0a0
- command:9e70cf51fe31a141
- usecase:757212d174cedd76: Use one-center approximation for analytic gradients or Hessians in DKH and ZORA | UseCase | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.2 Approximate Relativistic Hamiltonians / ORCA_manual_6_1_0
- templatevar:53ac355e8355d0a0: SARC/J | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: sarczoratzvp, zora, sarcj, rijcosx
- matched: sarcj, zora, sarczoratzvp
- missing: rijcosx
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- pattern:48d9b11d285af2ab: SARC basis-set family
- option:a797e9c9e3179d88: ZORA
- concept:53ac355e8355d0a0: SARC/J
- section:675c910eced6e742: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:53ac355e8355d0a0"
    },
    {
      "uid": "section:675c910eced6e742"
    },
    {
      "uid": "pattern:48d9b11d285af2ab"
    },
    {
      "uid": "option:a797e9c9e3179d88"
    },
    {
      "uid": "option:53ac355e8355d0a0"
    },
    {
      "uid": "command:9e70cf51fe31a141"
    },
    {
      "uid": "usecase:757212d174cedd76",
      "name": "Use one-center approximation for analytic gradients or Hessians in DKH and ZORA",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.2 Approximate Relativistic Hamiltonians / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:53ac355e8355d0a0",
      "name": "SARC/J",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "sarczoratzvp",
      "zora",
      "sarcj",
      "rijcosx"
    ],
    "matched": [
      "sarcj",
      "zora",
      "sarczoratzvp"
    ],
    "missing": [
      "rijcosx"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "pattern:48d9b11d285af2ab",
      "name": "SARC basis-set family",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0",
      "matched_literals": [
        "sarczoratzvp"
      ]
    },
    {
      "uid": "option:a797e9c9e3179d88",
      "name": "ZORA",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "zora"
      ]
    },
    {
      "uid": "concept:53ac355e8355d0a0",
      "name": "SARC/J",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0",
      "matched_literals": [
        "sarcj"
      ]
    },
    {
      "uid": "section:675c910eced6e742",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0"
    }
  ]
}

