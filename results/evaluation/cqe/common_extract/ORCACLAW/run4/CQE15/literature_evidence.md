## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181716_413d1529/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181716_413d1529/answer.md
Question: How to run a conical intersection optimization between two TDDFT/TDA states in ORCA 6.0? What keywords are needed (e.g. %tddft, DoSOC, IROOT, and the CI geometry optimization)?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a conical intersection optimization between two TDDFT/TDA states in ORCA 6.0? What keywords are needed (e.g. %tddft, DoSOC, IROOT, and the CI geometry optimization)?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ci. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] DOSOC @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.10 Spin-orbit coupling / ORCA_manual_6_1_0
DOSOC

## [Conceptual context] TDA @ 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
TDA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute intersystem crossing rates: compute intersystem crossing rates, or non-radiative transition rates between states of different multiplicities. This can be calculated if one has two geometries, two Hessians, and the relevant spin-orbit coupling matrix elements.
- [SyntaxOption] ISCFSHESSIAN: the Hessians should be provided by ISCISHESSIAN and ISCFSHESSIAN for the initial and final states, respectively.
- [SyntaxOption] ISCFSHESS: ISCFSHESS "ANT_T1.hess"
- [SyntaxOption] ISCISHESS: ISCISHESS "ANT_S1.hess"
- [SyntaxOption] trootssl: TROOTSSL 0
- [SyntaxCommand] !ESD(ISC): Here ESD(ISC) should be used on the main input to indicate an InterSystem Crossing calculation.
- [SyntaxParameter] ANT_S1.hess: ISCISHESSIAN "ANT_S1.hess"

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] Tda @ 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0
Tda false

