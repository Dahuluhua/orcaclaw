## output/candidate_run_pna-tddft-comparison_p-nitroaniline_20260911_013813_c519d87f/artifacts/evidence/kg_queries/20260910_175906_1076f55c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_pna-tddft-comparison_p-nitroaniline_20260911_013813_c519d87f/artifacts/evidence/kg_queries/20260910_175906_1076f55c/answer.md
Question: What is the correct ORCA simple input keyword for the wB97X-D range-separated hybrid functional including dispersion correction?
Answer excerpt:
# ORCA manual KG answer

## Question

What is the correct ORCA simple input keyword for the wB97X-D range-separated hybrid functional including dispersion correction?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: missing; missing: wb97xd. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Generate AVAS starting orbitals for multiple chromophores independently: It is also possible to do the AVAS start MO generation for several systems independently and then re-orthonormalize all MOs at the end similar to [448]. This becomes interesting for generating starting orbitals for multiple π chromophores like the bridged bithiophene biradical
- [SyntaxOption] shell: TABLE[The same calculation can be started also by using the %scf] :: %scf ; avas ; system ; shell | 3, | 3, | 3, | 3, | 3
- [SyntaxOption] center: system center 0, 1, 2, 3, 4, 5, 10, 11, 12
- [SyntaxOption] type: type pz, pz, pz, pz, pz, pz, pz, pz, pz
- [SyntaxCommand] ! AVAS( Valence-F ): There is also a similar keyword for lanthanides and actinides. ! AVAS( Valence-F ) attempts to set up an active space with 7 f functions for each lanthanide or actinide atom in a molecule.
- [SyntaxCommand] ! AVAS(Valence-D): The keyword ! AVAS(Valence-D) seeks for all transition-metal atoms in the molecule and inserts a single minimal d basis function for each TM at

## [SyntaxCommand] ! wB97X-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ω
...CONTENT_TRUNCATED...
alence-D) @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0
The keyword ! AVAS(Valence-D) seeks for all transition-metal atoms in the molecule and inserts a single minimal d basis function for each TM atom.

## [SyntaxPattern] ! wB97X-3c / ! vDZP @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword:  
! wB97X-3c  
The vDZP basis set alone is utilized as follows (note that the corresponding large-core ECPs are called automatically):  
! vDZP

## [SyntaxPattern] * or (d) @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
* or (d) adds one set of first polarization functions on all atoms except H

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- section:38479f202201aa1a
- command:85df97fc9f7337db
- command:a076083ddce28bcb
- command:927e8cf1e1ee7186
- pattern:f3713d718834af06
- pattern:14b3a3accf9c9898
- usecase:794a749a1cb93917: Use ωB97X-3c | UseCase | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
- concept:397a1b87048d5e94: AVAS(Double-D) | Concept | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: missing
- reason: no_requested_literal_has_an_exact_canonical_match
- requested: wb97xd
- matched: none
- missing: wb97xd
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:85df97fc9f7337db: ! wB97X-3c
- command:a076083ddce28bcb: ! AVAS(Double-D)
- section:38479f202201aa1a: Same-section syntax evidence
- command:927e8cf1e1ee7186: ! AVAS(Valence-D)

