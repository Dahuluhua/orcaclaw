## output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132059_2c58e855/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132059_2c58e855/answer.md
Question: TD-DFT single point excitation energy calculation syntax, number of roots (NRoots), and how to combine with def2-TZVP basis and RIJCOSX approximation
Answer excerpt:
# ORCA manual KG answer

## Question

TD-DFT single point excitation energy calculation syntax, number of roots (NRoots), and how to combine with def2-TZVP basis and RIJCOSX approximation

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nroots. This is identity coverage, not a completeness/correctness decision.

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

## [SyntaxCommand] !RIJCOSX @ 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / 2.8.4 RIJCOSX / ORCA_manual_6_1_0
The RIJCOSX approximation can be invoked by the !RIJCOSX keyword:

## [SyntaxCommand] ! RIJCOSX @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
! RHF RI-MP2 RIJCOSX def2-TZVP def2/J def2-TZVP/C TightSCF

## [SyntaxPattern] %TDDFT NROOTS 10 END @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0
`%TDDFT NROOTS 10 END`

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:0de89dff96d08807
- section:ca08fdcf6d9e2702
- command:cca72a980e7b8602
- command:3c6b93b685f76706
- command:2d6d3a9d30bda3a5
- pattern:82c2d2c99c0a3ad2
- command:2339a713e6cc9d8d: ! RIJCOSX def2-TZVP/C NOTRAH | SyntaxCommand | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0
- option:d7c95dd61cc35884: Basis | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, nroots, def2tzvp, rijcosx
- matched: def2tzvp, rijcosx, tddft
- missing: nroots
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:2d6d3a9d30bda3a5: ! RIJCOSX
- command:cca72a980e7b8602: ! def2-TZVP
- concept:0de89dff96d08807: TD-DFT.
- pattern:82c2d2c99c0a3ad2: %TDDFT NROOTS 10 END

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
      "uid": "command:3c6b93b685f76706"
    },
    {
      "uid": "command:2d6d3a9d30bda3a5"
    },
    {
      "uid": "pattern:82c2d2c99c0a3ad2"
    },
    {
      "uid": "command:2339a713e6cc9d8d",
      "name": "! RIJCOSX def2-TZVP/C NOTRAH",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0"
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
      "tddft",
      "nroots",
      "def2tzvp",
      "rijcosx"
    ],
    "matched": [
      "def2tzvp",
      "rijcosx",
      "tddft"
    ],
    "missing": [
      "nroots"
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
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132302_906c0f7a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132302_906c0f7a/answer.md
Question: How to invoke the wB97X-D long-range corrected hybrid functional in ORCA simple input line (correct keyword spelling), and is the D3BJ dispersion correction keyword valid
Answer excerpt:
# ORCA manual KG answer

## Question

How to invoke the wB97X-D long-range corrected hybrid functional in ORCA simple input line (correct keyword spelling), and is the D3BJ dispersion correction keyword valid

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: wb97xd, correct, correction. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] D3BJ @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0
D3BJ

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Use vDZP alone: The vDZP basis set alone is utilized as follows (note that the corresponding large-core ECPs are called automatically): ! vDZP
- [SyntaxCommand] ! wB97X-3c: It is invoked with the simple keyword:  
! wB97X-3c
- [SyntaxPattern] ! wB97X-3c / ! vDZP: It is invoked with the simple keyword:  
! wB97X-3c  
The vDZP basis set alone is utilized as follows (note that the corresponding large-core ECPs are called automatically):  
! vDZP

## [SyntaxOption] WB97X-D3BJ @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3(BJ) [212] | WB97X-D3BJ | 16.7 – 100 | 0.30 | —`

## [SyntaxPattern] DLPNO-CCSD(T1) iterative triples correction input pattern @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
DLPNO-CCSD(T1) calculation using the iterative triples correction
! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)
%mdci
TNOSCALES 10.0 #TNO truncation scale for strong triples,␣
,→TNOSCALES*TCutTNO.

