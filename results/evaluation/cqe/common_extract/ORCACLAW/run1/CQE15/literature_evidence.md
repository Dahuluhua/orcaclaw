## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114641_ff8ea544/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114641_ff8ea544/answer.md
Question: ORCA 6.0 minimum energy crossing point MECP optimization and conical intersection optimization input syntax, including SurfCrossingOpt, and spin-flip TDDFT (SF-RI-TDDFT) syntax
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6.0 minimum energy crossing point MECP optimization and conical intersection optimization input syntax, including SurfCrossingOpt, and spin-flip TDDFT (SF-RI-TDDFT) syntax

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: surfcrossingopt, sfritddft. This is identity coverage, not a completeness/correctness decision.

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

## [SyntaxPattern] !BP86 DEF2-SVP TIGHTSCF OPT FREQ %TDDFT NROOTS 10 END @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0
``` !BP86 DEF2-SVP TIGHTSCF OPT FREQ %TDDFT NROOTS 10 ```

## [SyntaxPattern] ! wB97X OPT / %tddft / * xyz 0 1 @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0
! wB97X OPT
%tddft
NRoots 5
IRoot 3
FOLLOWIROOT TRUE
end
* xyz 0 1
N 0.0 0.0 0.0
H 0.0 0.0 1.0
H 0.0 -0.9 0.5
H 0.0 0.9 0.5
*

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:89310437b72fe769
- block:7c287728bad99d4d
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- pattern:f28840f065a8b546
- pattern:45d45bf0b7a071dc
- block:444d0080aafefd44: %METHOD | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0
- block:af8a2f968df949d6: %CIS | SyntaxBlock | 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mecp, surfcrossingopt, tddft, sfritddft
- matched: tddft, mecp
- missing: surfcrossingopt, sfritddft
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- section:89310437b72fe769: Same-section syntax evidence
- block:444d0080aafefd44: %METHOD
- pattern:a65ef47329090dea: %tddft / FIRKEEPFIRSTREF TRUE

