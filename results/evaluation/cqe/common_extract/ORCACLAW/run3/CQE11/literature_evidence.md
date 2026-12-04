## output/candidate_run_p-nitroaniline_20260911_191812_f8331947/artifacts/evidence/kg_queries/20260911_111822_08e45d0e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260911_191812_f8331947/artifacts/evidence/kg_queries/20260911_111822_08e45d0e/answer.md
Question: TD-DFT excitation energy calculation with PBE0 and wB97X-D, def2-TZVP basis, ORCA 6 syntax for %tddft block with NRoots and TDA
Answer excerpt:
# ORCA manual KG answer

## Question

TD-DFT excitation energy calculation with PBE0 and wB97X-D, def2-TZVP basis, ORCA 6 syntax for %tddft block with NRoots and TDA

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: pbe0, wb97xd. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] For example, the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword. @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
For example, the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword.

## [Conceptual context] NROOTS @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.11 Example_ Large Active Spaces using ICE-CI / ORCA_manual_6_1_0
NROOTS

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute vibronic ECD, PF, or CPF spectra with ORCA ESD: Starting from ORCA 6, the ESD module has been expanded to include calculations of CP rates and spectra ... Hence following structure optimization and frequencies calculations according to the input: ... Then one can setup the respective PL and CPL inputs as: PF: ... CPF:
- [SyntaxOption] SOCGRAD: `SOCGRAD TRUE`
- [SyntaxOption] FLUOR: `%ESD ESDFlag FLUOR ...`
- [SyntaxOption] ECD: `%ESD ESDFlag ECD ...`
- [SyntaxParameter] c3h6o_opt_freq.hess: `GSHESSIAN "c3h6o_opt_freq.hess"`
- [SyntaxParameter] 1,2,3,4,5,6,7,8,9,10: `STATES 1,2,3,4,5,6,7,8,9,10`
- [SyntaxParameter] C3H6O_opt.hess: `GSHESSIAN "C3H6O_opt.hess"`
- [SyntaxParameter] "C3H6O_opt.hess": GSHESSIAN "C3H6O_opt.hess"

## [TemplateVariable] %tddft block @ 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.3 Active space selection using TD-DFT densities / ORCA_manual_6_1_0
%tddft
nroots 10
end

## [SyntaxCommand] ! def2-TZVP @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
! def2-TZVP

## [SyntaxPattern] %TDDFT NROOTS 10 END @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0
`%TDDFT NROOTS 10 END`

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- workflowstep:b2d3c4ea27519be2
- environmentvariable:9637be028ca37346
- section:ca08fdcf6d9e2702
- templatevar:d7eb4b799db07d9a
- command:cca72a980e7b8602
- pattern:82c2d2c99c0a3ad2
- option:d7c95dd61cc35884: Basis | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
- option:9637be028ca37346: nroots | SyntaxOption | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, pbe0, wb97xd, def2tzvp, nroots
- matched: def2tzvp, nroots, tddft
- missing: pbe0, wb97xd
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:cca72a980e7b8602: ! def2-TZVP
- environmentvariable:9637be028ca37346: NROOTS
- templatevar:d7eb4b799db07d9a: %tddft block
- pattern:82c2d2c99c0a3ad2: %TDDFT NROOTS 10 END

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:b2d3c4ea27519be2"
    },
    {
      "uid": "environmentvariable:9637be028ca37346"
    },
    {
      "uid": "section:ca08fdcf6d9e2702"
    },
    {
      "uid": "templatevar:d7eb4b799db07d9a"
    },
    {
      "uid": "command:cca72a980e7b8602"
    },
    {
      "uid": "pattern:82c2d2c99c0a3ad2"
    },
    {
      "uid": "option:d7c95dd61cc35884",
      "name": "Basis",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:9637be028ca37346",
      "name": "nroots",
      "kind": "SyntaxOption",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0"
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
      "tddft",
      "pbe0",
      "wb97xd",
      "def2tzvp",
      "nroots"
    ],
    "matched": [
      "def2tzvp",
      "nroots",
      "tddft"
    ],
    "missing": [
      "pbe0",
      "wb97xd"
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
      "uid": "environmentvariable:9637be028ca37346",
      "name": "NROOTS",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.11 Example_ Large Active Spaces using ICE-CI / ORCA_manual_6_1_0",
      "matched_literals": [
        "nroots"
      ]
    },
    {
      "uid": "templatevar:d7eb4b799db07d9a",
      "name": "%tddft block",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.3 Active space selection using TD-DFT densities / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "pattern:82c2d2c99c0a3ad2",
      "name": "%TDDFT NROOTS 10 END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260911_191812_f8331947/artifacts/evidence/kg_queries/20260911_112113_c609964a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260911_191812_f8331947/artifacts/evidence/kg_queries/20260911_112113_c609964a/answer.md
Question: correct ORCA simple input keyword for the wB97X-D range-separated dispersion-corrected hybrid functional
Answer excerpt:
# ORCA manual KG answer

## Question

correct ORCA simple input keyword for the wB97X-D range-separated dispersion-corrected hybrid functional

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

## [SyntaxCommand] ! wB97X-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_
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

