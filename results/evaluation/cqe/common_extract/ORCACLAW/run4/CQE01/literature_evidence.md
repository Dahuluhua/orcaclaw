## output/candidate_run_ptcl4_2_20260911_003047_49f02fbc/artifacts/evidence/kg_queries/20260910_163115_85a7a5ad/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_003047_49f02fbc/artifacts/evidence/kg_queries/20260910_163115_85a7a5ad/answer.md
Question: How to run an NMR shielding calculation in ORCA with ZORA scalar relativistic Hamiltonian and which basis sets (def2-TZVP vs ZORA-def2-TZVP) and keywords (NMR, SHIELDING, PBE0, D4) are required for 195Pt chemical shielding?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run an NMR shielding calculation in ORCA with ZORA scalar relativistic Hamiltonian and which basis sets (def2-TZVP vs ZORA-def2-TZVP) and keywords (NMR, SHIELDING, PBE0, D4) are required for 195Pt chemical shielding?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## NMR: [UseCase] GIAO-RI-MP2 NMR shielding calculation @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.9 RI-MP2 and Double-Hybrid DFT Response Properties / ORCA_manual_6_1_0
Consider the following input for a GIAO-RI-MP2 NMR shielding calculation:

## ZORA: [Concept] Scalar relativistic ZORA self-consistent field equation @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
The scalar relativistic ZORA self-consistent field equation is in our implementation (in atomic units): [p c^2/(2c^2 - V) p + V_eff] psi_i = epsilon_i psi_i

No direct graph match was found for: def2-TZVP

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- usecase:b3260ad7d202f25b
- concept:23b1f657e0c30c73
- command:cca72a980e7b8602: ! def2-TZVP | SyntaxCommand | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
- section:e7dbdfbd587cb179: Same-section syntax evidence | Section | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
- command:13c6ef13133d3396: ! def2-TZVP def2-TZVP/C SmallPrint Opt | SyntaxCommand | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.12 Example_ Geometry Optimization / ORCA_manual_6_1_0
- command:f0b3568a12efcfe8: ! def2-TZVP def2-TZVP/c | SyntaxCommand | 5 Spectroscopy and Properties / 5.28 The Spin-Orbit Coupling Operator / 5.28.1 Exclusion of Atomic Centers / ORCA_manual_6_1_0
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J | SyntaxCommand | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, zora, def2tzvp, zoradef2tzvp, shielding
- matched: def2tzvp, zoradef2tzvp
- missing: nmr, zora, shielding
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:cca72a980e7b8602: ! def2-TZVP
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- usecase:b3260ad7d202f25b: GIAO-RI-MP2 NMR shielding calculation
- concept:23b1f657e0c30c73: Scalar relativistic ZORA self-consistent field equation

