## output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_183854_71748fd0/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_183854_71748fd0/answer.md
Question: How to run an NMR shielding tensor calculation in ORCA 6.0 with ZORA scalar relativistic Hamiltonian and ZORA-def2-TZVP basis, and non-relativistic with def2-TZVP? Exact %eprnmr / %method / %basis / %rel syntax for g-tensor and shielding (SHIFT/shielding tensor), and ZORA-def2-TZVP basis availability.
Answer excerpt:
# ORCA manual KG answer

## Question

How to run an NMR shielding tensor calculation in ORCA 6.0 with ZORA scalar relativistic Hamiltonian and ZORA-def2-TZVP basis, and non-relativistic with def2-TZVP? Exact %eprnmr / %method / %basis / %rel syntax for g-tensor and shielding (SHIFT/shielding tensor), and ZORA-def2-TZVP basis availability.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nmr, zora, eprnmr. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] eprnmr @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0
In ORCA the treatment of τ in GIAO-based calculations is chosed as follows %eprnmr ... end

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a sequence of closely related ORCA jobs on the same molecule: The section says ORCA supports input files with multiple jobs to simplify series of closely related calculations on the same molecule, including different methods/basis sets, identical settings across molecules, geometry optimization followed by more accurate single points, and crude calculations to provide good starting orbitals.
- [SyntaxOption] gtensor: Code block line: "%eprnmr gtensor 1 end"
- [TemplateVariable] EPR/NMR block setting: Both code blocks contain %eprnmr gtensor 1 end.
- [TemplateVariable] basis set: Both example jobs use DEF2-SVP
...CONTENT_TRUNCATED...
l Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxCommand] ! def2-TZVP @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
! def2-TZVP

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

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:6c6f033906cd6478
- section:6df6572487b06af6
- templatevar:930b2c7de7b9e72c
- command:cca72a980e7b8602
- block:6d223b66c3dccfe4
- pattern:9e7d4f6951f3b247
- pattern:76c289dbbab026bc: Level-shift stabilization form | SyntaxPattern | 2 Essential Calculation Elements / 2.6 Self-Consistent-Field (SCF) / 2.6.9 Tips and Tricks_ Converging SCF Calculations / ORCA_manual_6_1_0
- option:d7c95dd61cc35884: Basis | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, zora, zoradef2tzvp, def2tzvp, eprnmr
- matched: def2tzvp, zoradef2tzvp
- missing: nmr, zora, eprnmr
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:cca72a980e7b8602: ! def2-TZVP
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- block:6d223b66c3dccfe4: %eprnmr
- pattern:76c289dbbab026bc: Level-shift stabilization form

