## output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_100229_b7fe7e7f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_100229_b7fe7e7f/answer.md
Question: How to request NMR chemical shielding / magnetic shielding constants using the EPRNMR module, including Nuclei = all Pt { shift } syntax, and how GIAO vs other methods are requested
Answer excerpt:
# ORCA manual KG answer

## Question

How to request NMR chemical shielding / magnetic shielding constants using the EPRNMR module, including Nuclei = all Pt { shift } syntax, and how GIAO vs other methods are requested

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## NMR: [UseCase] Calculate ORCA NMR chemical shieldings @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
NMR chemical shifts at the HF, DFT ... levels ... can be obtained from the EPR/NMR module of ORCA.

No direct graph match was found for: EPRNMR, GIAO

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- usecase:f7a7fea288eeedb3
- environmentvariable:3acc04fb854f7a37: NMR | EnvironmentVariable | 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
- module:6c6f033906cd6478: eprnmr | Module | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0
- environmentvariable:9e9deabf6b67216c: GIAO | EnvironmentVariable | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0
- block:6d223b66c3dccfe4: %eprnmr | SyntaxBlock | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
- option:4fd82e1e4943608b: NMRShielding | SyntaxOption | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
- pattern:497d684f7a0a5986: ! B3LYP def2-TZVP TightSCF * int 0 1 %eprnmr Ori = GIAO Nuclei = all C { shift } Nuclei = all H { shift } end | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
- section:6df6572487b06af6: Same-section syntax evidence | Section | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, eprnmr, giao
- matched: eprnmr, nmr, giao
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:3acc04fb854f7a37: NMR
- module:6c6f033906cd6478: eprnmr
- environmentvariable:9e9deabf6b67216c: GIAO
- usecase:f7a7fea288eeedb3: Calculate ORCA NMR chemical shieldings

