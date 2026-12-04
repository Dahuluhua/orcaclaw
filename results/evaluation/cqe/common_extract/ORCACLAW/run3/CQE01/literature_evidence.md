## output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_105650_6e7bdd15/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_105650_6e7bdd15/answer.md
Question: How to request NMR shielding constants (chemical shifts) in ORCA 6.0, including the %NMR block and how NMR shielding is activated for a specific nucleus, and how ZORA scalar relativistic treatment is enabled with the appropriate basis
Answer excerpt:
# ORCA manual KG answer

## Question

How to request NMR shielding constants (chemical shifts) in ORCA 6.0, including the %NMR block and how NMR shielding is activated for a specific nucleus, and how ZORA scalar relativistic treatment is enabled with the appropriate basis

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] NMRShielding option @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword

## [Conceptual context] ZORA @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
ZORA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute relaxed or unrelaxed AUTOCI response properties: For single-reference methods (CCSD and CCSD(T)), some response properties could be calculated via the analytic derivative scheme... Tasks labelled with (*†*) are optional - they are only required for the "relaxed" scheme of computing response properties... Generally, we believe that for electricfield dependent properties like polarizabilities, inclusion of orbital relaxation d
...CONTENT_TRUNCATED...
ipquad: polardipquad true # dipole-quadrupole polarizability
- [SyntaxOption] SOCType: SOCType 1
SOCType 3
- [SyntaxOption] Zeff[7]: Zeff[7] = 4.55 # N
- [SyntaxCommand] ! AUTOCI-CCSD(T) NMR pcsseg-4 cc-pwc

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

- concept:528fcf288e9f7861
- environmentvariable:a797e9c9e3179d88
- section:b3e900677bcd5b07
- command:6038da487cdbd258
- option:4fd82e1e4943608b
- command:952964292ccd059c
- block:6d223b66c3dccfe4: %eprnmr | SyntaxBlock | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
- block:1ed9b8a9f5d53404: %qmmm | SyntaxBlock | 3 Model Chemistries / 3.24 Molecular Mechanics / 3.24.1 Combining the MM module with other ORCA Features / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, zora
- matched: nmr, zora
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:6038da487cdbd258: ! NMR
- environmentvariable:a797e9c9e3179d88: ZORA
- option:4fd82e1e4943608b: NMRShielding
- section:b3e900677bcd5b07: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:528fcf288e9f7861"
    },
    {
      "uid": "environmentvariable:a797e9c9e3179d88"
    },
    {
      "uid": "section:b3e900677bcd5b07"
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
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:1ed9b8a9f5d53404",
      "name": "%qmmm",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.24 Molecular Mechanics / 3.24.1 Combining the MM module with other ORCA Features / ORCA_manual_6_1_0"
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
      "zora"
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
      "uid": "command:6038da487cdbd258",
      "name": "! NMR",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0",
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
    },
    {
      "uid": "section:b3e900677bcd5b07",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_105659_5dc704bd/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_105659_5dc704bd/answer.md
Question: Exact ORCA 6.0 input syntax for DFT NMR chemical shieldings: the %NMR block with Nuclei option to select a specific nucleus, and the Shielding keyword. Also how to run ZORA with NMR (ZORA keyword plus ZORA-def2-TZVP basis and what the special integration grid requirement is)
Answer excerpt:
# ORCA manual KG answer

## Question

Exact ORCA 6.0 input syntax for DFT NMR chemical shieldings: the %NMR block with Nuclei option to select a specific nucleus, and the Shielding keyword. Also how to run ZORA with NMR (ZORA keyword plus ZORA-def2-TZVP basis and what the special integration grid requirement is)

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

Exact canonical literal coverage: partial; missing: dft, nmr, nuclei. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] ZORA @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
ZORA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a DSD-PBEP86 shielding and polarizability calculation with DLPNO-MP2: ! DLPNO-DSD-PBEP86/2013 D3BJ def2-TZVP def2-TZVP/C TightSCF NoFrozenCore
! RIJCOSX def2/J DefGrid3
! NMR
%elprop Polar 1 end
%eprnmr
GIAO_2el GIAO_2el_RIJCOSX
end
*xyzfile 0 1 geometry.xyz

## [SyntaxOption] NMRShielding @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword
2 # for all nuclei, equivalent to the 'NMR' simple input

