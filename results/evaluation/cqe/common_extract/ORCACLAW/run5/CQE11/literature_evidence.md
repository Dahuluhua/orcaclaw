## output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/evidence/kg_queries/20260912_070751_f4804ba4/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/evidence/kg_queries/20260912_070751_f4804ba4/answer.md
Question: TD-DFT excitation energy calculation syntax with PBE0 and wB97X-D functionals, def2-TZVP basis, NRoots, and TDA option in ORCA 6
Answer excerpt:
# ORCA manual KG answer

## Question

TD-DFT excitation energy calculation syntax with PBE0 and wB97X-D functionals, def2-TZVP basis, NRoots, and TDA option in ORCA 6

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: pbe0, wb97xd, nroots. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TD-DFT. @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
TD-DFT.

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

## [SyntaxCommand] ! def2-TZVP @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
! def2-TZVP

## [SyntaxPattern] %TDDFT NROOTS 10 END @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0
`%TDDFT NROOTS 10 END`

## [SyntaxPattern] !BP86 DEF2-SVP TIGHTSCF OPT FREQ %TDDFT NROOTS 10 END @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0
``` !BP86 DEF2-SVP TIGHTSCF OPT FREQ %TDDFT NROOTS 10 ```

## [SyntaxPattern] %tddft / Nroots 10 / triplets true / end @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
The example shows "%tddft\nNroots 10\ntriplets true\nend".

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:0de89dff96d08807
- section:ca08fdcf6d9e2702
- command:cca72a980e7b8602
- pattern:82c2d2c99c0a3ad2
- pattern:f28840f065a8b546
- pattern:758618759b2abbde
- pattern:fbf58b4c2d050822: %tddft ... end | SyntaxPattern | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.1 Geometry Optimizations / ORCA_manual_6_1_0
- option:d7c95dd61cc35884: Basis | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, pbe0, wb97xd, def2tzvp, nroots
- matched: def2tzvp, tddft
- missing: pbe0, wb97xd, nroots
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:cca72a980e7b8602: ! def2-TZVP
- concept:0de89dff96d08807: TD-DFT.
- pattern:82c2d2c99c0a3ad2: %TDDFT NROOTS 10 END
- pattern:f28840f065a8b546: !BP86 DEF2-SVP TIGHTSCF OPT FREQ %TDDFT NROOTS 10 END