Sources:
{
  "citations": [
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
      "uid": "pattern:f28840f065a8b546"
    },
    {
      "uid": "pattern:45d45bf0b7a071dc"
    },
    {
      "uid": "block:444d0080aafefd44",
      "name": "%METHOD",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:af8a2f968df949d6",
      "name": "%CIS",
      "kind": "SyntaxBlock",
      "source": "5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0"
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
      "mecp",
      "surfcrossingopt",
      "tddft",
      "sfritddft"
    ],
    "matched": [
      "tddft",
      "mecp"
    ],
    "missing": [
      "surfcrossingopt",
      "sfritddft"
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
    },
    {
      "uid": "pattern:a65ef47329090dea",
      "name": "%tddft / FIRKEEPFIRSTREF TRUE",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114649_3efbdf41/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114649_3efbdf41/answer.md
Question: How to optimize a minimum energy crossing point between two states in ORCA using the SurfCrossOpt or SurfaceCrossing or CIOpt keywords; what is the syntax for mrcisd or tddft surface crossing optimization
Answer excerpt:
# ORCA manual KG answer

## Question

How to optimize a minimum energy crossing point between two states in ORCA using the SurfCrossOpt or SurfaceCrossing or CIOpt keywords; what is the syntax for mrcisd or tddft surface crossing optimization

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: surfacecrossing, ciopt. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Find a minimum energy crossing point between two spin states: The MECP optimization allows the user to optimize to structures where two different potential energy surfaces (PES1 and PES2) cross each other... For systems with more than two atoms a scan is not sufficient any more and you have to use the MECP optimization.
- [SyntaxCommand] ! B3LYP SV SurfCrossOpt SurfCrossNumFreq: ```\n! B3LYP SV SurfCrossOpt SurfCrossNumFreq\n%mecp\nMult 1\nend\n*xyz 1 3\nC 0.000000 0.000000 0.000000\nH 0.000000 0.000000 1.300000\nH 1.026719 0.000000 -0.363000\nO -0.879955 0.000000 -1.088889\nH -0.119662 -0.866667 0.961546\n*\n```
- [TemplateVariable] TZVP: ! B3LYP TZVP Opt SurfCrossOpt SlowConv
- [SyntaxCommand] ! B3LYP TZVP Opt SurfCrossOpt SlowConv: ```\n! B3LYP TZVP Opt SurfCrossOpt SlowConv\n%mecp\nMult 4\nend\n* xyz +1 6\nFe 0.000000 0.000000 0.000000\nO 0.000000 0.000000 1.670000\n*\n```
- [SyntaxCommand] SV: ! B3LYP SV SurfCrossOpt SurfCrossNumFreq

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOp
...CONTENT_TRUNCATED...
0.000000 1.670000\n*\n```

## [SyntaxCommand] ! B3LYP SV SurfCrossOpt SurfCrossNumFreq @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP SV SurfCrossOpt SurfCrossNumFreq\n%mecp\nMult 1\nend\n*xyz 1 3\nC 0.000000 0.000000 0.000000\nH 0.000000 0.000000 1.300000\nH 1.026719 0.000000 -0.363000\nO -0.879955 0.000000 -1.088889\nH -0.119662 -0.866667 0.961546\n*\n```

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxBlock] %mecp @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
%mecp

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- section:875760bc905650c6
- command:95f0b9202b25eec4
- command:04fc0fba81d0ab3a
- command:1e6f81603f3bb3d5
- option:3750ad3a142338ee
- block:42e6be89727f5093
- option:7b3bf4345663e6ac: B3LYP | SyntaxOption | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0
- pattern:bf75647c9ce80079: MECP optimization input example | SyntaxPattern | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: surfcrossopt, surfacecrossing, ciopt
- matched: surfcrossopt
- missing: surfacecrossing, ciopt
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:95f0b9202b25eec4: ! SurfCrossOpt
- command:04fc0fba81d0ab3a: ! B3LYP TZVP Opt SurfCrossOpt SlowConv
- section:875760bc905650c6: Same-section syntax evidence
- command:1e6f81603f3bb3d5: ! B3LYP SV SurfCrossOpt SurfCrossNumFreq

Sources:
{
  "citations": [
    {
      "uid": "section:875760bc905650c6"
    },
    {
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "command:04fc0fba81d0ab3a"
    },
    {
      "uid": "command:1e6f81603f3bb3d5"
    },
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "block:42e6be89727f5093"
    },
    {
      "uid": "option:7b3bf4345663e6ac",
      "name": "B3LYP",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:bf75647c9ce80079",
      "name": "MECP optimization input example",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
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
      "surfcrossopt",
      "surfacecrossing",
      "ciopt"
    ],
    "matched": [
      "surfcrossopt"
    ],
    "missing": [
      "surfacecrossing",
      "ciopt"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:95f0b9202b25eec4",
      "name": "! SurfCrossOpt",
      "kind": "SyntaxCommand",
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
      "uid": "section:875760bc905650c6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:1e6f81603f3bb3d5",
      "name": "! B3LYP SV SurfCrossOpt SurfCrossNumFreq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114651_e246e181/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114651_e246e181/answer.md
Question: spin flip TDDFT in ORCA: how to request SF-TD-DFT or SF-TDA, singlet from triplet high spin reference, SF excitation window, syntax to target S0 and S1 states
Answer excerpt:
# ORCA manual KG answer

## Question

spin flip TDDFT in ORCA: how to request SF-TD-DFT or SF-TDA, singlet from triplet high spin reference, SF excitation window, syntax to target S0 and S1 states

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: tddft, s0. This is identity coverage, not a completeness/correctness decision.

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
- [TemplateVariable] functional_hyb_gga_xc_bhandhlyp: Functional hyb_gga_xc_bhandhlyp
- [SyntaxPattern] STATE
...CONTENT_TRUNCATED...
al_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

## [SyntaxPattern] SF-TDA EXCITED STATES @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF-TDA EXCITED STATES

## [SyntaxPattern] MCD TD-DFT minimum input @ 5 Spectroscopy and Properties / 5.33 Simulation of (Magnetic) Circular Dichroism and Absorption Spectra / 5.33.2 Running and analyzing MCD calculations in TDDFT module / ORCA_manual_6_1_0
A minimum input to compute the Magnetic Circular Dichroism (MCD) requires setting the keyword DoMCD to true and to include an intensity for the external magnetic field B (in Gauss). An example input for the TD-DFT module is as follows:

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:297dba9348e69c0d
- concept:2be59590cbe595ba
- section:5fe8d7c0f3d0e514
- option:60d31eb37595dd44
- pattern:717e9c2ff8b196c1
- pattern:75913d2535ab7ead
- pattern:2f6c06ad77b9ba9a: the weight of the individual excitations are printed if larger than 1.0e-02 | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
- pattern:5851c5b6196e40bb: SF true | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, sftddft, sftda, sf, s0
- matched: sf, sftddft, sftda
- missing: tddft, s0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:60d31eb37595dd44: SF
- concept:297dba9348e69c0d: SF-TDA
- pattern:717e9c2ff8b196c1: SF-TDA EXCITED STATES
- pattern:75913d2535ab7ead: MCD TD-DFT minimum input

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
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "pattern:717e9c2ff8b196c1"
    },
    {
      "uid": "pattern:75913d2535ab7ead"
    },
    {
      "uid": "pattern:2f6c06ad77b9ba9a",
      "name": "the weight of the individual excitations are printed if larger than 1.0e-02",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:5851c5b6196e40bb",
      "name": "SF true",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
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
      "tddft",
      "sftddft",
      "sftda",
      "sf",
      "s0"
    ],
    "matched": [
      "sf",
      "sftddft",
      "sftda"
    ],
    "missing": [
      "tddft",
      "s0"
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
      "uid": "pattern:75913d2535ab7ead",
      "name": "MCD TD-DFT minimum input",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.33 Simulation of (Magnetic) Circular Dichroism and Absorption Spectra / 5.33.2 Running and analyzing MCD calculations in TDDFT module / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114707_d4b7c02f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114707_d4b7c02f/answer.md
Question: Conical intersection optimization in ORCA section 4.9: what are the exact keywords for finding a minimum energy conical intersection between S0 and S1, the %casscf directive, and how CIOpt or minimum energy CI is requested
Answer excerpt:
# ORCA manual KG answer

## Question

Conical intersection optimization in ORCA section 4.9: what are the exact keywords for finding a minimum energy conical intersection between S0 and S1, the %casscf directive, and how CIOpt or minimum energy CI is requested

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

Exact canonical literal coverage: partial; missing: s0, ciopt. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CI module @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0
The CI module reads in the SCF wavefunction and optimizes the coefficient of the CI expansion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The MP2 correlation energy is insufficient in order to repair the RHF result.: The MP2 correlation energy is insufficient in order to repair the RHF result.
- [SyntaxBlock] %casscf: %casscf nel 2 norb 2 mult 1 nroots 1 TrafoStep RI end
- [SyntaxBlock] %mrci: %mrci tsel 1e-10 tpre 1e-10 end

## [SyntaxParameter] s1 @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
Variable s1 = "alpha"; ... if (s1=s2) ... if (s1="alpha") ...

## [SyntaxBlock] %casscf @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
%casscf nel 2 norb 2 mult 1 nroots 1 TrafoStep RI end

## [SyntaxPattern] %casscf / CI-specific settings / ci / end @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0
%casscf
...
CI specific settings
ci
MaxIter 64
...
end
end

## [SyntaxPattern] %casscf ... end end @ 3 Model Chemistries / 3.16 Density Matrix Renormalization Group (DMRG) / 3.16.4 Keywords / ORCA_manual_6_1_0
``` 
%casscf
...
end
end
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:db4956d643d590c1
- module:9a1ff87aec739789
- section:8cb54bb04da1c2c1
- param:8ddf878039b70767
- block:9f6a9d7dc5557e60
- pattern:3607c7f9a47558f9
- pattern:5ec34a6c656cf3b1
- block:9b3d7169dbeabe12: %casscf ... end | SyntaxBlock | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: s0, s1, casscf, ciopt, ci
- matched: casscf, s1, ci
- missing: s0, ciopt
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:9f6a9d7dc5557e60: %casscf
- param:8ddf878039b70767: s1
- module:9a1ff87aec739789: CI module
- pattern:3607c7f9a47558f9: %casscf / CI-specific settings / ci / end

Sources:
{
  "citations": [
    {
      "uid": "concept:db4956d643d590c1"
    },
    {
      "uid": "module:9a1ff87aec739789"
    },
    {
      "uid": "section:8cb54bb04da1c2c1"
    },
    {
      "uid": "param:8ddf878039b70767"
    },
    {
      "uid": "block:9f6a9d7dc5557e60"
    },
    {
      "uid": "pattern:3607c7f9a47558f9"
    },
    {
      "uid": "pattern:5ec34a6c656cf3b1"
    },
    {
      "uid": "block:9b3d7169dbeabe12",
      "name": "%casscf ... end",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0"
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
      "s0",
      "s1",
      "casscf",
      "ciopt",
      "ci"
    ],
    "matched": [
      "casscf",
      "s1",
      "ci"
    ],
    "missing": [
      "s0",
      "ciopt"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0",
      "matched_literals": [
        "casscf"
      ]
    },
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
      "uid": "module:9a1ff87aec739789",
      "name": "CI module",
      "kind": "Module",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0",
      "matched_literals": [
        "ci"
      ]
    },
    {
      "uid": "pattern:3607c7f9a47558f9",
      "name": "%casscf / CI-specific settings / ci / end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114708_4333a49f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114708_4333a49f/answer.md
Question: ORCA SurfCrossOpt and SurfCrossOptCI for conical intersection optimization between states of the same multiplicity using TDDFT, syntax and keywords
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA SurfCrossOpt and SurfCrossOptCI for conical intersection optimization between states of the same multiplicity using TDDFT, syntax and keywords

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: surfcrossoptci. This is identity coverage, not a completeness/correctness decision.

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
- chunk:1b07e6e6bc17c99b: Chunk 429 | Chunk | Chunk 429

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: surfcrossopt, surfcrossoptci, tddft
- matched: tddft, surfcrossopt
- missing: surfcrossoptci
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
      "surfcrossopt",
      "surfcrossoptci",
      "tddft"
    ],
    "matched": [
      "tddft",
      "surfcrossopt"
    ],
    "missing": [
      "surfcrossoptci"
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


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114720_eabeed89/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114720_eabeed89/answer.md
Question: ORCA conical intersection optimization: the %casscf block keywords for minimum energy conical intersection (MECI) between states of same spin, nroots nelnorb mult, CIstep, OptS, and how to request CI optimization between ground and excited singlet
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA conical intersection optimization: the %casscf block keywords for minimum energy conical intersection (MECI) between states of same spin, nroots nelnorb mult, CIstep, OptS, and how to request CI optimization between ground and excited singlet

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

Exact canonical literal coverage: partial; missing: casscf, meci, opts, ci. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.10 Large-scale approximate CASSCF_ ICE-SCF / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Set CIStep ICE in %casscf: The use is simple: In the %casscf block choose CIStep ICE.
- [SyntaxOption] CIStep ICE: "In the %casscf block choose CIStep ICE."
- [SyntaxOption] CIBufferLength: "CIBufferLength 10240 # ~82kB (factor 8/10³ to get the memory in kB):"
- [SyntaxOption] TGen: "TGen 1e-4 # controls accuracy (default = 1e-4)"
- [SyntaxOption] TVar: "TVar 1e-11 # default = 1e-7 * TGen"
- [SyntaxBlock] %ice: "with keywords as in the %ice block"
- [TemplateVariable] ICEType: ICEType CFGs # select ICE expansion type: 'CFGs' (default), 'DETS' or 'CSFs'
- [SyntaxPattern] %casscf ... CIStep ICE ... refs {2 2 ...} end ... ci ... end end: The code block showing "%casscf ... CIStep ICE ... refs {2 2 ...} end ... ci ... end end"

## [SyntaxBlock] %casscf @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Stati
...CONTENT_TRUNCATED...
yntaxOption] cistep @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.11 Example_ Large Active Spaces using ICE-CI / ORCA_manual_6_1_0
cistep ice ci

## [SyntaxOption] CIStep ICE @ 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.10 Large-scale approximate CASSCF_ ICE-SCF / ORCA_manual_6_1_0
"In the %casscf block choose CIStep ICE."

## [SyntaxPattern] %casscf / CI-specific settings / ci / end @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0
%casscf
...
CI specific settings
ci
MaxIter 64
...
end
end

## [SyntaxBlock] %ice @ 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.10 Large-scale approximate CASSCF_ ICE-SCF / ORCA_manual_6_1_0
"with keywords as in the %ice block"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:db4956d643d590c1
- section:58e458229d8348e4
- block:9f6a9d7dc5557e60
- option:7b24ad66f47a4f77
- option:6c5326f156c50026
- pattern:3607c7f9a47558f9
- block:a91449b152f4f679
- pattern:5ec34a6c656cf3b1: %casscf ... end end | SyntaxPattern | 3 Model Chemistries / 3.16 Density Matrix Renormalization Group (DMRG) / 3.16.4 Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: casscf, meci, cistep, opts, ci
- matched: cistep
- missing: casscf, meci, opts, ci
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:7b24ad66f47a4f77: cistep
- option:6c5326f156c50026: CIStep ICE
- block:9f6a9d7dc5557e60: %casscf
- pattern:3607c7f9a47558f9: %casscf / CI-specific settings / ci / end

Sources:
{
  "citations": [
    {
      "uid": "concept:db4956d643d590c1"
    },
    {
      "uid": "section:58e458229d8348e4"
    },
    {
      "uid": "block:9f6a9d7dc5557e60"
    },
    {
      "uid": "option:7b24ad66f47a4f77"
    },
    {
      "uid": "option:6c5326f156c50026"
    },
    {
      "uid": "pattern:3607c7f9a47558f9"
    },
    {
      "uid": "block:a91449b152f4f679"
    },
    {
      "uid": "pattern:5ec34a6c656cf3b1",
      "name": "%casscf ... end end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.16 Density Matrix Renormalization Group (DMRG) / 3.16.4 Keywords / ORCA_manual_6_1_0"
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
      "casscf",
      "meci",
      "cistep",
      "opts",
      "ci"
    ],
    "matched": [
      "cistep"
    ],
    "missing": [
      "casscf",
      "meci",
      "opts",
      "ci"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:7b24ad66f47a4f77",
      "name": "cistep",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.11 Example_ Large Active Spaces using ICE-CI / ORCA_manual_6_1_0",
      "matched_literals": [
        "cistep"
      ]
    },
    {
      "uid": "option:6c5326f156c50026",
      "name": "CIStep ICE",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.10 Large-scale approximate CASSCF_ ICE-SCF / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:3607c7f9a47558f9",
      "name": "%casscf / CI-specific settings / ci / end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114731_83ac9331/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114731_83ac9331/answer.md
Question: ORCA SurfCrossOpt conical intersection same multiplicity TDDFT: SurfCrossOpt, SurfCrossOptci, and %surfcross block options EndGradThresh, GradientDifference, NonAdiabaticCoupling for CI optimization
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA SurfCrossOpt conical intersection same multiplicity TDDFT: SurfCrossOpt, SurfCrossOptci, and %surfcross block options EndGradThresh, GradientDifference, NonAdiabaticCoupling for CI optimization

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: surfcrossoptci, surfcross, endgradthresh. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOpt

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

## [SyntaxPattern] CI-BLOCK STRUCTURE @ 3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.4 A Tutorial Type Example of a MR Calculation / ORCA_manual_6_1_0
CI-BLOCK STRUCTURE

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- option:3750ad3a142338ee
- block:7c287728bad99d4d
- command:95f0b9202b25eec4
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- pattern:9a97ca1c4983aa9b
- pattern:3607c7f9a47558f9: %casscf / CI-specific settings / ci / end | SyntaxPattern | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0
- param:708e4fe0e915fe79: CAS(2,2) | SyntaxParameter | 3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.9 Energy Differences - Spin Flipping / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: surfcrossopt, tddft, surfcrossoptci, surfcross, endgradthresh
- matched: tddft, surfcrossopt
- missing: surfcrossoptci, surfcross, endgradthresh
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- option:3750ad3a142338ee: SurfCrossOpt
- pattern:9a97ca1c4983aa9b: CI-BLOCK STRUCTURE
- pattern:3607c7f9a47558f9: %casscf / CI-specific settings / ci / end

Sources:
{
  "citations": [
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "pattern:9a97ca1c4983aa9b"
    },
    {
      "uid": "pattern:3607c7f9a47558f9",
      "name": "%casscf / CI-specific settings / ci / end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:708e4fe0e915fe79",
      "name": "CAS(2,2)",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.9 Energy Differences - Spin Flipping / ORCA_manual_6_1_0"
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
      "surfcrossopt",
      "tddft",
      "surfcrossoptci",
      "surfcross",
      "endgradthresh"
    ],
    "matched": [
      "tddft",
      "surfcross
...CONTENT_TRUNCATED...
ndary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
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
      "uid": "pattern:9a97ca1c4983aa9b",
      "name": "CI-BLOCK STRUCTURE",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.4 A Tutorial Type Example of a MR Calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:3607c7f9a47558f9",
      "name": "%casscf / CI-specific settings / ci / end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114749_9c613d31/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114749_9c613d31/answer.md
Question: ORCA conical intersection section 4.9 keywords: Conspan, OptConical, STIR, minimal energy CI between S0 and S1 using R-IJC, what exact input block requests conical intersection search
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA conical intersection section 4.9 keywords: Conspan, OptConical, STIR, minimal energy CI between S0 and S1 using R-IJC, what exact input block requests conical intersection search

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: optconical, stir, s0. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CI module @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0
The CI module reads in the SCF wavefunction and optimizes the coefficient of the CI expansion.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxParameter] s1 @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
Variable s1 = "alpha"; ... if (s1=s2) ... if (s1="alpha") ...

## [SyntaxPattern] F2 dissociation MRACPF input @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
``` ... ! def2-SV def2-SVP/C MRACPF ... * xyz 0 1 ... F 0 0 {R} ... ```

## [SyntaxPattern] if (s1=s2) then ... EndIf @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
if (s1=s2) then ... EndIf

## [SyntaxPattern] if (s1="alpha") then ... EndIf @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
if (s1="alpha") then ... EndIf

## [SyntaxOption] R @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.2 Basic Usage / ORCA_manual_6_1_0
%paras R= 1.05,1.13,8

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- module:9a1ff87aec739789
- param:8ddf878039b70767
- pattern:7d53682b78d5ff19
- pattern:8869bb7b29e1f83d
- pattern:5a4f9e67fce0bd79
- option:4b43b0aee35624cd
- pattern:a016728b8183e81b: Davidson method workflow | SyntaxPattern | 5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.1 Theory / ORCA_manual_6_1_0
- pattern:67c9a16df9d294a4: Davidson method iteration pattern | SyntaxPattern | 5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.1 Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: optconical, stir, ci, s0, s1
- matched: s1, ci
- missing: optconical, stir, s0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:8ddf878039b70767: s1
- module:9a1ff87aec739789: CI module
- option:4b43b0aee35624cd: R
- pattern:a016728b8183e81b: Davidson method workflow

Sources:
{
  "citations": [
    {
      "uid": "module:9a1ff87aec739789"
    },
    {
      "uid": "param:8ddf878039b70767"
    },
    {
      "uid": "pattern:7d53682b78d5ff19"
    },
    {
      "uid": "pattern:8869bb7b29e1f83d"
    },
    {
      "uid": "pattern:5a4f9e67fce0bd79"
    },
    {
      "uid": "option:4b43b0aee35624cd"
    },
    {
      "uid": "pattern:a016728b8183e81b",
      "name": "Davidson method workflow",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.1 Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:67c9a16df9d294a4",
      "name": "Davidson method iteration pattern",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.1 Theory / ORCA_manual_6_1_0"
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
      "optconical",
      "stir",
      "ci",
      "s0",
      "s1"
    ],
    "matched": [
      "s1",
      "ci"
    ],
    "missing": [
      "optconical",
      "stir",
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
      "uid": "module:9a1ff87aec739789",
      "name": "CI module",
      "kind": "Module",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0",
      "matched_literals": [
        "ci"
      ]
    },
    {
      "uid": "option:4b43b0aee35624cd",
      "name": "R",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.2 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:a016728b8183e81b",
      "name": "Davidson method workflow",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.1 Theory / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114751_b4ce2204/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114751_b4ce2204/answer.md
Question: ORCA CI minima between excited states section 4.9.4 SF spin flip: full input example to find S0 S1 conical intersection from T1 high spin reference using SF-TD-DFT, the %tddft and optimization block
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA CI minima between excited states section 4.9.4 SF spin flip: full input example to find S0 S1 conical intersection from T1 high spin reference using SF-TD-DFT, the %tddft and optimization block

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ci, s0, s1, t1. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Use SF-TD-DFT for ground state-excited state CI @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0
Instead, it is advised to use SF-TD-DFT for this purpose, e.g. use the T1 state as the reference state, and calculate both the S0 and S1 states as excited states.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
- [SyntaxOption] JROOT: JROOT 1
- [SyntaxOption] IROOTMULT: IROOTMULT TRIPLET would search in the triplet PES
- [SyntaxPattern] TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187: TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA
...CONTENT_TRUNCATED...
mization, T1 optimization, and SOC at T1 geometry.

## [UseCase] Acetophenone S1-to-T1 ISC rate calculation @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0
As an illustration, consider the S1 to T1 ISC rate of acetophenone. First, we optimize the S0 geometry... Then, we calculate the S1-T1 SOCMEs at the T1 geometry...

## [WorkflowStep] Compute SOCMEs at the final-state geometry @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0
Then, we calculate the S1-T1 SOCMEs at the T1 geometry (note that, as usual, final state geometries should be used for ESD calculations; this may differ from some programs other than ORCA).

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- recommendation:b2c8091661053060
- section:df12d23db0203c04
- option:60d31eb37595dd44
- usecase:2963c9c163be4d6f
- usecase:048c2e97d8457e6f
- workflow:89e906c514bc5617
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
- command:c8d31b84b2a59a67: ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1) | SyntaxCommand | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ci, sf, s0, s1, t1
- matched: sf
- missing: ci, s0, s1, t1
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:60d31eb37595dd44: SF
- block:7c287728bad99d4d: %TDDFT
- command:c8d31b84b2a59a67: ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)
- usecase:97af6538740ccf93: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

Sources:
{
  "citations": [
    {
      "uid": "recommendation:b2c8091661053060"
    },
    {
      "uid": "section:df12d23db0203c04"
    },
    {
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "usecase:2963c9c163be4d6f"
    },
    {
      "uid": "usecase:048c2e97d8457e6f"
    },
    {
      "uid": "workflow:89e906c514bc5617"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:c8d31b84b2a59a67",
      "name": "! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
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
      "ci",
      "sf",
      "s0",
      "s1",
      "t1"
    ],
    "matched": [
      "sf"
    ],
    "missing": [
      "ci",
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
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:c8d31b84b2a59a67",
      "name": "! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:97af6538740ccf93",
      "name": "SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114907_38dcdba5/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114907_38dcdba5/answer.md
Question: ORCA section 4.9 Conical Intersections: the %casscf or %mrci block that requests CI optimization, keywords like Conspan Optimizer, StateA StateB, and how to select which two states cross
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA section 4.9 Conical Intersections: the %casscf or %mrci block that requests CI optimization, keywords like Conspan Optimizer, StateA StateB, and how to select which two states cross

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

Exact canonical literal coverage: partial; missing: ci, statea, stateb. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Scan a potential energy surface for a multireference system: A rigid scan along the twisting coordinate of C2H4... We first generate a "reference" PES with the MRACPF method... Note that we scan from outward to inward.
- [SyntaxBlock] %mrci: %mrci tsel 1e-10 tpre 1e-10 end
- [SyntaxParameter] mult 1: %casscf nel 2 norb 2 mult 1 nroots 1 TrafoStep RI end

## [SyntaxBlock] %casscf @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
%casscf nel 2 norb 2 mult 1 nroots 1 TrafoStep RI end

## [SyntaxBlock] %mrci @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
%mrci tsel 1e-10 tpre 1e-10 end

## [TemplateVariable] CASSCF @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.1 Know Your Methods / ORCA_manual_6_1_0
an uneducated use of CASSCF or MRCI/MRPT method likely yields numbers that are nonsensical

## [SyntaxPattern] QDPT with CASSCF/NEVPT2/MRCI/LFT... diagonal energies @ 5 Spectroscopy and Properties / 5.31 Magnetic Properties Through Quasi Degenerate Perturbation Theory / 5.31.4 Organization of QDPT Magnetic Properties Computation / ORCA_manual_6_1_0
```----------------------------------
QDPT WITH CASSCF/NEVPT2/MRCI/LFT... DIAGONAL ENERGIES
----------------------------------
*************************************
COMPUTING QDPT HAMILTONIAN
*************************************```

## [SyntaxPattern] %mrci ... end end @ 5 Spectroscopy and Properties / 5.32 Magnetic Relaxation / 5.32.3 Running Orca__Magrelax calculations in various modules / ORCA_manual_6_1_0
%mrci
newblock 6 *
nroots 21
refs cas(9,7) end
excitations cis
end
soc
dosoc true
domagrelax true
projectHSOC true
projectedstates 16
end
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:db4956d643d590c1
- section:8cb54bb04da1c2c1
- block:9f6a9d7dc5557e60
- block:3f2c2033f26213ae
- templatevar:a24fd0ef309f901f
- pattern:a88340f9f32898a2
- pattern:605867f5638183be
- pattern:00f7b031ba52452d: Computing QDPT Hamiltonian | SyntaxPattern | 5 Spectroscopy and Properties / 5.31 Magnetic Properties Through Quasi Degenerate Perturbation Theory / 5.31.4 Organization of QDPT Magnetic Properties Computation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: casscf, mrci, ci, statea, stateb
- matched: mrci, casscf
- missing: ci, statea, stateb
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:3f2c2033f26213ae: %mrci
- templatevar:a24fd0ef309f901f: CASSCF
- pattern:a88340f9f32898a2: QDPT with CASSCF/NEVPT2/MRCI/LFT... diagonal energies
- block:9f6a9d7dc5557e60: %casscf

Sources:
{
  "citations": [
    {
      "uid": "concept:db4956d643d590c1"
    },
    {
      "uid": "section:8cb54bb04da1c2c1"
    },
    {
      "uid": "block:9f6a9d7dc5557e60"
    },
    {
      "uid": "block:3f2c2033f26213ae"
    },
    {
      "uid": "templatevar:a24fd0ef309f901f"
    },
    {
      "uid": "pattern:a88340f9f32898a2"
    },
    {
      "uid": "pattern:605867f5638183be"
    },
    {
      "uid": "pattern:00f7b031ba52452d",
      "name": "Computing QDPT Hamiltonian",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.31 Magnetic Properties Through Quasi Degenerate Perturbation Theory / 5.31.4 Organization of QDPT Magnetic Properties Computation / ORCA_manual_6_1_0"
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
      "casscf",
...CONTENT_TRUNCATED...
g": [
      "ci",
      "statea",
      "stateb"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:3f2c2033f26213ae",
      "name": "%mrci",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0",
      "matched_literals": [
        "mrci"
      ]
    },
    {
      "uid": "templatevar:a24fd0ef309f901f",
      "name": "CASSCF",
      "kind": "TemplateVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.1 Know Your Methods / ORCA_manual_6_1_0",
      "matched_literals": [
        "casscf"
      ]
    },
    {
      "uid": "pattern:a88340f9f32898a2",
      "name": "QDPT with CASSCF/NEVPT2/MRCI/LFT... diagonal energies",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.31 Magnetic Properties Through Quasi Degenerate Perturbation Theory / 5.31.4 Organization of QDPT Magnetic Properties Computation / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114909_3de8b6ac/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114909_3de8b6ac/answer.md
Question: ORCA conical intersection CIOPT minimum energy conical intersection MECI keyword ListStates Conspan OptS SteepestDescent branching plane update gradient difference
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA conical intersection CIOPT minimum energy conical intersection MECI keyword ListStates Conspan OptS SteepestDescent branching plane update gradient difference

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: missing; missing: ciopt, meci, liststates, opts, steepestdescent. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxPattern] CreateBSSE call syntax @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
**Syntax:**
*myGeom.CreateBSSE(filename=myFilename);*

## [SyntaxPattern] BohrToAngs call syntax @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
**Syntax:**
*myGeom.BohrToAngs();*

## [SyntaxPattern] Moessbauer quadrupole splitting parameter (proper coordinate system) @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0
Moessbauer quadrupole splitting parameter (proper coordinate system)

## [SyntaxOption] myFilename @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.9 BSSE Optimization / ORCA_manual_6_1_0
Write2File(orcaInput, " myFilename = \"%s\"\;\n", myFilename);

## [SyntaxOption] Filename @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.4 Input Format / ORCA_manual_6_1_0
Dump Position Stride 1 Filename "trajectory.xyz"

## [SyntaxPattern] duplicated block keyword latter value used @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0
If a keyword is duplicated, the latter value is used.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- pattern:901c6f9c671f845b
- pattern:ffb85c7418289953
- pattern:ae271edfca55923c
- option:285aa69fd1f6a194
- option:435ed7e9f07f740a
- pattern:e0e8e79b2285d676
- problem:8d47a0a4df46a906: No solution is presently implemented for this problem. | Problem | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
- solution:830fcc3e7381394e: The program keeps cycling between variational solution of the CI problem, generation of new c... | Solution | 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.3 A Simple Example Calculation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: missing
- reason: no_requested_literal_has_an_exact_canonical_match
- requested: ciopt, meci, liststates, opts, steepestdescent
- matched: none
- missing: ciopt, meci, liststates, opts, steepestdescent
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- pattern:901c6f9c671f845b: CreateBSSE call syntax
- problem:8d47a0a4df46a906: No solution is presently implemented for this problem.
- solution:830fcc3e7381394e: The program keeps cycling between variational solution of the CI problem, generation of new c...
- problem:830fcc3e7381394e: The program keeps cycling between variational solution of the CI problem, generation of new c...

Sources:
{
  "citations": [
    {
      "uid": "pattern:901c6f9c671f845b"
    },
    {
      "uid": "pattern:ffb85c7418289953"
    },
    {
      "uid": "pattern:ae271edfca55923c"
    },
    {
      "uid": "option:285aa69fd1f6a194"
    },
    {
      "uid": "option:435ed7e9f07f740a"
    },
    {
      "uid": "pattern:e0e8e79b2285d676"
    },
    {
      "uid": "problem:8d47a0a4df46a906",
      "name": "No solution is presently implemented for this problem.",
      "kind": "Problem",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
    },
    {
      "uid": "solution:830fcc3e7381394e",
      "name": "The program keeps cycling between variational solution of the CI problem, generation of new c...",
      "kind": "Solution",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.3 A Simple Example Calculation / ORCA_manual_6_1_0"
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
    "status": "missing",
    "reason": "no_requested_literal_has_an_exact_canonical_match",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "ciopt",
      "meci",
      "liststates",
      "opts",
      "steepestdescent"
    ],
    "matched": [],
    "missing": [
...CONTENT_TRUNCATED...
"opts",
      "steepestdescent"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "pattern:901c6f9c671f845b",
      "name": "CreateBSSE call syntax",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "problem:8d47a0a4df46a906",
      "name": "No solution is presently implemented for this problem.",
      "kind": "Problem",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
    },
    {
      "uid": "solution:830fcc3e7381394e",
      "name": "The program keeps cycling between variational solution of the CI problem, generation of new c...",
      "kind": "Solution",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.3 A Simple Example Calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "problem:830fcc3e7381394e",
      "name": "The program keeps cycling between variational solution of the CI problem, generation of new c...",
      "kind": "Problem",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.3 A Simple Example Calculation / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114939_e0864e88/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_ethylene_20260910_194611_aff28179/artifacts/evidence/kg_queries/20260910_114939_e0864e88/answer.md
Question: Does ORCA SurfCrossOpt MECP optimization support TDDFT or SF-TDA excited states in addition to SCF spin states? Can %mecp be combined with %tddft sf true to optimize S0 T1 crossing?
Answer excerpt:
# ORCA manual KG answer

## Question

Does ORCA SurfCrossOpt MECP optimization support TDDFT or SF-TDA excited states in addition to SCF spin states? Can %mecp be combined with %tddft sf true to optimize S0 T1 crossing?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: tddft, scf. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SF-TDA @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
The collinear spin-flip version of CIS/TDA (always starting from an open-shell reference!) can be invoked in a similar manner, using: %tddft Nroots 5 sf true end

## [Conceptual context] Unrestricted reference wavefunction @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
The module works with either closed-shell (RHF or RKS) or unrestricted (UHF or UKS) reference wavefunctions.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Optimize the open-shell singlet state of benzyne: First, we optimize the open-shell singlet by using SF, and the input that follows. Here we use now DFT, in particular the BHANDHLYP functional... By default, the IROOT to be optimized is 1, which in this case corresponds to the SF ground state.
- [SyntaxCommand] !DEF2-TZVPD OPT: !DEF2-TZVPD OPT
- [Template
...CONTENT_TRUNCATED...
: E= 0.106201 au 2.890 eV 23308.4 cm**-1 <S**2> = 1.029543␣
,→Mult 3
- [SyntaxPattern] STATE 3: E= 0.108154 au 2.943 eV 23737.1 cm**-1 <S**2> = 1.030736 Mult 3: STATE 3: E= 

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [Concept] mecp block @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
%mecp
Mult 4
end

## [SyntaxCommand] ! B3LYP TZVP Opt SurfCrossOpt SlowConv @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP TZVP Opt SurfCrossOpt SlowConv\n%mecp\nMult 4\nend\n* xyz +1 6\nFe 0.000000 0.000000 0.000000\nO 0.000000 0.000000 1.670000\n*\n```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:297dba9348e69c0d
- concept:92ef96f5920022ce
- section:5fe8d7c0f3d0e514
- option:3750ad3a142338ee
- concept:572c4c7d3bb900f2
- command:04fc0fba81d0ab3a
- pattern:717e9c2ff8b196c1: SF-TDA EXCITED STATES | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
- command:95f0b9202b25eec4: ! SurfCrossOpt | SyntaxCommand | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: surfcrossopt, mecp, tddft, sftda, scf
- matched: sftda, surfcrossopt, mecp
- missing: tddft, scf
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- concept:297dba9348e69c0d: SF-TDA
- concept:572c4c7d3bb900f2: mecp block
- pattern:717e9c2ff8b196c1: SF-TDA EXCITED STATES

Sources:
{
  "citations": [
    {
      "uid": "concept:297dba9348e69c0d"
    },
    {
      "uid": "concept:92ef96f5920022ce"
    },
    {
      "uid": "section:5fe8d7c0f3d0e514"
    },
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "concept:572c4c7d3bb900f2"
    },
    {
      "uid": "command:04fc0fba81d0ab3a"
    },
    {
      "uid": "pattern:717e9c2ff8b196c1",
      "name": "SF-TDA EXCITED STATES",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:95f0b9202b25eec4",
      "name": "! SurfCrossOpt",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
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
      "surfcrossopt",
      "mecp",
      "tddft",
      "sftda",
      "scf"
    ],
    "matched": [
      "sftda",
      "surfcrossopt",
      "mecp"
    ],
    "missing": [
      "tddft",
      "scf"
    ],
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
      "uid": "concept:297dba9348e69c0d",
      "name": "SF-TDA",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0",
      "matched_literals": [
        "sftda"
      ]
    },
    {
      "uid": "concept:572c4c7d3bb900f2",
      "name": "mecp block",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "mecp"
      ]
    },
    {
      "uid": "pattern:717e9c2ff8b196c1",
      "name": "SF-TDA EXCITED STATES",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    }
  ]
}