Sources:
{
  "citations": [
    {
      "uid": "module:6c6f033906cd6478"
    },
    {
      "uid": "section:6df6572487b06af6"
    },
    {
      "uid": "templatevar:930b2c7de7b9e72c"
    },
    {
      "uid": "command:cca72a980e7b8602"
    },
    {
      "uid": "block:6d223b66c3dccfe4"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247"
    },
    {
      "uid": "pattern:76c289dbbab026bc",
      "name": "Level-shift stabilization form",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.6 Self-Consistent-Field (SCF) / 2.6.9 Tips and Tricks_ Converging SCF Calculations / ORCA_manual_6_1_0"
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
      "zora",
      "zoradef2tzvp",
      "def2tzvp",
      "eprnmr"
    ],
    "matched": [
      "def2tzvp",
      "zoradef2tzvp"
    ],
    "missing": [
      "nmr",
      "zora",
      "eprnmr"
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
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:76c289dbbab026bc",
      "name": "Level-shift stabilization form",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.6 Self-Consistent-Field (SCF) / 2.6.9 Tips and Tricks_ Converging SCF Calculations / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_183856_2bf0ed3c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_183856_2bf0ed3c/answer.md
Question: ORCA NMR calculation: request shieldings (not just chemical shifts) with NMR keyword, and relativistic ZORA NMR. What does the EPRNMR block and %rel ZORA require? How are shielding constants printed (isotropic shielding sigma)?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NMR calculation: request shieldings (not just chemical shifts) with NMR keyword, and relativistic ZORA NMR. What does the EPRNMR block and %rel ZORA require? How are shielding constants printed (isotropic shielding sigma)?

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
- [SyntaxCommand] ! BP86 DEF2-SVP SmallPrint ReadInts NoKeepInts: Code block line: "! BP86 DEF2-SVP SmallPrint ReadInts NoKeepInts"
- [SyntaxCommand] ! LSD DEF2-SVP TightSCF KeepInts: Code block line: "! LSD DEF2-SVP TightSCF KeepInts"

## [EnvironmentVariable] ZORA @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
ZORA

## [EnvironmentVariable] REL @ 2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / 2.5.1 Parallel and Multi-Process Modules / ORCA_manual_6_1_0
REL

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

- module:6c6f033906cd6478
- environmentvariable:3acc04fb854f7a37
- section:6df6572487b06af6
- environmentvariable:a797e9c9e3179d88
- environmentvariable:7ffc4d510260a854
- block:6d223b66c3dccfe4
- pattern:9e7d4f6951f3b247: %eprnmr block | SyntaxPattern | 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0
- pattern:83e529f215fa20ae: !TPSS pcSseg-3 autoaux tightscf NMR | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, zora, eprnmr, rel
- matched: eprnmr, nmr, zora, rel
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:6d223b66c3dccfe4: %eprnmr
- environmentvariable:3acc04fb854f7a37: NMR
- environmentvariable:a797e9c9e3179d88: ZORA
- environmentvariable:7ffc4d510260a854: REL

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
      "uid": "environmentvariable:a797e9c9e3179d88"
    },
    {
      "uid": "environmentvariable:7ffc4d510260a854"
    },
    {
      "uid": "block:6d223b66c3dccfe4"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247",
      "name": "%eprnmr block",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0"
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
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "nmr",
      "zora",
      "eprnmr",
      "rel"
    ],
    "matched": [
      "eprnmr",
      "nmr",
      "zora",
      "rel"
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
      "uid": "environmentvariable:a797e9c9e3179d88",
      "name": "ZORA",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0",
      "matched_literals": [
        "zora"
      ]
    },
    {
      "uid": "environmentvariable:7ffc4d510260a854",
      "name": "REL",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / 2.5.1 Parallel and Multi-Process Modules / ORCA_manual_6_1_0",
      "matched_literals": [
        "rel"
      ]
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_183907_852dc4e7/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_183907_852dc4e7/answer.md
Question: ORCA NMR shielding calculation with ZORA: exact syntax for %eprnmr NMR shielding, and requesting shieldings for specific nuclei. How to use ZORA with NMR? Is the keyword 'NMR shield' valid? How to request shielding tensor and print isotropic shielding?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NMR shielding calculation with ZORA: exact syntax for %eprnmr NMR shielding, and requesting shieldings for specific nuclei. How to use ZORA with NMR? Is the keyword 'NMR shield' valid? How to request shielding tensor and print isotropic shielding?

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
- [TemplateVar
...CONTENT_TRUNCATED...
nts: Code block line: "! BP86 DEF2-SVP SmallPrint ReadInts NoKeepInts"

## [EnvironmentVariable] ZORA @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
ZORA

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

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:6c6f033906cd6478
- environmentvariable:3acc04fb854f7a37
- section:6df6572487b06af6
- environmentvariable:a797e9c9e3179d88
- block:6d223b66c3dccfe4
- pattern:9e7d4f6951f3b247
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J | SyntaxCommand | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0
- pattern:83e529f215fa20ae: !TPSS pcSseg-3 autoaux tightscf NMR | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, zora, eprnmr
- matched: eprnmr, nmr, zora
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:6d223b66c3dccfe4: %eprnmr
- environmentvariable:3acc04fb854f7a37: NMR
- environmentvariable:a797e9c9e3179d88: ZORA
- command:9e70cf51fe31a141: ! ZORA ZORA-def2-TZVP SARC/J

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
      "uid": "environmentvariable:a797e9c9e3179d88"
    },
    {
      "uid": "block:6d223b66c3dccfe4"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247"
    },
    {
      "uid": "command:9e70cf51fe31a141",
      "name": "! ZORA ZORA-def2-TZVP SARC/J",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.3 The Regular Approximation / ORCA_manual_6_1_0"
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
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "nmr",
      "zora",
      "eprnmr"
    ],
    "matched": [
      "eprnmr",
      "nmr",
      "zora"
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
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_184335_48188a50/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_184335_48188a50/answer.md
Question: What ZORA basis set should be used for platinum (Pt) and heavy transition metals? Does ZORA-def2-TZVP include Pt? What is the SARC-ZORA-TZVP basis and is it the recommended all-electron ZORA basis for 5d metals like Pt, Au, Hg?
Answer excerpt:
# ORCA manual KG answer

## Question

What ZORA basis set should be used for platinum (Pt) and heavy transition metals? Does ZORA-def2-TZVP include Pt? What is the SARC-ZORA-TZVP basis and is it the recommended all-electron ZORA basis for 5d metals like Pt, Au, Hg?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: 5d. This is identity coverage, not a completeness/correctness decision.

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

## [SyntaxOption] ZORA @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
! TPSS Opt ZORA ZORA-def2-TZVP SARC/J

## [SyntaxPattern] SARC basis-set family @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.3 Relativistic Basis Sets / ORCA_manual_6_1_0
SARC-DKH-SVP | Hf–Hg | DKH2 ; SARC-DKH-TZVP | Rb–Rn, | DKH2 ; SARC-ZORA-SVP ... | ZORA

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

- workflowstep:b15e3ed12beff6d9
- workflow:40806e1bdf40c247
- section:f58417501a125f27
- option:a797e9c9e3179d88
- pattern:48d9b11d285af2ab
- command:9e70cf51fe31a141
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP | TemplateVariable | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0
- usecase:536016ed5c83f61a: TPSS optimization with ZORA | UseCase | 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: zora, zoradef2tzvp, sarczoratzvp, 5d
- matched: zoradef2tzvp, zora, sarczoratzvp
- missing: 5d
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- pattern:48d9b11d285af2ab: SARC basis-set family
- templatevar:930b2c7de7b9e72c: ZORA-def2-TZVP
- option:a797e9c9e3179d88: ZORA
- usecase:536016ed5c83f61a: TPSS optimization with ZORA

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
      "uid": "option:a797e9c9e3179d88"
    },
    {
      "uid": "pattern:48d9b11d285af2ab"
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
      "uid": "usecase:536016ed5c83f61a",
      "name": "TPSS optimization with ZORA",
      "kind": "UseCase",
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
      "sarczoratzvp",
      "5d"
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
      "uid": "templatevar:930b2c7de7b9e72c",
      "name": "ZORA-def2-TZVP",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "zoradef2tzvp"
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
      "uid": "usecase:536016ed5c83f61a",
      "name": "TPSS optimization with ZORA",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_184352_4abdf85f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ptcl4_2_20260911_023844_b39153ba/artifacts/evidence/kg_queries/20260910_184352_4abdf85f/answer.md
Question: How to assign different basis sets to different elements in ORCA input: exact %basis block syntax with NewGTO element "basis". What is the correct way to mix SARC-ZORA-TZVP for Pt and ZORA-def2-TZVP for Cl?
Answer excerpt:
# ORCA manual KG answer

## Question

How to assign different basis sets to different elements in ORCA input: exact %basis block syntax with NewGTO element "basis". What is the correct way to mix SARC-ZORA-TZVP for Pt and ZORA-def2-TZVP for Cl?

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