Sources:
{
  "citations": [
    {
      "uid": "concept:0de89dff96d08807"
    },
    {
      "uid": "section:ca08fdcf6d9e2702"
    },
    {
      "uid": "command:cca72a980e7b8602"
    },
    {
      "uid": "pattern:82c2d2c99c0a3ad2"
    },
    {
      "uid": "pattern:f28840f065a8b546"
    },
    {
      "uid": "pattern:758618759b2abbde"
    },
    {
      "uid": "pattern:fbf58b4c2d050822",
      "name": "%tddft ... end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.1 Geometry Optimizations / ORCA_manual_6_1_0"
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
      "tddft"
    ],
    "missing": [
      "pbe0",
      "wb97xd",
      "nroots"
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
      "uid": "concept:0de89dff96d08807",
      "name": "TD-DFT.",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "pattern:82c2d2c99c0a3ad2",
      "name": "%TDDFT NROOTS 10 END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:f28840f065a8b546",
      "name": "!BP86 DEF2-SVP TIGHTSCF OPT FREQ %TDDFT NROOTS 10 END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/evidence/kg_queries/20260912_073827_8f43b8d7/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/evidence/kg_queries/20260912_073827_8f43b8d7/answer.md
Question: Correct ORCA keyword spelling for the wB97X-D range-separated hybrid functional with dispersion: is it wB97X-D, wB97X-D3, or wB97X
Answer excerpt:
# ORCA manual KG answer

## Question

Correct ORCA keyword spelling for the wB97X-D range-separated hybrid functional with dispersion: is it wB97X-D, wB97X-D3, or wB97X

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: wb97xd. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] WB97X-D3 @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3 [243] | WB97X-D3 | 19.5728 – 100 | 0.25 | —`

## [SyntaxOption] WB97X @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X [241] | WB97X | 15.7706 – 100 | 0.30 | —`

## [SyntaxOption] WB97X-D3BJ @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3(BJ) [212] | WB97X-D3BJ | 16.7 – 100 | 0.30 | —`

## [SyntaxPattern] !QMMM wB97X-D3BJ RIJCOSX FMM-QMMM @ 6 Multiscale Simulations / 6.5 Fast Multipole Method / 6.5.5 Some examples / ORCA_manual_6_1_0
Call the recommanded FMM parameters through the keyword line:

``` 
!QMMM wB97X-D3BJ RIJCOSX FMM-QMMM

## [SyntaxCommand] ! wB97X-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword:  
! wB97X-3c

## [SyntaxPattern] ! wB97X-3c / ! vDZP @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword:  
! wB97X-3c  
The vDZP basis set alone is utilized as follows (note that the corresponding large-core ECPs are called automatically):  
! vDZP

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- option:29cc68380e0ee7a5
- option:260001e310ae75df
- option:4fdb348f6811ca63
- pattern:eb88dca99a7ccb71
- command:85df97fc9f7337db
- pattern:f3713d718834af06
- usecase:794a749a1cb93917: Use ωB97X-3c | UseCase | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
- option:3b6309bc98a38b8c: WB97X-V | SyntaxOption | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: wb97xd, wb97xd3, wb97x
- matched: wb97x, wb97xd3
- missing: wb97xd
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:29cc68380e0ee7a5: WB97X-D3
- option:260001e310ae75df: WB97X
- command:85df97fc9f7337db: ! wB97X-3c
- option:4fdb348f6811ca63: WB97X-D3BJ

Sources:
{
  "citations": [
    {
      "uid": "option:29cc68380e0ee7a5"
    },
    {
      "uid": "option:260001e310ae75df"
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
      "uid": "pattern:f3713d718834af06"
    },
    {
      "uid": "usecase:794a749a1cb93917",
      "name": "Use ωB97X-3c",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:3b6309bc98a38b8c",
      "name": "WB97X-V",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0"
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
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "wb97xd",
      "wb97xd3",
      "wb97x"
    ],
    "matched": [
      "wb97x",
      "wb97xd3"
    ],
    "missing": [
      "wb97xd"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:29cc68380e0ee7a5",
      "name": "WB97X-D3",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97xd3"
      ]
    },
    {
      "uid": "option:260001e310ae75df",
      "name": "WB97X",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97x"
      ]
    },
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
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/evidence/kg_queries/20260912_073842_7e8d8c04/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260912_150716_c4e60e70/artifacts/evidence/kg_queries/20260912_073842_7e8d8c04/answer.md
Question: Is wB97X-D (with the D2-style dispersion) available in ORCA 6, or only wB97X-D3? What is the exact keyword for wB97X-D dispersion-corrected functional
Answer excerpt:
# ORCA manual KG answer

## Question

Is wB97X-D (with the D2-style dispersion) available in ORCA 6, or only wB97X-D3? What is the exact keyword for wB97X-D dispersion-corrected functional

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: wb97xd, d2style. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] D2 @ 2 Essential Calculation Elements / 2.19 ORCA and Symmetry / 2.19.4 Irreducible representations of D2h and subgroups / ORCA_manual_6_1_0
Table 2.65: Species and species product table of point group *D*2.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] WB97X-D3 @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3 [243] | WB97X-D3 | 19.5728 – 100 | 0.25 | —`

## [SyntaxOption] WB97X-D3BJ @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3(BJ) [212] | WB97X-D3BJ | 16.7 – 100 | 0.30 | —`

## [SyntaxPattern] D2 species table @ 2 Essential Calculation Elements / 2.19 ORCA and Symmetry / 2.19.4 Irreducible representations of D2h and subgroups / ORCA_manual_6_1_0
Table 2.65: Species and species product table of point group *D*2. The species table for *D*2 has been obtained by dropping the center of inversion and the mirror planes from the species table for *D*2*h* (see Table 2.66).

## [SyntaxCommand] ! wB97X-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword:  
! wB97X-3c

## [SyntaxOption] WB97X @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X [241] | WB97X | 15.7706 – 100 | 0.30 | —`

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- concept:b25b0651e4b6e887
- option:29cc68380e0ee7a5
- option:4fdb348f6811ca63
- pattern:790c87f414023850
- command:85df97fc9f7337db
- option:260001e310ae75df
- pattern:f3713d718834af06: ! wB97X-3c / ! vDZP | SyntaxPattern | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
- usecase:794a749a1cb93917: Use ωB97X-3c | UseCase | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: wb97xd, d2style, wb97xd3
- matched: wb97xd3
- missing: wb97xd, d2style
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:29cc68380e0ee7a5: WB97X-D3
- pattern:790c87f414023850: D2 species table
- command:85df97fc9f7337db: ! wB97X-3c
- option:4fdb348f6811ca63: WB97X-D3BJ

Sources:
{
  "citations": [
    {
      "uid": "concept:b25b0651e4b6e887"
    },
    {
      "uid": "option:29cc68380e0ee7a5"
    },
    {
      "uid": "option:4fdb348f6811ca63"
    },
    {
      "uid": "pattern:790c87f414023850"
    },
    {
      "uid": "command:85df97fc9f7337db"
    },
    {
      "uid": "option:260001e310ae75df"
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
    "source_count": 6,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 3
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "wb97xd",
      "d2style",
      "wb97xd3"
    ],
    "matched": [
      "wb97xd3"
    ],
    "missing": [
      "wb97xd",
      "d2style"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:29cc68380e0ee7a5",
      "name": "WB97X-D3",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97xd3"
      ]
    },
    {
      "uid": "pattern:790c87f414023850",
      "name": "D2 species table",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.19 ORCA and Symmetry / 2.19.4 Irreducible representations of D2h and subgroups / ORCA_manual_6_1_0"
    },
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
    }
  ]
}