```

```
Default setting is 10.0
TNOSCALEW 100.0 #TNO truncation scale for weak triples, TNOSCALEW*TCutTNO
Default setting is 100.0
TriTolE 1e-4 #(T) energy convergence tolerance
Default setting is 1e-4
%end
* xyz 0 1
... (coordinates)
*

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

- environmentvariable:d5b99657ed5924ad
- section:9002cc947403c774
- option:4fdb348f6811ca63
- pattern:b0df97f13ac899ba
- pattern:eb88dca99a7ccb71
- command:85df97fc9f7337db
- pattern:f3713d718834af06: ! wB97X-3c / ! vDZP | SyntaxPattern | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
- usecase:794a749a1cb93917: Use ωB97X-3c | UseCase | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: wb97xd, d3bj, correct, correction
- matched: d3bj
- missing: wb97xd, correct, correction
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:d5b99657ed5924ad: D3BJ
- option:4fdb348f6811ca63: WB97X-D3BJ
- command:85df97fc9f7337db: ! wB97X-3c
- pattern:b0df97f13ac899ba: DLPNO-CCSD(T1) iterative triples correction input pattern

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:d5b99657ed5924ad"
    },
    {
      "uid": "section:9002cc947403c774"
    },
    {
      "uid": "option:4fdb348f6811ca63"
    },
    {
      "uid": "pattern:b0df97f13ac899ba"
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
      "wb97xd",
      "d3bj",
      "correct",
      "correction"
    ],
    "matched": [
      "d3bj"
    ],
    "missing": [
      "wb97xd",
      "correct",
      "correction"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "option:4fdb348f6811ca63",
      "name": "WB97X-D3BJ",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:85df97fc9f7337db",
      "name": "! wB97X-3c",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b0df97f13ac899ba",
      "name": "DLPNO-CCSD(T1) iterative triples correction input pattern",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132314_0575ce3e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132314_0575ce3e/answer.md
Question: EXACT simple input keyword for the wB97X-D functional including its own dispersion, whether the correct ORCA keyword spelling is WB97X-D or WB97XD or wB97XD
Answer excerpt:
# ORCA manual KG answer

## Question

EXACT simple input keyword for the wB97X-D functional including its own dispersion, whether the correct ORCA keyword spelling is WB97X-D or WB97XD or wB97XD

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

## [SyntaxParameter] d' @ 2 Essential Calculation Elements / 2.19 ORCA
...CONTENT_TRUNCATED...
Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0
AVAS can be also used very conveniently in the same fashion for double-d shell calculations with transition-metal complexes (! AVAS(Double-D)).

## [SyntaxCommand] ! AVAS(Valence-D) @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0
The keyword ! AVAS(Valence-D) seeks for all transition-metal atoms in the molecule and inserts a single minimal d basis function for each TM atom.

## [SyntaxPattern] ! wB97X-3c / ! vDZP @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
It is invoked with the simple keyword:  
! wB97X-3c  
The vDZP basis set alone is utilized as follows (note that the corresponding large-core ECPs are called automatically):  
! vDZP

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:38479f202201aa1a
- param:131f04ef3dd102f4
- command:85df97fc9f7337db
- command:a076083ddce28bcb
- command:927e8cf1e1ee7186
- pattern:f3713d718834af06
- usecase:794a749a1cb93917: Use ωB97X-3c | UseCase | 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0
- command:f21285ae4b8f836e: !AutoAux | SyntaxCommand | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0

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

- param:131f04ef3dd102f4: d'
- command:85df97fc9f7337db: ! wB97X-3c
- command:a076083ddce28bcb: ! AVAS(Double-D)
- section:38479f202201aa1a: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "section:38479f202201aa1a"
    },
    {
      "uid": "param:131f04ef3dd102f4"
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
      "uid": "usecase:794a749a1cb93917",
      "name": "Use ωB97X-3c",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.6 ωB97X-3c / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:f21285ae4b8f836e",
      "name": "!AutoAux",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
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
      "uid": "param:131f04ef3dd102f4",
      "name": "d'",
      "kind": "SyntaxParameter",
      "source": "2 Essential Calculation Elements / 2.19 ORCA and Symmetry / 2.19.1 Getting started / ORCA_manual_6_1_0"
    },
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
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132344_2bec3382/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132344_2bec3382/answer.md
Question: DFT range-separated hybrid functional short name in the simple keyword line for wB97XD, WB97XB, wB97X-V, long-range corrected wB97 family, exact table of functional short names
Answer excerpt:
# ORCA manual KG answer