Sources:
{
  "citations": [
    {
      "uid": "section:38479f202201aa1a"
    },
    {
      "uid": "command:85df97fc9f7337db"
    },
    {
      "uid": "command:a076083ddce28bcb"
    },
    {
      "uid": "command:927e8cf1e1ee7186"
    },
    {
      "uid": "pattern:f3713d718834af06"
    },
    {
      "uid": "pattern:14b3a3accf9c9898"
    },
    {
      "uid": "usecase:794a749a1cb93917",
      "name": "Use ωB97X-3c",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:397a1b87048d5e94",
      "name": "AVAS(Double-D)",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 6,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 3
  },
  "literal_match": {
    "status": "missing",
    "reason": "no_requested_literal_has_an_exact_canonical_match",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "wb97xd"
    ],
    "matched": [],
    "missing": [
      "wb97xd"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:85df97fc9f7337db",
      "name": "! wB97X-3c",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:a076083ddce28bcb",
      "name": "! AVAS(Double-D)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:38479f202201aa1a",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:927e8cf1e1ee7186",
      "name": "! AVAS(Valence-D)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_pna-tddft-comparison_p-nitroaniline_20260911_013813_c519d87f/artifacts/evidence/kg_queries/20260910_175915_efae4127/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_pna-tddft-comparison_p-nitroaniline_20260911_013813_c519d87f/artifacts/evidence/kg_queries/20260910_175915_efae4127/answer.md
Question: Is there a wB97X-D3 keyword in ORCA simple input, and does it include dispersion correction inherently?
Answer excerpt:
# ORCA manual KG answer

## Question

Is there a wB97X-D3 keyword in ORCA simple input, and does it include dispersion correction inherently?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxOption] WB97X-D3 @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3 [243] | WB97X-D3 | 19.5728 – 100 | 0.25 | —`

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] WB97X-D3BJ @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3(BJ) [212] | WB97X-D3BJ | 16.7 – 100 | 0.30 | —`

## [SyntaxPattern] !QMMM wB97X-D3BJ RIJCOSX FMM-QMMM @ 6 Multiscale Simulations / 6.5 Fast Multipole Method / 6.5.5 Some examples / ORCA_manual_6_1_0
Call the recommanded FMM parameters through the keyword line:

``` 
!QMMM wB97X-D3BJ RIJCOSX FMM-QMMM

## [SyntaxCommand] ! wB97X-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword:  
! wB97X-3c

## [SyntaxOption] WB97X @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X [241] | WB97X | 15.7706 – 100 | 0.30 | —`

## [SyntaxCommand] !B2PLYP D3 @ 3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.1 Grimme's DFT-D3 and DFT-D4 / ORCA_manual_6_1_0
!B2PLYP D3

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- option:29cc68380e0ee7a5
- option:4fdb348f6811ca63
- pattern:eb88dca99a7ccb71
- command:85df97fc9f7337db
- option:260001e310ae75df
- command:fee0d36b8a9cf9aa
- pattern:f3713d718834af06: ! wB97X-3c / ! vDZP | SyntaxPattern | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
- usecase:794a749a1cb93917: Use ωB97X-3c | UseCase | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: wb97xd3
- matched: wb97xd3
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- option:29cc68380e0ee7a5: WB97X-D3

### Related alternatives

- command:85df97fc9f7337db: ! wB97X-3c
- option:4fdb348f6811ca63: WB97X-D3BJ
- option:260001e310ae75df: WB97X
- pattern:eb88dca99a7ccb71: !QMMM wB97X-D3BJ RIJCOSX FMM-QMMM

Sources:
{
  "citations": [
    {
      "uid": "option:29cc68380e0ee7a5"
    },
    {
      "uid": "option:4fdb348f6811ca63"
    },
    {
      "uid": "pattern:eb88dca99a7ccb71"
    },
    {
      "uid": "command:85df97fc9f7337db"
    },
    {
      "uid": "option:260001e310ae75df"
    },
    {
      "uid": "command:fee0d36b8a9cf9aa"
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
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "wb97xd3"
    ],
    "matched": [
      "wb97xd3"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "option:29cc68380e0ee7a5",
      "name": "WB97X-D3",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97xd3"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "command:85df97fc9f7337db",
      "name": "! wB97X-3c",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:4fdb348f6811ca63",
      "name": "WB97X-D3BJ",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:260001e310ae75df",
      "name": "WB97X",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:eb88dca99a7ccb71",
      "name": "!QMMM wB97X-D3BJ RIJCOSX FMM-QMMM",
      "kind": "SyntaxPattern",
      "source": "6 Multiscale Simulations / 6.5 Fast Multipole Method / 6.5.5 Some examples / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_pna-tddft-comparison_p-nitroaniline_20260911_013813_c519d87f/artifacts/evidence/kg_queries/20260910_181223_a065a124/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_pna-tddft-comparison_p-nitroaniline_20260911_013813_c519d87f/artifacts/evidence/kg_queries/20260910_181223_a065a124/answer.md
Question: What %tddft keyword sets the maximum number of Davidson iterations for TD-DFT/RPA convergence, and what is recommended for improving convergence of charge-transfer excitations?
Answer excerpt:
# ORCA manual KG answer

## Question

What %tddft keyword sets the maximum number of Davidson iterations for TD-DFT/RPA convergence, and what is recommended for improving convergence of charge-transfer excitations?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] RPA @ 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
RPA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Change TD-DFT or CIS grids: “The grids used in CIS or TD-DFT can be changed in their respective block”
- [SyntaxOption] COSX grids: COSX grids
- [SyntaxOption] XC grids: XC grids
- [SyntaxOption] IntAccXC: IntAccXC 3.467
- [SyntaxOption] IntAccX: IntAccX 3.076
- [SyntaxOption] GridXC: GridXC 1
- [SyntaxBlock] %TDDFT: %TDDFT # or %CIS, they are equivalent
- [TemplateVariable] %TDDFT or %CIS: “%TDDFT # or %CIS, they are equivalent”

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxPattern] %tddft / FIRKEEPFIRSTREF TRUE @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0
%tddft
NRoots 5
IRoot 3
FOLLOWIROOT TRUE
FIRKEEPFIRSTREF TRUE # default false
end

## [SyntaxPattern] %TDDFT / NROOTS 5 / IROOT 3 / END @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
%TDDFT
NROOTS 5
IROOT 3
END

## [SyntaxPattern] MCD TD-DFT minimum input @ 5 Spectroscopy and Properties / 5.33 Simulation of (Magnetic) Circular Dichroism and Absorption Spectra / 5.33.2 Running and analyzing MCD calculations in TDDFT module / ORCA_manual_6_1_0
A minimum input to compute the Magnetic Circular Dichroism (MCD) requires setting the keyword DoMCD to true and to include an intensity for the external magnetic field B (in Gauss). An example input for the TD-DFT module is as follows:

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:5c0334da46ba2875
- section:89310437b72fe769
- block:7c287728bad99d4d
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- pattern:75913d2535ab7ead
- block:444d0080aafefd44: %METHOD | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0
- pattern:f7b2a535d41678ea: %tddft / TDA false / end | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.4 Non-Hybrid and Hybrid DFT / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: tddft, rpa
- matched: rpa, tddft
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- environmentvariable:5c0334da46ba2875: RPA
- section:89310437b72fe769: Same-section syntax evidence
- block:444d0080aafefd44: %METHOD

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:5c0334da46ba2875"
    },
    {
      "uid": "section:89310437b72fe769"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "pattern:75913d2535ab7ead"
    },
    {
      "uid": "block:444d0080aafefd44",
      "name": "%METHOD",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:f7b2a535d41678ea",
      "name": "%tddft / TDA false / end",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.4 Non-Hybrid and Hybrid DFT / ORCA_manual_6_1_0"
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
      "tddft",
      "rpa"
    ],
    "matched": [
      "rpa",
      "tddft"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "environmentvariable:5c0334da46ba2875",
      "name": "RPA",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "rpa"
      ]
    },
    {
      "uid": "section:89310437b72fe769",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:444d0080aafefd44",
      "name": "%METHOD",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0"
    }
  ]
}