## [TemplateVariable] ZORA-def2-TZVP @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
``` ! ZORA ZORA-def2-TZVP SARC/J

## [SyntaxCommand] ! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:db4956d643d590c1
- environmentvariable:a797e9c9e3179d88
- section:e7efd5f5ca9d64eb
- option:4fd82e1e4943608b
- templatevar:930b2c7de7b9e72c
- command:9e70cf51fe31a141
- command:952964292ccd059c
- option:26d71b21fde006e6: DLPNO-MP2 | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.11 Which Methods Need Which Basis Sets_ / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: dft, nmr, zora, zoradef2tzvp, nuclei
- matched: zoradef2tzvp, zora
- missing: dft, nmr, nuclei
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- environmentvariable:a797e9c9e3179d88: ZORA
- command:952964292ccd059c: ! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR
- option:4fd82e1e4943608b: NMRShielding

Sources:
{
  "citations": [
    {
      "uid": "concept:db4956d643d590c1"
    },
    {
      "uid": "environmentvariable:a797e9c9e3179d88"
    },
    {
      "uid": "section:e7efd5f5ca9d64eb"
    },
    {
      "uid": "option:4fd82e1e4943608b"
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c"
    },
    {
      "uid": "command:9e70cf51fe31a141"
    },
    {
      "uid": "command:952964292ccd059c"
    },
    {
      "uid": "option:26d71b21fde006e6",
      "name": "DLPNO-MP2",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.11 Which Methods Need Which Basis Sets_ / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:db4956d643d590c1",
      "statement": "Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:",
      "name": "ORCA 6.1",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.19 CASSCF and DFT / ORCA_manual_6_1_0",
      "version_fields": []
    }
  ],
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
      "dft",
      "nmr",
      "zora",
      "zoradef2tzvp",
      "nuclei"
    ],
    "mat
...CONTENT_TRUNCATED...
"missing": [
      "dft",
      "nmr",
      "nuclei"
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
      "uid": "command:952964292ccd059c",
      "name": "! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:4fd82e1e4943608b",
      "name": "NMRShielding",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_105715_51231d7d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_105715_51231d7d/answer.md
Question: ORCA NMR chemical shielding block: how to select a single nucleus (Nuclei keyword) and the %eprnmr block for GIAO NMR shieldings, and where the computed shielding tensor and isotropic shielding constant sigma are printed for each atom
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NMR chemical shielding block: how to select a single nucleus (Nuclei keyword) and the %eprnmr block for GIAO NMR shieldings, and where the computed shielding tensor and isotropic shielding constant sigma are printed for each atom

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting from ORCA 5.0, the default treatment for g-tensor calculations gauge is the GIAO approach ... GIAOs are not currently available with CASSCF linear response and a common gauge origin must be provided in the %eprnmr block ... The origin may be modified with the keyword ori inside the %eprnmr input block.

Exact canonical literal coverage: partial; missing: giao, shielding. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] eprnmr @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0
In ORCA the treatment of τ in GIAO-based calculations is chosed as follows %eprnmr ... end

## [Conceptual context] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a sequence of closely related ORCA jobs on the same molecule: The section says ORCA supports input files with mul
...CONTENT_TRUNCATED...
DEF2-SVP TightSCF KeepInts: Code block line: "! LSD DEF2-SVP TightSCF KeepInts"

## [SyntaxOption] Nuclei @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
Nuclei = all C { shift }
Nuclei = all H { shift }

## [SyntaxPattern] Nuclei = all O {srot, ist=17} @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
Nuclei = all O {srot, ist=17}

## [SyntaxBlock] %eprnmr @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
Code block line: "%eprnmr gtensor 1 end"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- usecase:835effbc52eb8baf
- module:6c6f033906cd6478
- environmentvariable:3acc04fb854f7a37
- section:6df6572487b06af6
- option:709b38b27304df62
- pattern:89c2b8ebf6a7f184
- block:6d223b66c3dccfe4
- pattern:83e529f215fa20ae: !TPSS pcSseg-3 autoaux tightscf NMR | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting from ORCA 5.0, the default treatment for g-tensor calculations gauge is the GIAO approach ... GIAOs are not currently available with CASSCF linear response and a common gauge origin must be provided in the %eprnmr block ... The origin may be modified with the keyword ori inside the %eprnmr input block.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, eprnmr, giao, shielding, nuclei
- matched: nmr, nuclei, eprnmr
- missing: giao, shielding
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:709b38b27304df62: Nuclei
- environmentvariable:3acc04fb854f7a37: NMR
- module:6c6f033906cd6478: eprnmr
- block:6d223b66c3dccfe4: %eprnmr

Sources:
{
  "citations": [
    {
      "uid": "usecase:835effbc52eb8baf"
    },
    {
      "uid": "module:6c6f033906cd6478"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "section:6df6572487b06af6"
    },
    {
      "uid": "option:709b38b27304df62"
    },
    {
      "uid": "pattern:89c2b8ebf6a7f184"
    },
    {
      "uid": "block:6d223b66c3dccfe4"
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
  "version_evidence": [
    {
      "uid": "usecase:835effbc52eb8baf",
      "statement": "Starting from ORCA 5.0, the default treatment for g-tensor calculations gauge is the GIAO approach ... GIAOs are not currently available with CASSCF linear response and a common gauge origin must be provided in the %eprnmr block ... The origin may be modified with the keyword ori inside the %eprnmr input block.",
      "name": "Choose a gauge-origin treatment for g-tensor calculations",
      "kind": "UseCase",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "5 Spectroscopy and Properties / 5.24 Electron Paramagnetic Resonance (EPR) Parameters / 5.24.1 The g-Tensor / ORCA_manual_6_1_0",
      "version_fields":
...CONTENT_TRUNCATED...
rnmr"
    ],
    "missing": [
      "giao",
      "shielding"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:709b38b27304df62",
      "name": "Nuclei",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0",
      "matched_literals": [
        "nuclei"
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
      "uid": "module:6c6f033906cd6478",
      "name": "eprnmr",
      "kind": "Module",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0",
      "matched_literals": [
        "eprnmr"
      ]
    },
    {
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_105716_bfa71c38/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_105716_bfa71c38/answer.md
Question: ORCA DFT NMR shielding with GIAO for transition metals: how to set the special integration grid (e.g. IntAcc or SpecialGridIntAcc) for ZORA and NMR, and the Shielding keyword syntax in the %eprnmr block
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA DFT NMR shielding with GIAO for transition metals: how to set the special integration grid (e.g. IntAcc or SpecialGridIntAcc) for ZORA and NMR, and the Shielding keyword syntax in the %eprnmr block

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

Exact canonical literal coverage: partial; missing: dft. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SPECIALGRIDINTACC @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0
SPECIALGRIDINTACC

## [Conceptual context] However for very problematic cases it can be increased by controlling the SPECIALGRIDINTACC f... @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0
However for very problematic cases it can be increased by controlling the SPECIALGRIDINTACC f...

Related or per-literal evidence (must not be combined into the requested structure):

## [EnvironmentVariable] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

## [EnvironmentVariable] GIAO @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0
GIAO

## [TemplateVariable] IntAcc parameter @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
higher IntAcc parameter

## [Concept] radial integration accuracy @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.6 Basis Sets in Relativistic Calculations / ORCA_manual_6_1_0
increase the radial integration accuracy (IntAcc).

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:db4956d643d590c1
- environmentvariable:bd0cd6cbfd983de5
- problem:3bc95f5848284a04
- environmentvariable:3acc04fb854f7a37
- environmentvariable:9e9deabf6b67216c
- templatevar:74c0f1a730f1f8db
- concept:5c89bc6dea7cfe69
- pattern:83e529f215fa20ae: !TPSS pcSseg-3 autoaux tightscf NMR | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: dft, nmr, giao, intacc, specialgridintacc
- matched: specialgridintacc, nmr, giao, intacc
- missing: dft
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:bd0cd6cbfd983de5: SPECIALGRIDINTACC
- environmentvariable:3acc04fb854f7a37: NMR
- environmentvariable:9e9deabf6b67216c: GIAO
- templatevar:74c0f1a730f1f8db: IntAcc parameter

Sources:
{
  "citations": [
    {
      "uid": "concept:db4956d643d590c1"
    },
    {
      "uid": "environmentvariable:bd0cd6cbfd983de5"
    },
    {
      "uid": "problem:3bc95f5848284a04"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c"
    },
    {
      "uid": "templatevar:74c0f1a730f1f8db"
    },
    {
      "uid": "concept:5c89bc6dea7cfe69"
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
  "version_evidence": [
    {
      "uid": "concept:db4956d643d590c1",
      "statement": "Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:",
      "name": "ORCA 6.1",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.19 CASSCF and DFT / ORCA_manual_6_1_0",
      "version_fields": []
    }
  ],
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
      "dft",
      "nm
...CONTENT_TRUNCATED...
],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:bd0cd6cbfd983de5",
      "name": "SPECIALGRIDINTACC",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "specialgridintacc"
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
      "uid": "environmentvariable:9e9deabf6b67216c",
      "name": "GIAO",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0",
      "matched_literals": [
        "giao"
      ]
    },
    {
      "uid": "templatevar:74c0f1a730f1f8db",
      "name": "IntAcc parameter",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0",
      "matched_literals": [
        "intacc"
      ]
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_110256_6536358d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_110256_6536358d/answer.md
Question: What ZORA-relativistic basis set should be used for heavy transition metals like platinum (Pt) in ORCA 6.0, since ZORA-def2-TZVP has no contraction for Pt? SARC-ZORA-TZVP or SARC basis set for 5d transition metals
Answer excerpt:
# ORCA manual KG answer

## Question

What ZORA-relativistic basis set should be used for heavy transition metals like platinum (Pt) in ORCA 6.0, since ZORA-def2-TZVP has no contraction for Pt? SARC-ZORA-TZVP or SARC basis set for 5d transition metals

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: zorarelativistic, sarc, 5d. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] **Tip:** The x2c/J and AutoAux auxiliary basis set options can be used for these basis sets. @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
**Tip:** The x2c/J and AutoAux auxiliary basis set options can be used for these basis sets.

## [Conceptual context] Use ZORA with ZORA-def2-TZVP and SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
! ZORA ZORA-def2-TZVP SARC/J

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Use ZORA with ZORA-def2-TZVP and SARC/J: ! ZORA ZORA-def2-TZVP SARC/J
- [SyntaxOption] ModelDens: ModelDens rhoZORA
- [SyntaxOption] ModelPot: ModelPot 1,1,1,1
- [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J: ``` ! ZORA ZORA-def2-TZVP SARC/J
- [TemplateVariable] IntAcc parameter: higher IntAcc parameter