## Question

DFT range-separated hybrid functional short name in the simple keyword line for wB97XD, WB97XB, wB97X-V, long-range corrected wB97 family, exact table of functional short names

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: dft, wb97xd, wb97xb. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Range-separated hybrid functionals @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Range-separated hybrid (RSH) split the two-electron operator used for the exchange into a short-range (SR) and a long-range (LR) regime... In ORCA, all range-separated hybrids use the error function splitting approach by Hirao and coworkers

## [Conceptual context] wB97X-V @ 3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.2 Non-Local Dispersion Correction (VV10)_ DFT-NL / ORCA_manual_6_1_0
Head-Gordon's *ω*B97X-V... functionals are specially fitted variants that use the non-local VV10 kernel to capture London-dispersion effects. They employ the non-self-consistent NL correction by default...

Related or per-literal evidence (must not be combined into the requested structure):

## [TemplateVariable] WB97X-V @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
ωB97X [241]<br>ωB97X-V [242] | WB97X<br>WB97X-V | 15.7706 – 100<br>16.7 – 100 | 0.30<br>0.30 | —<br>—

## [SyntaxOption] WB97 @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97 [241] | WB97 | 0 – 100 | 0.40 | —`

## [SyntaxOption] WB97X-V @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-V [242] | WB97X-V | 16.7 – 100 | 0.30 | —`

## [EnvironmentVariable] WB97 @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
WB97

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- concept:f312aa631f9ac275
- concept:3b6309bc98a38b8c
- templatevar:3b6309bc98a38b8c
- option:adc49053f206e0a9
- option:3b6309bc98a38b8c
- environmentvariable:adc49053f206e0a9
- option:260001e310ae75df: WB97X | SyntaxOption | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
- templatevar:adc49053f206e0a9: WB97 | TemplateVariable | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: dft, wb97xd, wb97xb, wb97xv, wb97
- matched: wb97xv, wb97
- missing: dft, wb97xd, wb97xb
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- templatevar:3b6309bc98a38b8c: WB97X-V
- environmentvariable:adc49053f206e0a9: WB97
- option:adc49053f206e0a9: WB97
- option:260001e310ae75df: WB97X

Sources:
{
  "citations": [
    {
      "uid": "concept:f312aa631f9ac275"
    },
    {
      "uid": "concept:3b6309bc98a38b8c"
    },
    {
      "uid": "templatevar:3b6309bc98a38b8c"
    },
    {
      "uid": "option:adc49053f206e0a9"
    },
    {
      "uid": "option:3b6309bc98a38b8c"
    },
    {
      "uid": "environmentvariable:adc49053f206e0a9"
    },
    {
      "uid": "option:260001e310ae75df",
      "name": "WB97X",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:adc49053f206e0a9",
      "name": "WB97",
      "kind": "TemplateVariable",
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
      "dft",
      "wb97xd",
      "wb97xb",
      "wb97xv",
      "wb97"
    ],
    "matched": [
      "wb97xv",
      "wb97"
    ],
    "missing": [
      "dft",
      "wb97xd",
      "wb97xb"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "templatevar:3b6309bc98a38b8c",
      "name": "WB97X-V",
      "kind": "TemplateVariable",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97xv"
      ]
    },
    {
      "uid": "environmentvariable:adc49053f206e0a9",
      "name": "WB97",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97"
      ]
    },
    {
      "uid": "option:adc49053f206e0a9",
      "name": "WB97",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:260001e310ae75df",
      "name": "WB97X",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132803_2eea91b0/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132803_2eea91b0/answer.md
Question: wB97X-D3 functional correct ORCA keyword spelling, whether it is wB97X-D3 or WB97X-D3BJ, and does it require LibXC or a specific GXC exchange combination or version
Answer excerpt:
# ORCA manual KG answer

## Question

wB97X-D3 functional correct ORCA keyword spelling, whether it is wB97X-D3 or WB97X-D3BJ, and does it require LibXC or a specific GXC exchange combination or version

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: gxc. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] LibXC @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
It is possible to use the functionals provided by LibXC within the ORCA framework. The LibXC version used by ORCA is printed at the beginning of the output.