## [EnvironmentVariable] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 13
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:acb4cc18a8c392c4
- environmentvariable:272513685d04d18b
- section:6c6a1650b3f7a778
- block:7c287728bad99d4d
- option:272513685d04d18b
- environmentvariable:e888117612c7316f
- pattern:612f9e769ed16f41: %TDDFT NROOTS 5 SROOT 1 TROOT 1 TROOTSSL 0 DOSOC TRUE END | SyntaxPattern | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0
- chunk:1b07e6e6bc17c99b: Chunk 429 | Chunk | Chunk 429

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, tda, dosoc, iroot, ci
- matched: dosoc, tda, iroot, tddft
- missing: ci
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:acb4cc18a8c392c4: DOSOC
- environmentvariable:272513685d04d18b: TDA
- environmentvariable:e888117612c7316f: IROOT
- pattern:612f9e769ed16f41: %TDDFT NROOTS 5 SROOT 1 TROOT 1 TROOTSSL 0 DOSOC TRUE END

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:acb4cc18a8c392c4"
    },
    {
      "uid": "environmentvariable:272513685d04d18b"
    },
    {
      "uid": "section:6c6a1650b3f7a778"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:272513685d04d18b"
    },
    {
      "uid": "environmentvariable:e888117612c7316f"
    },
    {
      "uid": "pattern:612f9e769ed16f41",
      "name": "%TDDFT NROOTS 5 SROOT 1 TROOT 1 TROOTSSL 0 DOSOC TRUE END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0"
    },
    {
      "uid": "chunk:1b07e6e6bc17c99b",
      "name": "Chunk 429",
      "kind": "Chunk",
      "source": "Chunk 429"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 13,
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
      "tda",
      "dosoc",
      "iroot",
      "ci"
    ],
    "matched": [
      "dosoc",
      "tda",
      "iroot",
      "tddft"
    ],
    "missing": [
      "ci"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:acb4cc18a8c392c4",
      "name": "DOSOC",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.10 Spin-orbit coupling / ORCA_manual_6_1_0",
      "matched_literals": [
        "dosoc"
      ]
    },
    {
      "uid": "environmentvariable:272513685d04d18b",
      "name": "TDA",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "tda"
      ]
    },
    {
      "uid": "environmentvariable:e888117612c7316f",
      "name": "IROOT",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0",
      "matched_literals": [
        "iroot"
      ]
    },
    {
      "uid": "pattern:612f9e769ed16f41",
      "name": "%TDDFT NROOTS 5 SROOT 1 TROOT 1 TROOTSSL 0 DOSOC TRUE END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181718_6614288c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181718_6614288c/answer.md
Question: How to run spin-flip TDDFT (SF-TDDFT / SF-TDA) in ORCA 6.0 using a triplet reference to describe singlet biradical states? What keywords select the spin-flip and reference determinant?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run spin-flip TDDFT (SF-TDDFT / SF-TDA) in ORCA 6.0 using a triplet reference to describe singlet biradical states? What keywords select the spin-flip and reference determinant?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SF-TDA @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
The collinear spin-flip version of CIS/TDA (always starting from an open-shell reference!) can be invoked in a similar manner, using: %tddft Nroots 5 sf true end

## [Conceptual context] SF-TDA excited states output @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF-TDA EXCITED STATES ... STATE 1: E= ... <S**2> = ... Mult 1 ... the weight of the individual excitations are printed if larger than 1.0e-02

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Optimize the triplet state with SF-TDA: Now to optimize the triplet state using SF-TDA, one has to use a similar input, except that now IROOT 2 has to be chosen as the one to be optimized
- [SyntaxCommand] !DEF2-TZVPD OPT: !DEF2-TZVPD OPT
- [TemplateVariable] funct
...CONTENT_TRUNCATED...
6292.1 cm**-1 <S**2> = 0.022484␣
,→Mult 1
- [SyntaxPattern] STATE 2: E= 0.032615 au 0

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

## [SyntaxPattern] SF-TDA EXCITED STATES @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF-TDA EXCITED STATES

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:297dba9348e69c0d
- concept:2be59590cbe595ba
- section:5fe8d7c0f3d0e514
- block:7c287728bad99d4d
- option:60d31eb37595dd44
- pattern:717e9c2ff8b196c1
- pattern:2f6c06ad77b9ba9a: the weight of the individual excitations are printed if larger than 1.0e-02 | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
- pattern:a65ef47329090dea: %tddft / FIRKEEPFIRSTREF TRUE | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: tddft, sftddft, sftda
- matched: sftddft, sftda, tddft
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- concept:297dba9348e69c0d: SF-TDA
- pattern:717e9c2ff8b196c1: SF-TDA EXCITED STATES
- section:5fe8d7c0f3d0e514: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:297dba9348e69c0d"
    },
    {
      "uid": "concept:2be59590cbe595ba"
    },
    {
      "uid": "section:5fe8d7c0f3d0e514"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "pattern:717e9c2ff8b196c1"
    },
    {
      "uid": "pattern:2f6c06ad77b9ba9a",
      "name": "the weight of the individual excitations are printed if larger than 1.0e-02",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:a65ef47329090dea",
      "name": "%tddft / FIRKEEPFIRSTREF TRUE",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0"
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
      "tddft",
      "sftddft",
      "sftda"
    ],
    "matched": [
      "sftddft",
      "sftda",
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
      "uid": "concept:297dba9348e69c0d",
      "name": "SF-TDA",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0",
      "matched_literals": [
        "sftddft",
        "sftda"
      ]
    },
    {
      "uid": "pattern:717e9c2ff8b196c1",
      "name": "SF-TDA EXCITED STATES",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:5fe8d7c0f3d0e514",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181728_4bf28cad/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181728_4bf28cad/answer.md
Question: ORCA 6 geometry optimization of a minimum energy conical intersection between two states; what is the keyword (e.g. SurfCrossOpt, OptimizeCI, or useGeom loop) and how is it combined with TDDFT state roots?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6 geometry optimization of a minimum energy conical intersection between two states; what is the keyword (e.g. SurfCrossOpt, OptimizeCI, or useGeom loop) and how is it combined with TDDFT state roots?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: optimizeci, usegeom. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOpt

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxCommand] ! B3LYP TZVP Opt SurfCrossOpt SlowConv @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP TZVP Opt SurfCrossOpt SlowConv\n%mecp\nMult 4\nend\n* xyz +1 6\nFe 0.000000 0.000000 0.000000\nO 0.000000 0.000000 1.670000\n*\n```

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

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 13
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- command:95f0b9202b25eec4
- block:7c287728bad99d4d
- option:3750ad3a142338ee
- command:04fc0fba81d0ab3a
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- option:7b3bf4345663e6ac: B3LYP | SyntaxOption | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0
- section:6e7cb77fa21090ba: 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.1 Geometry Optimizations / ORCA_manual_6_1_0 | Section | 4 Structure and Reactivity > 4.1 Geometry Optimizations > 4.1.1 Geometry Optimizations > ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: surfcrossopt, optimizeci, usegeom, tddft
- matched: tddft, surfcrossopt
- missing: optimizeci, usegeom
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- option:3750ad3a142338ee: SurfCrossOpt
- command:04fc0fba81d0ab3a: ! B3LYP TZVP Opt SurfCrossOpt SlowConv
- command:95f0b9202b25eec4: ! SurfCrossOpt

Sources:
{
  "citations": [
    {
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "command:04fc0fba81d0ab3a"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "option:7b3bf4345663e6ac",
      "name": "B3LYP",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:6e7cb77fa21090ba",
      "name": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.1 Geometry Optimizations / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "4 Structure and Reactivity > 4.1 Geometry Optimizations > 4.1.1 Geometry Optimizations > ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 13,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "surfcrossopt",
      "optimizeci",
      "usegeom",
      "tddft"
    ],
    "matched": [
      "tddft",
      "surfcrossopt"
    ],
    "missing": [
      "optimizeci",
      "usegeom"
    ],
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
      "uid": "option:3750ad3a142338ee",
      "name": "SurfCrossOpt",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "surfcrossopt"
      ]
    },
    {
      "uid": "command:04fc0fba81d0ab3a",
      "name": "! B3LYP TZVP Opt SurfCrossOpt SlowConv",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:95f0b9202b25eec4",
      "name": "! SurfCrossOpt",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181729_3a30d4d1/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181729_3a30d4d1/answer.md
Question: ORCA 6 minimum energy crossing point (MECP) between states of different spin (singlet and triplet); is there a built-in optimizer or a recommended approach?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6 minimum energy crossing point (MECP) between states of different spin (singlet and triplet); is there a built-in optimizer or a recommended approach?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## MECP: [UseCase] Find a minimum energy crossing point between two spin states @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
The MECP optimization allows the user to optimize to structures where two different potential energy surfaces (PES1 and PES2) cross each other... For systems with more than two atoms a scan is not sufficient any more and you have to use the MECP optimization.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- usecase:4358891fc92911d4
- concept:572c4c7d3bb900f2: mecp block | Concept | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
- environmentvariable:7e453de9e6b4d28d: MECP | EnvironmentVariable | 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
- concept:b5c54edf9973d8bd: MECP optimization | Concept | 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
- concept:9a2a0deb187f1ac3: MECP effective Hessian calculation | Concept | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- block:42e6be89727f5093: %mecp | SyntaxBlock | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- pattern:b2c430b259c5bddf: casscf_weights[0] = 0.5,0.2,0.2,0.2 | SyntaxPattern | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- option:0f9f2d92c2583ef9: mult | SyntaxOption | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: mecp
- matched: mecp
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- concept:572c4c7d3bb900f2: mecp block
- environmentvariable:7e453de9e6b4d28d: MECP
- block:42e6be89727f5093: %mecp

### Related alternatives

- usecase:4358891fc92911d4: Find a minimum energy crossing point between two spin states
- concept:b5c54edf9973d8bd: MECP optimization
- concept:9a2a0deb187f1ac3: MECP effective Hessian calculation
- pattern:b2c430b259c5bddf: casscf_weights[0] = 0.5,0.2,0.2,0.2

Sources:
{
  "citations": [
    {
      "uid": "usecase:4358891fc92911d4"
    },
    {
      "uid": "concept:572c4c7d3bb900f2",
      "name": "mecp block",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:7e453de9e6b4d28d",
      "name": "MECP",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:b5c54edf9973d8bd",
      "name": "MECP optimization",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:9a2a0deb187f1ac3",
      "name": "MECP effective Hessian calculation",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:42e6be89727f5093",
      "name": "%mecp",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b2c430b259c5bddf",
      "name": "casscf_weights[0] = 0.5,0.2,0.2,0.2",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    },
    {
...CONTENT_TRUNCATED...
ariable",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0",
      "matched_literals": [
        "mecp"
      ]
    },
    {
      "uid": "block:42e6be89727f5093",
      "name": "%mecp",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "mecp"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "usecase:4358891fc92911d4",
      "name": "Find a minimum energy crossing point between two spin states",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:b5c54edf9973d8bd",
      "name": "MECP optimization",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:9a2a0deb187f1ac3",
      "name": "MECP effective Hessian calculation",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b2c430b259c5bddf",
      "name": "casscf_weights[0] = 0.5,0.2,0.2,0.2",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181742_7b5d9a24/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181742_7b5d9a24/answer.md
Question: Full syntax of the conical intersection geometry optimization in ORCA (section 4.9 Conical Intersections), including how to specify which two states (e.g. S0 and S1) and the branching plane, gradient difference vector and derivative coupling.
Answer excerpt:
# ORCA manual KG answer

## Question

Full syntax of the conical intersection geometry optimization in ORCA (section 4.9 Conical Intersections), including how to specify which two states (e.g. S0 and S1) and the branching plane, gradient difference vector and derivative coupling.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- An input option is available since ORCA 6.0 to preserve the full eight-fold permutational symmetry of the two-electron integrals:

Knowledge-graph evidence retrieved separately for each compared concept:

## S0: [Recommendation] Use SF-TD-DFT for ground state-excited state CI @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0
Instead, it is advised to use SF-TD-DFT for this purpose, e.g. use the T1 state as the reference state, and calculate both the S0 and S1 states as excited states.

## S1: [Concept] H = -2J S1 S2 @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.13 orca__eca / ORCA_manual_6_1_0
Exchange coupling constant (H = -2J S1 S2)

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- usecase:d1d84f2a43d766e4
- recommendation:b2c8091661053060
- concept:d0eeb8ff1491dcc0
- param:8ddf878039b70767: s1 | SyntaxParameter | 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
- option:60d31eb37595dd44: SF | SyntaxOption | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
- block:39f96b6cf2ce015a: %CONICAL | SyntaxBlock | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
- pattern:5a622a0a5993f605: %CONICAL / METHOD GRADIENT_PROJECTION / END | SyntaxPattern | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
- pattern:7a4a502c78904913: %CONICAL / METHOD GP_NONACME / END | SyntaxPattern | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.2 Gradient Projection without NACME / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- An input option is available since ORCA 6.0 to preserve the full eight-fold permutational symmetry of the two-electron integrals:

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: s0, s1
- matched: s1
- missing: s0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:8ddf878039b70767: s1
- recommendation:b2c8091661053060: Use SF-TD-DFT for ground state-excited state CI
- concept:d0eeb8ff1491dcc0: H = -2J S1 S2
- option:60d31eb37595dd44: SF

Sources:
{
  "citations": [
    {
      "uid": "usecase:d1d84f2a43d766e4"
    },
    {
      "uid": "recommendation:b2c8091661053060"
    },
    {
      "uid": "concept:d0eeb8ff1491dcc0"
    },
    {
      "uid": "param:8ddf878039b70767",
      "name": "s1",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:39f96b6cf2ce015a",
      "name": "%CONICAL",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:5a622a0a5993f605",
      "name": "%CONICAL / METHOD GRADIENT_PROJECTION / END",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:7a4a502c78904913",
      "name": "%CONICAL / METHOD GP_NONACME / END",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.2 Gradient Projection without NACME / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "ver
...CONTENT_TRUNCATED...
status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "s0",
      "s1"
    ],
    "matched": [
      "s1"
    ],
    "missing": [
      "s0"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "param:8ddf878039b70767",
      "name": "s1",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0",
      "matched_literals": [
        "s1"
      ]
    },
    {
      "uid": "recommendation:b2c8091661053060",
      "name": "Use SF-TD-DFT for ground state-excited state CI",
      "kind": "Recommendation",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:d0eeb8ff1491dcc0",
      "name": "H = -2J S1 S2",
      "kind": "Concept",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.13 orca__eca / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181743_44ede57d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181743_44ede57d/answer.md
Question: Full %mecp block syntax for minimum energy crossing point optimization in ORCA 6, including how to specify the two multiplicities or states, number of roots, and the SurfCrossOpt keyword.
Answer excerpt:
# ORCA manual KG answer

## Question

Full %mecp block syntax for minimum energy crossing point optimization in ORCA 6, including how to specify the two multiplicities or states, number of roots, and the SurfCrossOpt keyword.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] casscf_weights[0] = 0.5,0.2,0.2,0.2 @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
casscf_weights[0] = 0.5,0.2,0.2,0.2 # singlet weights

## [SyntaxBlock] %mecp @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
%mecp

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxCommand] ! B3LYP TZVP Opt SurfCrossOpt SlowConv @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP TZVP Opt SurfCrossOpt SlowConv\n%mecp\nMult 4\nend\n* xyz +1 6\nFe 0.000000 0.000000 0.000000\nO 0.000000 0.000000 1.670000\n*\n```