Sources:
{
  "citations": [
    {
      "uid": "usecase:b3260ad7d202f25b"
    },
    {
      "uid": "concept:23b1f657e0c30c73"
    },
    {
      "uid": "command:cca72a980e7b8602",
      "name": "! def2-TZVP",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:e7dbdfbd587cb179",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:13c6ef13133d3396",
      "name": "! def2-TZVP def2-TZVP/C SmallPrint Opt",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.12 Example_ Geometry Optimization / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:f0b3568a12efcfe8",
      "name": "! def2-TZVP def2-TZVP/c",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.28 The Spin-Orbit Coupling Operator / 5.28.1 Exclusion of Atomic Centers / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:9e70cf51fe31a141",
...CONTENT_TRUNCATED...
"zoradef2tzvp"
    ],
    "missing": [
      "nmr",
      "zora",
      "shielding"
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
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "zoradef2tzvp"
      ]
    },
    {
      "uid": "usecase:b3260ad7d202f25b",
      "name": "GIAO-RI-MP2 NMR shielding calculation",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.9 RI-MP2 and Double-Hybrid DFT Response Properties / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:23b1f657e0c30c73",
      "name": "Scalar relativistic ZORA self-consistent field equation",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_003047_49f02fbc/artifacts/evidence/kg_queries/20260910_163124_f9b7644f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_003047_49f02fbc/artifacts/evidence/kg_queries/20260910_163124_f9b7644f/answer.md
Question: Exact ORCA input keywords to compute NMR shielding constants with the NMR module: the ! NMR keyword and PBE0 D4 ZORA-def2-TZVP SARC keywords, and how shielding and chemical shieldings are printed in the output.
Answer excerpt:
# ORCA manual KG answer

## Question

Exact ORCA input keywords to compute NMR shielding constants with the NMR module: the ! NMR keyword and PBE0 D4 ZORA-def2-TZVP SARC keywords, and how shielding and chemical shieldings are printed in the output.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nmr, pbe0, d4, sarc. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Use ZORA with ZORA-def2-TZVP and SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
! ZORA ZORA-def2-TZVP SARC/J

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] !PBE0 DEF2-SVP %TDDFT NROOTS 5 IROOT 2 NACME TRUE ETF TRUE END * xyz 0 1 O 0.000000000 0.000000000 0.611403292 C 0.000000000 0.000000000 -0.613232096 H 0.931880792 0.000000000 -1.200880848 H -0.931880792 0.000000000 -1.200880848 * @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0
```
!PBE0 DEF2-SVP
%TDDFT NROOTS 5
IROOT 2
NACME TRUE
ETF TRUE
END
* xyz 0 1
O 0.000000000 0.000000000 0.611403292
C 0.000000000 0.000000000 -0.613232096
H 0.931880792 0.000000000 -1.200880848
H -0.931880792 0.000000000 -1.200880848
*

## [SyntaxCommand] !PBE0 @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0
!PBE0 DEF2-SVP TIGHTSCF

## [TemplateVariable] ZORA-def2-TZVP @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
``` ! ZORA ZORA-def2-TZVP SARC/J

## [UseCase] TPSS optimization with ZORA @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
a TPSS optimization with the ZORA Hamiltonian, together with the relativistically recontracted ZORA-def2-TZVP basis set and the SARC/J auxiliary basis set; ! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- workflow:40806e1bdf40c247
- pattern:553b51c5c5ed814c
- command:82b9c8f2e6db93d8
- templatevar:930b2c7de7b9e72c
- command:9e70cf51fe31a141
- usecase:536016ed5c83f61a
- pattern:48d9b11d285af2ab: SARC basis-set family | SyntaxPattern | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
- concept:d7109f6d62e30fcd: Relativistic calculations | Concept | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, pbe0, d4, zoradef2tzvp, sarc
- matched: zoradef2tzvp
- missing: nmr, pbe0, d4, sarc
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- command:82b9c8f2e6db93d8: !PBE0
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J
- usecase:536016ed5c83f61a: TPSS optimization with ZORA

Sources:
{
  "citations": [
    {
      "uid": "workflow:40806e1bdf40c247"
    },
    {
      "uid": "pattern:553b51c5c5ed814c"
    },
    {
      "uid": "command:82b9c8f2e6db93d8"
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c"
    },
    {
      "uid": "command:9e70cf51fe31a141"
    },
    {
      "uid": "usecase:536016ed5c83f61a"
    },
    {
      "uid": "pattern:48d9b11d285af2ab",
      "name": "SARC basis-set family",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0"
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
      "nmr",
      "pbe0",
      "d4",
      "zoradef2tzvp",
      "sarc"
    ],
    "matched": [
      "zoradef2tzvp"
    ],
    "missing": [
      "nmr",
      "pbe0",
      "d4",
      "sarc"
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
      "uid": "command:82b9c8f2e6db93d8",
      "name": "!PBE0",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:9e70cf51fe31a141",
      "name": "! ZORA ZORA-def2-TZVP SARC/J",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:536016ed5c83f61a",
      "name": "TPSS optimization with ZORA",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_003047_49f02fbc/artifacts/evidence/kg_queries/20260910_163313_a25dee0e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_003047_49f02fbc/artifacts/evidence/kg_queries/20260910_163313_a25dee0e/answer.md
Question: ORCA NMR shielding calculation: exact input syntax for the ! NMR keyword, the %eprnmr block, Nuclei and shift/sym shielding options, and how absolute shielding constants are printed in output.
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NMR shielding calculation: exact input syntax for the ! NMR keyword, the %eprnmr block, Nuclei and shift/sym shielding options, and how absolute shielding constants are printed in output.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: shielding. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] eprnmr @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0
In ORCA the treatment of τ in GIAO-based calculations is chosed as follows %eprnmr ... end

## [Conceptual context] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a sequence of closely related ORCA jobs on the same molecule: The section says ORCA supports input files with multiple jobs to simplify series of closely related calculations on the same molecule, including different methods/basis sets, identical settings across molecules, geometry optimization followed by more accurate single points, and crude calculations to provide good starting orbitals.
- [SyntaxOption] gtensor: Code block line: "%eprnmr gtensor 1 end"
- [TemplateVariable] EPR/NMR block setting: Both code blocks contain %eprnmr gtensor 1 end.
- [TemplateVariable] job control keywor
...CONTENT_TRUNCATED...
NoKeepInts"

## [SyntaxCommand] ! B3LYP def2-TZVP TightSCF @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
! B3LYP def2-TZVP TightSCF

## [SyntaxBlock] %eprnmr @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
Code block line: "%eprnmr gtensor 1 end"

## [SyntaxPattern] VPT2 NMR shielding input example @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0
!TPSS pcSseg-2 Autoaux ExtremeSCF NMR ... %geom inhess read ... inhessname "vpt2_methanol_FF.hess" ... %vpt2 ... AvgProp NMR ...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:6c6f033906cd6478
- environmentvariable:3acc04fb854f7a37
- section:6df6572487b06af6
- command:d29aacd6f79fe177
- block:6d223b66c3dccfe4
- pattern:1ae07e45dad01a59
- pattern:9e7d4f6951f3b247: %eprnmr block | SyntaxPattern | 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0
- param:d008ac8d2c84223f: vpt2_methanol_FF.hess | SyntaxParameter | 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, eprnmr, shielding
- matched: nmr, eprnmr
- missing: shielding
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:6d223b66c3dccfe4: %eprnmr
- environmentvariable:3acc04fb854f7a37: NMR
- pattern:1ae07e45dad01a59: VPT2 NMR shielding input example
- section:6df6572487b06af6: Same-section syntax evidence

Sources:
{
  "citations": [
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
      "uid": "command:d29aacd6f79fe177"
    },
    {
      "uid": "block:6d223b66c3dccfe4"
    },
    {
      "uid": "pattern:1ae07e45dad01a59"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247",
      "name": "%eprnmr block",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:d008ac8d2c84223f",
      "name": "vpt2_methanol_FF.hess",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0"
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
      "nmr",
      "eprnmr",
      "shielding"
    ],
    "matched": [
      "nmr",
      "eprnmr"
    ],
    "missing": [
      "shielding"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0",
      "matched_literals": [
        "eprnmr"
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
      "uid": "pattern:1ae07e45dad01a59",
      "name": "VPT2 NMR shielding input example",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:6df6572487b06af6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_003047_49f02fbc/artifacts/evidence/kg_queries/20260910_163550_bfdacc0b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_003047_49f02fbc/artifacts/evidence/kg_queries/20260910_163550_bfdacc0b/answer.md
Question: What ZORA basis set name covers platinum Pt (Z=78) in ORCA? Is ZORA-def2-TZVP or SARC-ZORA-TZVP or ZORA-def2-TZVPP needed for Pt? How to specify Pt basis when ZORA-def2-TZVP lacks the element?
Answer excerpt:
# ORCA manual KG answer

## Question

What ZORA basis set name covers platinum Pt (Z=78) in ORCA? Is ZORA-def2-TZVP or SARC-ZORA-TZVP or ZORA-def2-TZVPP needed for Pt? How to specify Pt basis when ZORA-def2-TZVP lacks the element?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: zoradef2tzvpp. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Use ZORA with ZORA-def2-TZVP and SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
! ZORA ZORA-def2-TZVP SARC/J

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Configure ORCA ZORA with model potential and model density: The individual components of the model potential (eq. (2.41)) can be turned on or off through the use of the variable ModelPot... For example: ! ZORA ZORA-def2-TZVP SARC/J ... %rel ModelPot 1,1,1,1 ModelDens rhoZORA end
- [SyntaxOption] ModelDens: ModelDens rhoZORA
- [SyntaxOption] ModelPot: ModelPot 1,1,1,1
- [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J: ``` ! ZORA ZORA-def2-TZVP SARC/J
- [TemplateVariable] auxiliary basis: ! ZORA ZORA-def2-TZVP SARC/J
- [TemplateVariable] IntAcc parameter: higher IntAcc parameter

## [SyntaxOption] ZORA @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxPattern] SARC basis-set family @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
SARC-DKH-SVP | Hf–Hg | DKH2 ; SARC-DKH-TZVP | Rb–Rn, | DKH2 ; SARC-ZORA-SVP ... | ZORA

## [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
``` ! ZORA ZORA-def2-TZVP SARC/J

## [UseCase] Use one-center approximation for analytic gradients or Hessians in DKH and ZORA @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.2 Approximate Relativistic Hamiltonians / ORCA_manual_6_1_0
Thus, it is enabled by default for DKH and ZORA calculations that require analytic gradients or Hessians, and indeed such calculations are not implemented without it (although fully numerical gradients/Hessians are available).

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- workflow:40806e1bdf40c247
- section:f58417501a125f27
- option:a797e9c9e3179d88
- pattern:48d9b11d285af2ab
- command:9e70cf51fe31a141
- usecase:757212d174cedd76
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
- option:53ac355e8355d0a0: SARC/J | SyntaxOption | 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: zora, zoradef2tzvp, sarczoratzvp, zoradef2tzvpp
- matched: zoradef2tzvp, zora, sarczoratzvp
- missing: zoradef2tzvpp
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- pattern:48d9b11d285af2ab: SARC basis-set family
- option:a797e9c9e3179d88: ZORA
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J

Sources:
{
  "citations": [
    {
      "uid": "workflow:40806e1bdf40c247"
    },
    {
      "uid": "section:f58417501a125f27"
    },
    {
      "uid": "option:a797e9c9e3179d88"
    },
    {
      "uid": "pattern:48d9b11d285af2ab"
    },
    {
      "uid": "command:9e70cf51fe31a141"
    },
    {
      "uid": "usecase:757212d174cedd76"
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:53ac355e8355d0a0",
      "name": "SARC/J",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0"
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
      "zora",
      "zoradef2tzvp",
      "sarczoratzvp",
      "zoradef2tzvpp"
    ],
    "matched": [
      "zoradef2tzvp",
      "zora",
      "sarczoratzvp"
    ],
    "missing": [
      "zoradef2tzvpp"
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
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "zoradef2tzvp"
      ]
    },
    {
      "uid": "command:9e70cf51fe31a141",
      "name": "! ZORA ZORA-def2-TZVP SARC/J",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0"
    }
  ]
}