## [Conceptual context] ORCA @ 5 Spectroscopy and Properties / 5.35 Interface to POLY__ANISO Module / 5.35.2 Files / ORCA_manual_6_1_0
$ORCA/x86_64/otool_poly_aniso < poly_aniso.input > poly_aniso.output

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The LibXC reference should be cited when LibXC is used as part of your calculations.: The LibXC reference should be cited when LibXC is used as part of your calculations.
- [SyntaxOption] LibXCDensityThreshold: LibXCDensityThreshold 1e-12 # seems to be reasonable
- [SyntaxOption] ExtParamXC: The syntax requires one of the ExtParamX, ExtParamC, or ExtParamXC keywords (depending on which functional is modified), followed by the parameter name in quotation marks, and finally the new value.
- [SyntaxOption] LibXCZetaThreshold: LibXCZetaThreshold 2e-16 # def
...CONTENT_TRUNCATED...
er name in quotation marks, and finally the new value. ... ExtParamX "_bt" 0.00444 ... ExtParamX "_alpha" 19.823391 ... ExtParamX "_expo" 3.7868
- [SyntaxCommand] orca -libxcinfo [functional name]: Additional information for a specific funct

## [SyntaxOption] WB97X-D3 @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3 [243] | WB97X-D3 | 19.5728 – 100 | 0.25 | —`

## [SyntaxOption] WB97X-D3BJ @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0
Table row: `ωB97X-D3(BJ) [212] | WB97X-D3BJ | 16.7 – 100 | 0.30 | —`

## [SyntaxPattern] !QMMM wB97X-D3BJ RIJCOSX FMM-QMMM @ 6 Multiscale Simulations / 6.5 Fast Multipole Method / 6.5.5 Some examples / ORCA_manual_6_1_0
Call the recommanded FMM parameters through the keyword line:

``` 
!QMMM wB97X-D3BJ RIJCOSX FMM-QMMM

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- module:2106586f83060567
- envvar:a753c3945400cd54
- section:47a582007f7ce662
- option:29cc68380e0ee7a5
- option:4fdb348f6811ca63
- pattern:eb88dca99a7ccb71
- pattern:36e48b49a537151d: !LibXC simple-input functional selection | SyntaxPattern | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
- option:260001e310ae75df: WB97X | SyntaxOption | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: wb97xd3, wb97xd3bj, libxc, gxc
- matched: wb97xd3bj, wb97xd3, libxc
- missing: gxc
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4fdb348f6811ca63: WB97X-D3BJ
- option:29cc68380e0ee7a5: WB97X-D3
- module:2106586f83060567: LibXC
- pattern:36e48b49a537151d: !LibXC simple-input functional selection

Sources:
{
  "citations": [
    {
      "uid": "module:2106586f83060567"
    },
    {
      "uid": "envvar:a753c3945400cd54"
    },
    {
      "uid": "section:47a582007f7ce662"
    },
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
      "uid": "pattern:36e48b49a537151d",
      "name": "!LibXC simple-input functional selection",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:260001e310ae75df",
      "name": "WB97X",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0"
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
      "wb97xd3",
      "wb97xd3bj",
      "libxc",
      "gxc"
    ],
    "matched": [
      "wb97xd3bj",
      "wb97xd3",
      "libxc"
    ],
    "missing": [
      "gxc"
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
      "uid": "option:29cc68380e0ee7a5",
      "name": "WB97X-D3",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.4 Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97xd3"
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
      "uid": "pattern:36e48b49a537151d",
      "name": "!LibXC simple-input functional selection",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132835_e499557f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_p-nitroaniline_20260910_212009_c632dc6c/artifacts/evidence/kg_queries/20260910_132835_e499557f/answer.md
Question: How to use LibXC functionals in ORCA, specify range-separated hybrid wB97X exchange and correlation via LibXC in %method block, ExtParamXC, or use LibXC keyword
Answer excerpt:
# ORCA manual KG answer

## Question

How to use LibXC functionals in ORCA, specify range-separated hybrid wB97X exchange and correlation via LibXC in %method block, ExtParamXC, or use LibXC keyword

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting with ORCA 5.1 it is possible to modify the "external parameters" of a functional that the LibXC interface provides. The syntax requires one of the ExtParamX, ExtParamC, or ExtParamXC keywords ... followed by the parameter name in quotation marks, and finally the new value.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] LibXC @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
It is possible to use the functionals provided by LibXC within the ORCA framework. The LibXC version used by ORCA is printed at the beginning of the output.

## [Conceptual context] WB97X @ 3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.2 Non-Local Dispersion Correction (VV10)_ DFT-NL / ORCA_manual_6_1_0
WB97X

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The LibXC reference should be cited when LibXC is used as part of your calculations.: The LibXC reference should be cited when LibXC is used
...CONTENT_TRUNCATED...
od HF
END ```