## [SyntaxCommand] ! B3LYP SV SurfCrossOpt SurfCrossNumFreq @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP SV SurfCrossOpt SurfCrossNumFreq\n%mecp\nMult 1\nend\n*xyz 1 3\nC 0.000000 0.000000 0.000000\nH 0.000000 0.000000 1.300000\nH 1.026719 0.000000 -0.363000\nO -0.879955 0.000000 -1.088889\nH -0.119662 -0.866667 0.961546\n*\n```

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOpt

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- pattern:b2c430b259c5bddf
- block:42e6be89727f5093
- option:3750ad3a142338ee
- command:04fc0fba81d0ab3a
- command:1e6f81603f3bb3d5
- command:95f0b9202b25eec4
- option:0f9f2d92c2583ef9: mult | SyntaxOption | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0
- option:03cfc3fd8efd13a8: MOInp | SyntaxOption | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: mecp, surfcrossopt
- matched: surfcrossopt, mecp
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- block:42e6be89727f5093: %mecp
- pattern:b2c430b259c5bddf: casscf_weights[0] = 0.5,0.2,0.2,0.2
- command:04fc0fba81d0ab3a: ! B3LYP TZVP Opt SurfCrossOpt SlowConv

Sources:
{
  "citations": [
    {
      "uid": "pattern:b2c430b259c5bddf"
    },
    {
      "uid": "block:42e6be89727f5093"
    },
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "command:04fc0fba81d0ab3a"
    },
    {
      "uid": "command:1e6f81603f3bb3d5"
    },
    {
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "option:0f9f2d92c2583ef9",
      "name": "mult",
      "kind": "SyntaxOption",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:03cfc3fd8efd13a8",
      "name": "MOInp",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0"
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
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "mecp",
      "surfcrossopt"
    ],
    "matched": [
      "surfcrossopt",
      "mecp"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:3750ad3a142338ee",
      "name": "SurfCrossOpt",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "surfcrossopt"
      ]
    },
    {
      "uid": "block:42e6be89727f5093",
      "name": "%mecp",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "mecp"
      ]
    },
    {
      "uid": "pattern:b2c430b259c5bddf",
      "name": "casscf_weights[0] = 0.5,0.2,0.2,0.2",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:04fc0fba81d0ab3a",
      "name": "! B3LYP TZVP Opt SurfCrossOpt SlowConv",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181808_022981ed/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181808_022981ed/answer.md
Question: How does SurfCrossOpt MECP optimization in ORCA handle two states of different multiplicity using TDDFT, e.g. the singlet ground state and triplet first excited state? Does %mecp Mult specify the number of roots of the second surface?
Answer excerpt:
# ORCA manual KG answer

## Question

How does SurfCrossOpt MECP optimization in ORCA handle two states of different multiplicity using TDDFT, e.g. the singlet ground state and triplet first excited state? Does %mecp Mult specify the number of roots of the second surface?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## SurfCrossOpt: [UseCase] Configure an MECP optimization with PES2 settings @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
For MECP optimizations the following options exist:

```
%mecp
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt
SurfCrossNumFreq true # switches on the MECP effective Hessian
calculation
alternatively use: ! SurfCrossNumFreq
separate MO input for the second spin state (PES2)
moinp "Myfile.gbw"# MO input for PES2
information on the electronic structure of PES 2
Mult 3 # multiplicity of PES2
brokenSym 1,1 # broken symmetry for PES2
```

No direct graph match was found for: %mecp, TDDFT

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- usecase:dec0dde48251dcbf
- option:3750ad3a142338ee: SurfCrossOpt | SyntaxOption | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
- environmentvariable:7e453de9e6b4d28d: MECP | EnvironmentVariable | 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
- pattern:b2c430b259c5bddf: casscf_weights[0] = 0.5,0.2,0.2,0.2 | SyntaxPattern | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- command:04fc0fba81d0ab3a: ! B3LYP TZVP Opt SurfCrossOpt SlowConv | SyntaxCommand | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
- command:1e6f81603f3bb3d5: ! B3LYP SV SurfCrossOpt SurfCrossNumFreq | SyntaxCommand | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
- command:95f0b9202b25eec4: ! SurfCrossOpt | SyntaxCommand | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: surfcrossopt, mecp, tddft
- matched: surfcrossopt, mecp, tddft
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- block:7c287728bad99d4d: %TDDFT
- environmentvariable:7e453de9e6b4d28d: MECP
- usecase:dec0dde48251dcbf: Configure an MECP optimization with PES2 settings

Sources:
{
  "citations": [
    {
      "uid": "usecase:dec0dde48251dcbf"
    },
    {
      "uid": "option:3750ad3a142338ee",
      "name": "SurfCrossOpt",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:7e453de9e6b4d28d",
      "name": "MECP",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b2c430b259c5bddf",
      "name": "casscf_weights[0] = 0.5,0.2,0.2,0.2",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:04fc0fba81d0ab3a",
      "name": "! B3LYP TZVP Opt SurfCrossOpt SlowConv",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:1e6f81603f3bb3d5",
      "name": "! B3LYP SV SurfCrossOpt SurfCrossNumFreq",
      "kind": "SyntaxCommand",
      "source": "4
...CONTENT_TRUNCATED...
"surfcrossopt",
      "mecp",
      "tddft"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:3750ad3a142338ee",
      "name": "SurfCrossOpt",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "surfcrossopt"
      ]
    },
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
      "uid": "environmentvariable:7e453de9e6b4d28d",
      "name": "MECP",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0",
      "matched_literals": [
        "mecp"
      ]
    },
    {
      "uid": "usecase:dec0dde48251dcbf",
      "name": "Configure an MECP optimization with PES2 settings",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181926_fb8e43bd/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181926_fb8e43bd/answer.md
Question: Complete %CONICAL block options in ORCA 6 for conical intersection minimization: METHOD values (GRADIENT_PROJECTION, GP_NONACME), how to specify which two states are intersected (IROOT, roots), and the BRANCHING PLANE / gradient difference / derivative coupling options.
Answer excerpt:
# ORCA manual KG answer

## Question

Complete %CONICAL block options in ORCA 6 for conical intersection minimization: METHOD values (GRADIENT_PROJECTION, GP_NONACME), how to specify which two states are intersected (IROOT, roots), and the BRANCHING PLANE / gradient difference / derivative coupling options.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: method. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CONICAL block @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.2 Gradient Projection without NACME / ORCA_manual_6_1_0
```
%CONICAL
METHOD GP_NONACME
END
```

## [Conceptual context] GRADIENT_PROJECTION @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
GRADIENT_PROJECTION

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] %CONICAL / METHOD GRADIENT_PROJECTION / END @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
```
%CONICAL
METHOD GRADIENT_PROJECTION #or simply GP
END
```

## [SyntaxBlock] %CONICAL @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
%CONICAL
METHOD GRADIENT_PROJECTION #or simply GP
END

## [SyntaxOption] method @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
``` %method
method HF
END ```

## [SyntaxParameter] GRADIENT_PROJECTION @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
METHOD GRADIENT_PROJECTION #or simply GP

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:62f5af543c819e4b
- environmentvariable:54ef7360dce708a0
- pattern:5a622a0a5993f605
- block:39f96b6cf2ce015a
- option:ea9f6aca279138c5
- param:54ef7360dce708a0
- param:fe0d1bef194a6dc2: GP_NONACME | SyntaxParameter | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.2 Gradient Projection without NACME / ORCA_manual_6_1_0
- environmentvariable:e888117612c7316f: IROOT | EnvironmentVariable | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: conical, method, gradientprojection, gpnonacme, iroot
- matched: gpnonacme, conical, iroot, gradientprojection
- missing: method
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:39f96b6cf2ce015a: %CONICAL
- param:fe0d1bef194a6dc2: GP_NONACME
- environmentvariable:e888117612c7316f: IROOT
- environmentvariable:54ef7360dce708a0: GRADIENT_PROJECTION

Sources:
{
  "citations": [
    {
      "uid": "concept:62f5af543c819e4b"
    },
    {
      "uid": "environmentvariable:54ef7360dce708a0"
    },
    {
      "uid": "pattern:5a622a0a5993f605"
    },
    {
      "uid": "block:39f96b6cf2ce015a"
    },
    {
      "uid": "option:ea9f6aca279138c5"
    },
    {
      "uid": "param:54ef7360dce708a0"
    },
    {
      "uid": "param:fe0d1bef194a6dc2",
      "name": "GP_NONACME",
      "kind": "SyntaxParameter",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.2 Gradient Projection without NACME / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:e888117612c7316f",
      "name": "IROOT",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0"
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
      "conical",
      "method",
      "gradientprojection",
      "gpnonacme",
      "iroot"
    ],
    "matched": [
      "gpnonacme",
      "conical",
      "iroot",
      "gradientprojection"
    ],
    "missing": [
      "method"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:39f96b6cf2ce015a",
      "name": "%CONICAL",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0",
      "matched_literals": [
        "conical"
      ]
    },
    {
      "uid": "param:fe0d1bef194a6dc2",
      "name": "GP_NONACME",
      "kind": "SyntaxParameter",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.2 Gradient Projection without NACME / ORCA_manual_6_1_0",
      "matched_literals": [
        "gpnonacme"
      ]
    },
    {
      "uid": "environmentvariable:e888117612c7316f",
      "name": "IROOT",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0",
      "matched_literals": [
        "iroot"
      ]
    },
    {
      "uid": "environmentvariable:54ef7360dce708a0",
      "name": "GRADIENT_PROJECTION",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0",
      "matched_literals": [
        "gradientprojection"
      ]
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181928_ccfe9fe6/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_181928_ccfe9fe6/answer.md
Question: ORCA conical intersection optimization between S0 (ground) and S1 using SF-TD-DFT from a T1 triplet reference; full input example showing how to activate SF, the CONICAL block, and which roots correspond to S0 and S1.
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA conical intersection optimization between S0 (ground) and S1 using SF-TD-DFT from a T1 triplet reference; full input example showing how to activate SF, the CONICAL block, and which roots correspond to S0 and S1.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s0, s1, t1. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Use SF-TD-DFT for ground state-excited state CI @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0
Instead, it is advised to use SF-TD-DFT for this purpose, e.g. use the T1 state as the reference state, and calculate both the S0 and S1 states as excited states.

## [Conceptual context] SF-TD-DFT @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
- [SyntaxOption] IROOTMULT: IROOTMULT TRIPLET would search in the triplet PES
- [SyntaxOption] JROOT: JROOT 1
- [SyntaxPattern] TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187: TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187

## [UseCase] Instead, it is advised to use SF-TD-DFT for this purpose, e.g. @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0
Instead, it is advised to use SF-TD-DFT for this purpose, e.g.

## [UseCase] Please check the section *Collinear Spin-Flip TDA (SF-TD-DFT)* for more details on how to use... @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
Please check the section *Collinear Spin-Flip TDA (SF-TD-DFT)* for more details on how to use...

## [SyntaxPattern] SF true @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF true

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- recommendation:b2c8091661053060
- concept:8e635c72daeba181
- section:df12d23db0203c04
- usecase:4114acb6e803e8d2
- usecase:13fa309275897fa0
- pattern:5851c5b6196e40bb
- option:60d31eb37595dd44: SF | SyntaxOption | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
- block:39f96b6cf2ce015a: %CONICAL | SyntaxBlock | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: s0, s1, sftddft, t1, sf
- matched: sf, sftddft
- missing: s0, s1, t1
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:60d31eb37595dd44: SF
- concept:8e635c72daeba181: SF-TD-DFT
- block:39f96b6cf2ce015a: %CONICAL
- usecase:97af6538740ccf93: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

Sources:
{
  "citations": [
    {
      "uid": "recommendation:b2c8091661053060"
    },
    {
      "uid": "concept:8e635c72daeba181"
    },
    {
      "uid": "section:df12d23db0203c04"
    },
    {
      "uid": "usecase:4114acb6e803e8d2"
    },
    {
      "uid": "usecase:13fa309275897fa0"
    },
    {
      "uid": "pattern:5851c5b6196e40bb"
    },
    {
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:39f96b6cf2ce015a",
      "name": "%CONICAL",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0"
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
      "s0",
      "s1",
      "sftddft",
      "t1",
      "sf"
    ],
    "matched": [
      "sf",
      "sftddft"
    ],
    "missing": [
      "s0",
      "s1",
      "t1"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "sf"
      ]
    },
    {
      "uid": "concept:8e635c72daeba181",
      "name": "SF-TD-DFT",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "sftddft"
      ]
    },
    {
      "uid": "block:39f96b6cf2ce015a",
      "name": "%CONICAL",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:97af6538740ccf93",
      "name": "SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_183102_0abb5bd6/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_183102_0abb5bd6/answer.md
Question: In ORCA 6 conical intersection optimization with %CONICAL, how are the two intersecting states selected? Is there a JROOT or second root keyword, and does IRoot select the upper state? Full options list for the %CONICAL block.
Answer excerpt:
# ORCA manual KG answer

## Question

In ORCA 6 conical intersection optimization with %CONICAL, how are the two intersecting states selected? Is there a JROOT or second root keyword, and does IRoot select the upper state? Full options list for the %CONICAL block.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] full @ 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.4 Accuracy / ORCA_manual_6_1_0
full

## [Conceptual context] conical @ 4 Structure and Reactivity / 4.9 Conical Intersections / ORCA_manual_6_1_0
conical

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Request a conical intersection minimum between two excited states: In an analogous way, the conical intersection minima between two excited states can be requested by selection both an IROOT and a JROOT, shown below.
- [SyntaxOption] IROOTMULT: IROOTMULT TRIPLET would search in the triplet PES
- [SyntaxOption] JROOT: JROOT 1
- [SyntaxOption] SF: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
- [SyntaxPattern] TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187: TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187

## [SyntaxOption] JROOT @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
JROOT 1

## [SyntaxOption] iroot @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0
iroot 0 # root for given imult counting from zero

## [EnvironmentVariable] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:e9dc924f238fa6cc
- concept:ef375dc0871cb5f6
- section:df12d23db0203c04
- option:432a9b7e8ae2eb52
- option:e888117612c7316f
- environmentvariable:e888117612c7316f
- chunk:1b07e6e6bc17c99b: Chunk 429 | Chunk | Chunk 429
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: conical, jroot, iroot, root, full
- matched: iroot, jroot, full, conical, root
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:e888117612c7316f: iroot
- option:432a9b7e8ae2eb52: JROOT
- concept:e9dc924f238fa6cc: full
- concept:ef375dc0871cb5f6: conical

Sources:
{
  "citations": [
    {
      "uid": "concept:e9dc924f238fa6cc"
    },
    {
      "uid": "concept:ef375dc0871cb5f6"
    },
    {
      "uid": "section:df12d23db0203c04"
    },
    {
      "uid": "option:432a9b7e8ae2eb52"
    },
    {
      "uid": "option:e888117612c7316f"
    },
    {
      "uid": "environmentvariable:e888117612c7316f"
    },
    {
      "uid": "chunk:1b07e6e6bc17c99b",
      "name": "Chunk 429",
      "kind": "Chunk",
      "source": "Chunk 429"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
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
      "conical",
      "jroot",
      "iroot",
      "root",
      "full"
    ],
    "matched": [
      "iroot",
      "jroot",
      "full",
      "conical",
      "root"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:e888117612c7316f",
      "name": "iroot",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "iroot"
      ]
    },
    {
      "uid": "option:432a9b7e8ae2eb52",
      "name": "JROOT",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "jroot"
      ]
    },
    {
      "uid": "concept:e9dc924f238fa6cc",
      "name": "full",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.4 Accuracy / ORCA_manual_6_1_0",
      "matched_literals": [
        "full"
      ]
    },
    {
      "uid": "concept:ef375dc0871cb5f6",
      "name": "conical",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / ORCA_manual_6_1_0",
      "matched_literals": [
        "conical"
      ]
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_183103_47364727/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_183103_47364727/answer.md
Question: ORCA CI optimization: does %CONICAL need a separate option to specify the two roots being intersected (e.g. ROOT1 and ROOT2, or IROOT and JROOT)? What is the exact keyword for the second state in a conical intersection search?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA CI optimization: does %CONICAL need a separate option to specify the two roots being intersected (e.g. ROOT1 and ROOT2, or IROOT and JROOT)? What is the exact keyword for the second state in a conical intersection search?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: root1, root2. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

## [Conceptual context] conical @ 4 Structure and Reactivity / 4.9 Conical Intersections / ORCA_manual_6_1_0
conical

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] %CONICAL / METHOD GRADIENT_PROJECTION / END @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
```
%CONICAL
METHOD GRADIENT_PROJECTION #or simply GP
END
```

## [SyntaxBlock] %CONICAL @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
%CONICAL
METHOD GRADIENT_PROJECTION #or simply GP
END

## [SyntaxPattern] IROOT= n: energy au eV cm**-1 @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.4 Excited States with ADC2 / ORCA_manual_6_1_0
IROOT= 1: 0.146914 au 3.998 eV 32243.8 cm**-1

## [SyntaxPattern] %CONICAL / METHOD GP_NONACME / END @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.2 Gradient Projection without NACME / ORCA_manual_6_1_0
```
%CONICAL
METHOD GP_NONACME
END
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 13
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:e888117612c7316f
- concept:ef375dc0871cb5f6
- pattern:5a622a0a5993f605
- block:39f96b6cf2ce015a
- pattern:9fb43d8ccd09e0a4
- pattern:7a4a502c78904913
- option:ea9f6aca279138c5: method | SyntaxOption | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
- option:e80201a204f2fc9f: ETol | SyntaxOption | 3 Model Chemistries / 3.13 Arbitrary Order Coupled-Cluster (MRCC interface) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ci, conical, root1, root2, iroot
- matched: iroot, conical, ci
- missing: root1, root2
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:e888117612c7316f: IROOT
- concept:ef375dc0871cb5f6: conical
- block:39f96b6cf2ce015a: %CONICAL
- pattern:5a622a0a5993f605: %CONICAL / METHOD GRADIENT_PROJECTION / END

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:e888117612c7316f"
    },
    {
      "uid": "concept:ef375dc0871cb5f6"
    },
    {
      "uid": "pattern:5a622a0a5993f605"
    },
    {
      "uid": "block:39f96b6cf2ce015a"
    },
    {
      "uid": "pattern:9fb43d8ccd09e0a4"
    },
    {
      "uid": "pattern:7a4a502c78904913"
    },
    {
      "uid": "option:ea9f6aca279138c5",
      "name": "method",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:e80201a204f2fc9f",
      "name": "ETol",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.13 Arbitrary Order Coupled-Cluster (MRCC interface) / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 13,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "ci",
      "conical",
      "root1",
      "root2",
      "iroot"
    ],
    "matched": [
      "iroot",
      "conical",
      "ci"
    ],
    "missing": [
      "root1",
      "root2"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:e888117612c7316f",
      "name": "IROOT",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0",
      "matched_literals": [
        "iroot"
      ]
    },
    {
      "uid": "concept:ef375dc0871cb5f6",
      "name": "conical",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / ORCA_manual_6_1_0",
      "matched_literals": [
        "conical"
      ]
    },
    {
      "uid": "block:39f96b6cf2ce015a",
      "name": "%CONICAL",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:5a622a0a5993f605",
      "name": "%CONICAL / METHOD GRADIENT_PROJECTION / END",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_183145_e15a949f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_021703_c6adaf68/artifacts/evidence/kg_queries/20260910_183145_e15a949f/answer.md
Question: Complete ORCA 6 input example for S0-S1 conical intersection using SF-TD-DFT, showing %tddft block with SF, NRoots, the %CONICAL block, and how IROOT and JROOT are set for S0 and S1 from a T1 triplet reference.
Answer excerpt:
# ORCA manual KG answer

## Question

Complete ORCA 6 input example for S0-S1 conical intersection using SF-TD-DFT, showing %tddft block with SF, NRoots, the %CONICAL block, and how IROOT and JROOT are set for S0 and S1 from a T1 triplet reference.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s0s1, nroots. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Use SF-TD-DFT for ground state-excited state CI @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0
Instead, it is advised to use SF-TD-DFT for this purpose, e.g. use the T1 state as the reference state, and calculate both the S0 and S1 states as excited states.

## [Conceptual context] SF-TD-DFT @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
- [SyntaxOption] JROOT: JROOT 1
- [SyntaxOption] IROOTMULT: IROOTMULT TRIPLET would search in the triplet PES
- [SyntaxPattern] TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187: TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [UseCase] Instead, it is advised to use SF-TD-DFT for this purpose, e.g. @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0
Instead, it is advised to use SF-TD-DFT for this purpose, e.g.

## [TemplateVariable] %tddft block @ 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.3 Active space selection using TD-DFT densities / ORCA_manual_6_1_0
%tddft
nroots 10
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- recommendation:b2c8091661053060
- concept:8e635c72daeba181
- section:df12d23db0203c04
- block:7c287728bad99d4d
- usecase:4114acb6e803e8d2
- templatevar:d7eb4b799db07d9a
- option:60d31eb37595dd44: SF | SyntaxOption | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
- usecase:97af6538740ccf93: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT | UseCase | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: s0s1, sftddft, tddft, sf, nroots
- matched: sf, sftddft, tddft
- missing: s0s1, nroots
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:60d31eb37595dd44: SF
- templatevar:d7eb4b799db07d9a: %tddft block
- concept:8e635c72daeba181: SF-TD-DFT
- block:7c287728bad99d4d: %TDDFT

Sources:
{
  "citations": [
    {
      "uid": "recommendation:b2c8091661053060"
    },
    {
      "uid": "concept:8e635c72daeba181"
    },
    {
      "uid": "section:df12d23db0203c04"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "usecase:4114acb6e803e8d2"
    },
    {
      "uid": "templatevar:d7eb4b799db07d9a"
    },
    {
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:97af6538740ccf93",
      "name": "SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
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
      "s0s1",
      "sftddft",
      "tddft",
      "sf",
      "nroots"
    ],
    "matched": [
      "sf",
      "sftddft",
      "tddft"
    ],
    "missing": [
      "s0s1",
      "nroots"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "sf"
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
      "uid": "concept:8e635c72daeba181",
      "name": "SF-TD-DFT",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "sftddft"
      ]
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    }
  ]
}