## [TemplateVariable] ZORA-def2-TZVP @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxPattern] SARC basis-set family @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
SARC-DKH-SVP | Hf–Hg | DKH2 ; SARC-DKH-TZVP | Rb–Rn, | DKH2 ; SARC-ZORA-SVP ... | ZORA

## [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
``` ! ZORA ZORA-def2-TZVP SARC/J

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- workflowstep:b15e3ed12beff6d9
- workflow:40806e1bdf40c247
- section:f58417501a125f27
- templatevar:930b2c7de7b9e72c
- pattern:48d9b11d285af2ab
- command:9e70cf51fe31a141
- usecase:536016ed5c83f61a: TPSS optimization with ZORA | UseCase | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
- concept:d7109f6d62e30fcd: Relativistic calculations | Concept | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: zorarelativistic, zoradef2tzvp, sarczoratzvp, sarc, 5d
- matched: zoradef2tzvp, sarczoratzvp
- missing: zorarelativistic, sarc, 5d
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- pattern:48d9b11d285af2ab: SARC basis-set family
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- usecase:536016ed5c83f61a: TPSS optimization with ZORA
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:b15e3ed12beff6d9"
    },
    {
      "uid": "workflow:40806e1bdf40c247"
    },
    {
      "uid": "section:f58417501a125f27"
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c"
    },
    {
      "uid": "pattern:48d9b11d285af2ab"
    },
    {
      "uid": "command:9e70cf51fe31a141"
    },
    {
      "uid": "usecase:536016ed5c83f61a",
      "name": "TPSS optimization with ZORA",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:d7109f6d62e30fcd",
      "name": "Relativistic calculations",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / ORCA_manual_6_1_0"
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
      "zorarelativistic",
      "zoradef2tzvp",
      "sarczoratzvp",
      "sarc",
      "5d"
    ],
    "matched": [
      "zoradef2tzvp",
      "sarczoratzvp"
    ],
    "missing": [
      "zorarelativistic",
      "sarc",
      "5d"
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
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "zoradef2tzvp"
      ]
    },
    {
      "uid": "usecase:536016ed5c83f61a",
      "name": "TPSS optimization with ZORA",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:9e70cf51fe31a141",
      "name": "! ZORA ZORA-def2-TZVP SARC/J",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_110317_082f30a9/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_110317_082f30a9/answer.md
Question: ORCA %basis block syntax to assign different basis sets to different elements (NewGTO element basis), for assigning SARC-ZORA-TZVP to Pt and ZORA-def2-TZVP to Cl
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %basis block syntax to assign different basis sets to different elements (NewGTO element basis), for assigning SARC-ZORA-TZVP to Pt and ZORA-def2-TZVP to Cl

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## %basis: [Concept] basis block @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
%basis
NewGTO

## NewGTO: [UseCase] NewGTO 8 # New basis for oxygen. @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0
NewGTO 8 # New basis for oxygen.

No direct graph match was found for: SARC-ZORA-TZVP

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 16
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:206c8576c29c0f1e
- usecase:9053faf4e01b4677
- pattern:48d9b11d285af2ab: SARC basis-set family | SyntaxPattern | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
- param:75d4c370add76f86: "def2-TZVP" | SyntaxParameter | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0
- pattern:ac7bffe8f32c4f2a: simple-input basis keyword selection | SyntaxPattern | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J | SyntaxCommand | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
- option:53ac355e8355d0a0: SARC/J | SyntaxOption | 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: basis, newgto, sarczoratzvp, zoradef2tzvp
- matched: zoradef2tzvp, sarczoratzvp
- missing: basis, newgto
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- pattern:48d9b11d285af2ab: SARC basis-set family
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- concept:206c8576c29c0f1e: basis block
- usecase:9053faf4e01b4677: NewGTO 8 # New basis for oxygen.

Sources:
{
  "citations": [
    {
      "uid": "concept:206c8576c29c0f1e"
    },
    {
      "uid": "usecase:9053faf4e01b4677"
    },
    {
      "uid": "pattern:48d9b11d285af2ab",
      "name": "SARC basis-set family",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:75d4c370add76f86",
      "name": "\"def2-TZVP\"",
      "kind": "SyntaxParameter",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:ac7bffe8f32c4f2a",
      "name": "simple-input basis keyword selection",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:9e70cf51fe31a141",
      "name": "! ZORA ZORA-def2-TZVP SARC/J",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:53ac355e8355d0a0",
      "name": "SARC/J",
      "kind": "SyntaxOption",
...CONTENT_TRUNCATED...
,
    "matched": [
      "zoradef2tzvp",
      "sarczoratzvp"
    ],
    "missing": [
      "basis",
      "newgto"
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
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "zoradef2tzvp"
      ]
    },
    {
      "uid": "concept:206c8576c29c0f1e",
      "name": "basis block",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:9053faf4e01b4677",
      "name": "NewGTO 8 # New basis for oxygen.",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_111328_d0476256/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_185613_bceda83a/artifacts/evidence/kg_queries/20260911_111328_d0476256/answer.md
Question: Does ORCA include picture-change corrections (PCC) for NMR shielding constants in ZORA calculations? What keyword controls ZORA picture-change correction for NMR shielding, and is the NMRShielding or eprnmr Shielding computed with or without picture change in ZORA?
Answer excerpt:
# ORCA manual KG answer

## Question

Does ORCA include picture-change corrections (PCC) for NMR shielding constants in ZORA calculations? What keyword controls ZORA picture-change correction for NMR shielding, and is the NMRShielding or eprnmr Shielding computed with or without picture change in ZORA?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: pcc. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] NMRShielding option @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword

## [Conceptual context] ZORA @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
ZORA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Set ModelDens to rhoZORA in %rel: %rel ModelPot 1,1,1,1 ModelDens rhoZORA end
- [SyntaxOption] ModelDens: ModelDens rhoZORA
- [SyntaxOption] ModelPot: ModelPot 1,1,1,1
- [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J: ``` ! ZORA ZORA-def2-TZVP SARC/J
- [TemplateVariable] auxiliary basis: ! ZORA ZORA-def2-TZVP SARC/J
- [TemplateVariable] IntAcc parameter: higher IntAcc parameter