## [SyntaxOption] ExtParamXC @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0
The syntax requires one of the ExtParamX, ExtParamC, or ExtParamXC keywords (depending on which functional is modified), followed by the parameter name in quotation marks, and finally the new value.

## [SyntaxBlock] %METHOD @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0
TABLE[%METHOD] :: # XC grids ; AngularGrid | 1<br>#Lebedev50 ; 2<br>#Lebedev110 ; 3<br>#Lebedev194

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:dc6cb59f5041b8a5
- module:2106586f83060567
- environmentvariable:260001e310ae75df
- section:47a582007f7ce662
- option:ea9f6aca279138c5
- option:be52a5c857be643a
- block:444d0080aafefd44
- workflowstep:0fffcbc3f6b850d1: Using this syntax, parameters for the *DFT-D dispersion corrections* are also set automatical... | WorkflowStep | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting with ORCA 5.1 it is possible to modify the "external parameters" of a functional that the LibXC interface provides. The syntax requires one of the ExtParamX, ExtParamC, or ExtParamXC keywords ... followed by the parameter name in quotation marks, and finally the new value.

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: libxc, wb97x, method, extparamxc
- matched: extparamxc, libxc, wb97x, method
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:be52a5c857be643a: ExtParamXC
- option:ea9f6aca279138c5: method
- module:2106586f83060567: LibXC
- environmentvariable:260001e310ae75df: WB97X

Sources:
{
  "citations": [
    {
      "uid": "concept:dc6cb59f5041b8a5"
    },
    {
      "uid": "module:2106586f83060567"
    },
    {
      "uid": "environmentvariable:260001e310ae75df"
    },
    {
      "uid": "section:47a582007f7ce662"
    },
    {
      "uid": "option:ea9f6aca279138c5"
    },
    {
      "uid": "option:be52a5c857be643a"
    },
    {
      "uid": "block:444d0080aafefd44"
    },
    {
      "uid": "workflowstep:0fffcbc3f6b850d1",
      "name": "Using this syntax, parameters for the *DFT-D dispersion corrections* are also set automatical...",
      "kind": "WorkflowStep",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:dc6cb59f5041b8a5",
      "statement": "Starting with ORCA 5.1 it is possible to modify the \"external parameters\" of a functional that the LibXC interface provides. The syntax requires one of the ExtParamX, ExtParamC, or ExtParamXC keywords ... followed by the parameter name in quotation marks, and finally the new value.",
      "name": "LibXC external parameter modification",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "
...CONTENT_TRUNCATED...
"wb97x",
      "method"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:be52a5c857be643a",
      "name": "ExtParamXC",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.6 LibXC Functional Library / ORCA_manual_6_1_0",
      "matched_literals": [
        "extparamxc"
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
      "uid": "environmentvariable:260001e310ae75df",
      "name": "WB97X",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.2 Non-Local Dispersion Correction (VV10)_ DFT-NL / ORCA_manual_6_1_0",
      "matched_literals": [
        "wb97x"
      ]
    }
  ]
}