Sources:
{
  "citations": [
    {
      "uid": "usecase:f7a7fea288eeedb3"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0"
    },
    {
      "uid": "module:6c6f033906cd6478",
      "name": "eprnmr",
      "kind": "Module",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c",
      "name": "GIAO",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:4fd82e1e4943608b",
      "name": "NMRShielding",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:497d684f7a0a5986",
      "name": "! B3LYP def2-TZVP Ti
...CONTENT_TRUNCATED...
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
      "uid": "module:6c6f033906cd6478",
      "name": "eprnmr",
      "kind": "Module",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0",
      "matched_literals": [
        "eprnmr"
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
      "uid": "usecase:f7a7fea288eeedb3",
      "name": "Calculate ORCA NMR chemical shieldings",
      "kind": "UseCase",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_100230_a243f2f4/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_100230_a243f2f4/answer.md
Question: How to perform a scalar-relativistic ZORA calculation with ZORA-def2-TZVP basis and the NMR shielding within ZORA in ORCA
Answer excerpt:
# ORCA manual KG answer

## Question

How to perform a scalar-relativistic ZORA calculation with ZORA-def2-TZVP basis and the NMR shielding within ZORA in ORCA

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nmr. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Use ZORA with ZORA-def2-TZVP and SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
! ZORA ZORA-def2-TZVP SARC/J

## [Conceptual context] scalar-relativistic methods @ 2 Essential Calculation Elements / 2.7 Basis Sets / ORCA_manual_6_1_0
For use with scalar-relativistic methods like ZORA, DKH, or X2C, specialized relativistic basis sets are available as well

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] TPSS optimization with ZORA: a TPSS optimization with the ZORA Hamiltonian, together with the relativistically recontracted ZORA-def2-TZVP basis set and the SARC/J auxiliary basis set; ! TPSS Opt ZORA ZORA-def2-TZVP SARC/J
- [SyntaxOption] ZORA: ! TPSS Opt ZORA ZORA-def2-TZVP SARC/J
- [SyntaxOption] X2C: ! DSD-PBEP86/2013 NMR X2C x2c-TZVPall-s x2c/J
- [SyntaxOption] DKH: ! DLPNO-CCSD(T) DKH cc-pVTZ-DK cc-pVTZ/C

## [SyntaxOption] ZORA @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxCommand] ! ZORA ZORA-def2-TZVP SARC/J @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
``` ! ZORA ZORA-def2-TZVP SARC/J

## [UseCase] Use one-center approximation for analytic gradients or Hessians in DKH and ZORA @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.2 Approximate Relativistic Hamiltonians / ORCA_manual_6_1_0
Thus, it is enabled by default for DKH and ZORA calculations that require analytic gradients or Hessians, and indeed such calculations are not implemented without it (although fully numerical gradients/Hessians are available).

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- workflow:40806e1bdf40c247
- concept:21293192a5528e6c
- section:864bb63a907a361b
- option:a797e9c9e3179d88
- command:9e70cf51fe31a141
- usecase:757212d174cedd76
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
- command:f3b1df0d91015b3c: ! TPSS Opt ZORA ZORA-def2-TZVP SARC/J | SyntaxCommand | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: zora, zoradef2tzvp, nmr
- matched: zoradef2tzvp, zora
- missing: nmr
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:a797e9c9e3179d88: ZORA
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J
- command:f3b1df0d91015b3c: ! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

Sources:
{
  "citations": [
    {
      "uid": "workflow:40806e1bdf40c247"
    },
    {
      "uid": "concept:21293192a5528e6c"
    },
    {
      "uid": "section:864bb63a907a361b"
    },
    {
      "uid": "option:a797e9c9e3179d88"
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
      "uid": "command:f3b1df0d91015b3c",
      "name": "! TPSS Opt ZORA ZORA-def2-TZVP SARC/J",
      "kind": "SyntaxCommand",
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
      "nmr"
    ],
    "matched": [
      "zoradef2tzvp",
      "zora"
    ],
    "missing": [
      "nmr"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
    },
    {
      "uid": "command:f3b1df0d91015b3c",
      "name": "! TPSS Opt ZORA ZORA-def2-TZVP SARC/J",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_100302_98a70898/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_100302_98a70898/answer.md
Question: EPRNMR NMR shielding Nuclei = all Pt { shift } syntax and %eprnmr block for isotropic shielding tensor calculation
Answer excerpt:
# ORCA manual KG answer

## Question

EPRNMR NMR shielding Nuclei = all Pt { shift } syntax and %eprnmr block for isotropic shielding tensor calculation

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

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
- [SyntaxCommand] ! BP86 DEF2-SVP SmallPrint ReadInts NoKeep
...CONTENT_TRUNCATED...
F2-SVP TightSCF KeepInts: Code block line: "! LSD DEF2-SVP TightSCF KeepInts"

## [SyntaxBlock] %eprnmr @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
Code block line: "%eprnmr gtensor 1 end"

## [SyntaxPattern] %eprnmr block @ 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0
``` %eprnmr
Solver # Solver for magnetic response, see options at: %method Z_Solver
Tol # Convergence tolerance for magnetic response
MaxIter # Alias, see: %method Z_MaxIter
MaxDIIS # Alias, see: %method Z_MaxDIIS
LevelShift # Alias, see: %method Z_Shift
end ```

## [SyntaxCommand] ! B3LYP def2-TZVP TightSCF @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
! B3LYP def2-TZVP TightSCF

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
- block:6d223b66c3dccfe4
- pattern:9e7d4f6951f3b247
- command:d29aacd6f79fe177
- param:6aaa76531559885f: $NEW_JOB | SyntaxParameter | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0
- command:f65ab64c253ebed2: ! LSD DEF2-SVP TightSCF KeepInts | SyntaxCommand | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: eprnmr, nmr
- matched: eprnmr, nmr
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:6d223b66c3dccfe4: %eprnmr
- environmentvariable:3acc04fb854f7a37: NMR
- section:6df6572487b06af6: Same-section syntax evidence
- param:6aaa76531559885f: $NEW_JOB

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
      "uid": "block:6d223b66c3dccfe4"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247"
    },
    {
      "uid": "command:d29aacd6f79fe177"
    },
    {
      "uid": "param:6aaa76531559885f",
      "name": "$NEW_JOB",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:f65ab64c253ebed2",
      "name": "! LSD DEF2-SVP TightSCF KeepInts",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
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
      "eprnmr",
      "nmr"
    ],
    "matched": [
      "eprnmr",
      "nmr"
    ],
    "missing": [],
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
      "uid": "section:6df6572487b06af6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:6aaa76531559885f",
      "name": "$NEW_JOB",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_102620_719b4d0a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_102620_719b4d0a/answer.md
Question: ZORA scalar relativistic basis set for platinum Pt heavy 5d transition metal, SARC-ZORA-TZVP or ZORA-def2-TZVP availability for third-row transition metals
Answer excerpt:
# ORCA manual KG answer

## Question

ZORA scalar relativistic basis set for platinum Pt heavy 5d transition metal, SARC-ZORA-TZVP or ZORA-def2-TZVP availability for third-row transition metals

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: 5d. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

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
- requested: zora, 5d, sarczoratzvp, zoradef2tzvp
- matched: zoradef2tzvp, zora, sarczoratzvp
- missing: 5d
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
      "5d",
      "sarczoratzvp",
      "zoradef2tzvp"
    ],
    "matched": [
      "zoradef2tzvp",
      "zora",
      "sarczoratzvp"
    ],
    "missing": [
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


## output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_103348_29d8374f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2minus_20260910_180211_d88fbadd/artifacts/evidence/kg_queries/20260910_103348_29d8374f/answer.md
Question: %basis block mixed basis set assignment per element, assigning different basis to different element types (NewGTO), for heavy metal plus light ligand
Answer excerpt:
# ORCA manual KG answer

## Question

%basis block mixed basis set assignment per element, assigning different basis to different element types (NewGTO), for heavy metal plus light ligand

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## %basis: [Concept] ECP basis set @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.12 orca__exportbasis / ORCA_manual_6_1_0
Optional arguments include an ECP basis set... -e, --ecp : ecp basis

## NewGTO: [UseCase] NewGTO 8 # New basis for oxygen. @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0
NewGTO 8 # New basis for oxygen.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:a79a51bc2e941cda
- usecase:9053faf4e01b4677
- concept:7c223293cc363e73: NewGTO | Concept | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
- concept:206c8576c29c0f1e: basis block | Concept | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
- param:75d4c370add76f86: "def2-TZVP" | SyntaxParameter | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0
- pattern:ac7bffe8f32c4f2a: simple-input basis keyword selection | SyntaxPattern | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
- section:4bf33c71f0c7fd50: Same-section syntax evidence | Section | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
- block:88ce70cdc9e4cc78: %basis | SyntaxBlock | 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: basis, newgto
- matched: newgto, basis
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:7c223293cc363e73: NewGTO
- concept:206c8576c29c0f1e: basis block
- concept:a79a51bc2e941cda: ECP basis set
- usecase:9053faf4e01b4677: NewGTO 8 # New basis for oxygen.

Sources:
{
  "citations": [
    {
      "uid": "concept:a79a51bc2e941cda"
    },
    {
      "uid": "usecase:9053faf4e01b4677"
    },
    {
      "uid": "concept:7c223293cc363e73",
      "name": "NewGTO",
      "kind": "Concept",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:206c8576c29c0f1e",
      "name": "basis block",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0"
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
      "uid": "section:4bf33c71f0c7fd50",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:88ce70cdc9e4cc78",
      "name": "%basis",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.6 Genera
...CONTENT_TRUNCATED...
"exact_canonical_literal_identity",
    "requested": [
      "basis",
      "newgto"
    ],
    "matched": [
      "newgto",
      "basis"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:7c223293cc363e73",
      "name": "NewGTO",
      "kind": "Concept",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0",
      "matched_literals": [
        "newgto"
      ]
    },
    {
      "uid": "concept:206c8576c29c0f1e",
      "name": "basis block",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "basis"
      ]
    },
    {
      "uid": "concept:a79a51bc2e941cda",
      "name": "ECP basis set",
      "kind": "Concept",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.12 orca__exportbasis / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:9053faf4e01b4677",
      "name": "NewGTO 8 # New basis for oxygen.",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0"
    }
  ]
}