## [SyntaxOption] NMRShielding @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword
2 # for all nuclei, equivalent to the 'NMR' simple input

## [SyntaxOption] ZORA @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
``` ! ZORA ZORA-def2-TZVP SARC/J

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:528fcf288e9f7861
- environmentvariable:a797e9c9e3179d88
- section:f58417501a125f27
- option:4fd82e1e4943608b
- option:a797e9c9e3179d88
- command:9e70cf51fe31a141
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
- block:6d223b66c3dccfe4: %eprnmr | SyntaxBlock | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: pcc, nmr, zora, nmrshielding
- matched: nmr, nmrshielding, zora
- missing: pcc
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4fd82e1e4943608b: NMRShielding
- environmentvariable:a797e9c9e3179d88: ZORA
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J
- section:f58417501a125f27: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:528fcf288e9f7861"
    },
    {
      "uid": "environmentvariable:a797e9c9e3179d88"
    },
    {
      "uid": "section:f58417501a125f27"
    },
    {
      "uid": "option:4fd82e1e4943608b"
    },
    {
      "uid": "option:a797e9c9e3179d88"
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
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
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
      "pcc",
      "nmr",
      "zora",
      "nmrshielding"
    ],
    "matched": [
      "nmr",
      "nmrshielding",
      "zora"
    ],
    "missing": [
      "pcc"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:4fd82e1e4943608b",
      "name": "NMRShielding",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr",
        "nmrshielding"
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
      "uid": "section:f58417501a125f27",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0"
    }
  ]
}

