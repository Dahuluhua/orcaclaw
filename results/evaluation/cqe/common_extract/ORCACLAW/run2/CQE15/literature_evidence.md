## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135548_7ffab5cd/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135548_7ffab5cd/answer.md
Question: How to locate a minimum-energy crossing point (MECP) between two states and a conical intersection (CI) using ORCA SurfCrossOpt, and how does spin-flip TDDFT (SF-TDDFT) work for biradical twisted ethylene?
Answer excerpt:
# ORCA manual KG answer

## Question

How to locate a minimum-energy crossing point (MECP) between two states and a conical intersection (CI) using ORCA SurfCrossOpt, and how does spin-flip TDDFT (SF-TDDFT) work for biradical twisted ethylene?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ci, sftddft. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Change TD-DFT or CIS grids: “The grids used in CIS or TD-DFT can be changed in their respective block”
- [SyntaxBlock] %FREQ: %FREQ
- [SyntaxOption] HessGridX: HessGridX = 2,2,2,2
- [SyntaxOption] Z_IntAccXC: Z_IntAccXC 3.467
- [SyntaxOption] IntAccXC: IntAccXC 3.467
- [SyntaxOption] COSX grids: COSX grids
- [SyntaxOption] XC grids: XC grids
- [SyntaxBlock] %TDDFT: %TDDFT # or %CIS, they are equivalent

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxPattern] %CIS/TDDFT option @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0
When using the %CIS/TDDFT option, you can control the SROOT and TROOT flags ... and the TROOTSSL flag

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

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:89310437b72fe769
- option:3750ad3a142338ee
- block:7c287728bad99d4d
- pattern:089529e688422748
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- pattern:5851c5b6196e40bb: SF true | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
- block:444d0080aafefd44: %METHOD | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mecp, ci, surfcrossopt, tddft, sftddft
- matched: tddft, surfcrossopt, mecp
- missing: ci, sftddft
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- option:3750ad3a142338ee: SurfCrossOpt
- section:89310437b72fe769: Same-section syntax evidence
- pattern:089529e688422748: %CIS/TDDFT option

Sources:
{
  "citations": [
    {
      "uid": "section:89310437b72fe769"
    },
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "pattern:089529e688422748"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "pattern:5851c5b6196e40bb",
      "name": "SF true",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:444d0080aafefd44",
      "name": "%METHOD",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0"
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
      "mecp",
      "ci",
      "surfcrossopt",
      "tddft",
      "sftddft"
    ],
    "matched": [
      "tddft",
      "surfcrossopt",
      "mecp"
    ],
    "missing": [
      "ci",
      "sftddft"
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
      "uid": "section:89310437b72fe769",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:089529e688422748",
      "name": "%CIS/TDDFT option",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135558_6c333473/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135558_6c333473/answer.md
Question: What is the full %geom SurfCrossOpt MECP input structure with the two states to optimize between (e.g. SurfCrossOpt with state numbers), and what is the spin-flip TDDFT SF keyword syntax in ORCA?
Answer excerpt:
# ORCA manual KG answer

## Question

What is the full %geom SurfCrossOpt MECP input structure with the two states to optimize between (e.g. SurfCrossOpt with state numbers), and what is the spin-flip TDDFT SF keyword syntax in ORCA?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] MECP @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
MECP

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] casscf_weights[0] = 0.5,0.2,0.2,0.2 @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
casscf_weights[0] = 0.5,0.2,0.2,0.2 # singlet weights

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

## [SyntaxCommand] ! B3LYP TZVP Opt SurfCrossOpt SlowConv @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP TZVP Opt SurfCrossOpt SlowConv\n%mecp\nMult 4\nend\n* xyz +1 6\nFe 0.000000 0.000000 0.000000\nO 0.000000 0.000000 1.670000\n*\n```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:7e453de9e6b4d28d
- pattern:b2c430b259c5bddf
- block:8b756fe2db814cfd
- option:3750ad3a142338ee
- option:60d31eb37595dd44
- command:04fc0fba81d0ab3a
- command:95f0b9202b25eec4: ! SurfCrossOpt | SyntaxCommand | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- pattern:5851c5b6196e40bb: SF true | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, surfcrossopt, mecp, tddft, sf
- matched: surfcrossopt, sf, geom, mecp, tddft
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- option:60d31eb37595dd44: SF
- block:8b756fe2db814cfd: %geom
- environmentvariable:7e453de9e6b4d28d: MECP

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:7e453de9e6b4d28d"
    },
    {
      "uid": "pattern:b2c430b259c5bddf"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "command:04fc0fba81d0ab3a"
    },
    {
      "uid": "command:95f0b9202b25eec4",
      "name": "! SurfCrossOpt",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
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
      "geom",
      "surfcrossopt",
      "mecp",
      "tddft",
      "sf"
    ],
    "matched": [
      "surfcrossopt",
      "sf",
      "geom",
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
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "sf"
      ]
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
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
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135600_ad3cf9d2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135600_ad3cf9d2/answer.md
Question: SF-TDDFT spin-flip keyword, SF keyword, SFTDA, for biradical open shell singlet triplet energies
Answer excerpt:
# ORCA manual KG answer

## Question

SF-TDDFT spin-flip keyword, SF keyword, SFTDA, for biradical open shell singlet triplet energies

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: spinflip. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SF-TDA @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
The collinear spin-flip version of CIS/TDA (always starting from an open-shell reference!) can be invoked in a similar manner, using: %tddft Nroots 5 sf true end

## [Conceptual context] Enable spin-flip CIS/TDA @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
The collinear spin-flip version of CIS/TDA ... can be invoked in a similar manner, using: %tddft Nroots 5 sf true end

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute vertical singlet-triplet splitting with SF-CIS: One simple example is the calculation of the vertical singlet-triplet splitting of the methylene radical within CIS, using the following input with symmetry included
- [SyntaxCommand] !DEF2-TZVPD OPT: !DEF2-TZVPD OPT
- [TemplateVariable] functional_hyb_gga_xc_bhandhlyp: Functional hyb_gga_xc_bhandhlyp
- [SyntaxPattern] STATE 3: E= 0.106201 au 2.890 eV 23308.4 cm**-1 <S**2> = 1.029543 Mul
...CONTENT_TRUNCATED...
cm**-1 <S**2> = 0.023478 Mult 1: STATE 1: E= 0.024173 au 0.658 eV 5305.3 cm**-1 <S**2> = 0.023478␣
,→Mult 1
- [SyntaxPattern] STATE 1: E= 0.028669 au 0.780 eV 6292.1 cm**-1 <S**2> = 0.022484 Mult 1: STATE 1: E= 0.028669 au 0.780 eV 6292.1 cm**-1 <S**2> = 0.022484␣
,→Mult 1
- [Syntax

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

## [SyntaxPattern] SF true @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF true

## [SyntaxOption] TRUE @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0
set USEJ TRUE

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:297dba9348e69c0d
- workflow:dae3a71fb611d166
- section:5fe8d7c0f3d0e514
- option:60d31eb37595dd44
- pattern:5851c5b6196e40bb
- option:b326b5062b2f0e69
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
- concept:92ef96f5920022ce: Unrestricted reference wavefunction | Concept | 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: sftddft, sf, sftda, spinflip
- matched: sftddft, sftda, sf
- missing: spinflip
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:60d31eb37595dd44: SF
- concept:297dba9348e69c0d: SF-TDA
- pattern:5851c5b6196e40bb: SF true
- block:7c287728bad99d4d: %TDDFT

Sources:
{
  "citations": [
    {
      "uid": "concept:297dba9348e69c0d"
    },
    {
      "uid": "workflow:dae3a71fb611d166"
    },
    {
      "uid": "section:5fe8d7c0f3d0e514"
    },
    {
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "pattern:5851c5b6196e40bb"
    },
    {
      "uid": "option:b326b5062b2f0e69"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:92ef96f5920022ce",
      "name": "Unrestricted reference wavefunction",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0"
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
      "sftddft",
      "sf",
      "sftda",
      "spinflip"
    ],
    "matched": [
      "sftddft",
      "sftda",
      "sf"
    ],
    "missing": [
      "spinflip"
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
      "uid": "pattern:5851c5b6196e40bb",
      "name": "SF true",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135616_906bf46f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135616_906bf46f/answer.md
Question: Conical intersection optimization keyword CIopt, SurfCross, and how to specify the two states for the crossing optimization including SpinMultiplicity and state numbers
Answer excerpt:
# ORCA manual KG answer

## Question

Conical intersection optimization keyword CIopt, SurfCross, and how to specify the two states for the crossing optimization including SpinMultiplicity and state numbers

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: missing; missing: ciopt, surfcross, spinmultiplicity, optimization. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.12 Geometry Optimization Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Configure an ORCA geometry optimization: Tables 4.1-4.3 list simple input keywords, %method block options, and %geom block options for geometry optimization.
- [SyntaxOption] cartfallback: TABLE[Keyword | Option / Value | Description] :: cartfallback | true | Use Cartesian step if internal coordinate step fails.
- [SyntaxOption] modify_internal: TABLE[Keyword | Option / Value | Description] :: modify_internal | {B 10 0 A} | Add bond between atoms 0 and 10.
- [SyntaxOption] coordsys: TABLE[Keyword | Option / Value | Description] :: coordsys | redundant | Use redundant internal coordinates.
- [SyntaxOption] cartesian: TABLE[Keyword | Option / Value | Description] :: cartesian | Use Cartesian coordinates.
- [SyntaxCommand] VeryTightOpt: TABLE[Keyword | Description] :: ... VeryTightOpt | Optimization with very tight convergence tolerance
- [TemplateVariable] 10: modify_internal | {B 10 0 A} | Add bond between atoms 0 and 10.
- [SyntaxCommand] LooseOpt: TABLE[Keyword | Description] :: ... LooseOpt | Optimization with looser c

## [SyntaxOption] opt_method @ 4 Structure and Reactivity / 4.6 Nudged Elastic B
...CONTENT_TRUNCATED...
Opt | Optimization with looser convergence tolerance

## [SyntaxCommand] VeryTightOpt @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.12 Geometry Optimization Keywords / ORCA_manual_6_1_0
TABLE[Keyword | Description] :: ... VeryTightOpt | Optimization with very tight convergence tolerance

## [SyntaxCommand] !ExtOpt @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.10 Optimizing with External Methods / ORCA_manual_6_1_0
The external optimization infrastructure can be accessed via the ORCA simple input keyword !ExtOpt which can be combined with other common keywords like !Opt or !GOAT.

## [SyntaxParameter] FIRE @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
# VPO # FIRE # BFGS # O...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:173cc45abb99247a
- option:322e38129ce62c52
- command:a2f0bf5f3715d7b1
- command:5eddbcfd0fb9de68
- command:bd269afef62dce8b
- param:015f28b9df1bdd36
- environmentvariable:fa4b218f1258e60a: BFGS | EnvironmentVariable | 2 Essential Calculation Elements / 2.6 Self-Consistent-Field (SCF) / 2.6.6 Approximate Second Order SCF (SOSCF) / ORCA_manual_6_1_0
- block:8b756fe2db814cfd: %geom | SyntaxBlock | 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: missing
- reason: no_requested_literal_has_an_exact_canonical_match
- requested: ciopt, surfcross, spinmultiplicity, optimization
- matched: none
- missing: ciopt, surfcross, spinmultiplicity, optimization
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:322e38129ce62c52: opt_method
- command:a2f0bf5f3715d7b1: LooseOpt
- section:173cc45abb99247a: Same-section syntax evidence
- command:5eddbcfd0fb9de68: VeryTightOpt

Sources:
{
  "citations": [
    {
      "uid": "section:173cc45abb99247a"
    },
    {
      "uid": "option:322e38129ce62c52"
    },
    {
      "uid": "command:a2f0bf5f3715d7b1"
    },
    {
      "uid": "command:5eddbcfd0fb9de68"
    },
    {
      "uid": "command:bd269afef62dce8b"
    },
    {
      "uid": "param:015f28b9df1bdd36"
    },
    {
      "uid": "environmentvariable:fa4b218f1258e60a",
      "name": "BFGS",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.6 Self-Consistent-Field (SCF) / 2.6.6 Approximate Second Order SCF (SOSCF) / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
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
    "status": "missing",
    "reason": "no_requested_literal_has_an_exact_canonical_match",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "ciopt",
      "surfcross",
      "spinmultiplicity",
      "optimization"
    ],
    "matched": [],
    "missing": [
      "ciopt",
      "surfcross",
      "spinmultiplicity",
      "optimization"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:322e38129ce62c52",
      "name": "opt_method",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.2 Optimization and convergence of the NEB method / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:a2f0bf5f3715d7b1",
      "name": "LooseOpt",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.12 Geometry Optimization Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:173cc45abb99247a",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.12 Geometry Optimization Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:5eddbcfd0fb9de68",
      "name": "VeryTightOpt",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.12 Geometry Optimization Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135618_59f37651/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135618_59f37651/answer.md
Question: minimum energy crossing point MECP between singlet and triplet states of different spin multiplicity, %mecp block, how to optimize crossing between spin states
Answer excerpt:
# ORCA manual KG answer

## Question

minimum energy crossing point MECP between singlet and triplet states of different spin multiplicity, %mecp block, how to optimize crossing between spin states

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## %mecp: [UseCase] Find a minimum energy crossing point between two spin states @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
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
- block:42e6be89727f5093: %mecp | SyntaxBlock | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- pattern:b2c430b259c5bddf: casscf_weights[0] = 0.5,0.2,0.2,0.2 | SyntaxPattern | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- environmentvariable:7e453de9e6b4d28d: MECP | EnvironmentVariable | 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
- concept:b5c54edf9973d8bd: MECP optimization | Concept | 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
- concept:9a2a0deb187f1ac3: MECP effective Hessian calculation | Concept | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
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
- block:42e6be89727f5093: %mecp
- environmentvariable:7e453de9e6b4d28d: MECP

### Related alternatives

- usecase:4358891fc92911d4: Find a minimum energy crossing point between two spin states
- pattern:b2c430b259c5bddf: casscf_weights[0] = 0.5,0.2,0.2,0.2
- concept:b5c54edf9973d8bd: MECP optimization
- concept:9a2a0deb187f1ac3: MECP effective Hessian calculation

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
...CONTENT_TRUNCATED...
ce": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "mecp"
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
      "uid": "pattern:b2c430b259c5bddf",
      "name": "casscf_weights[0] = 0.5,0.2,0.2,0.2",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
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
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135628_070d960d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135628_070d960d/answer.md
Question: SurfCrossOpt state specification how does ORCA specify which two states to optimize the crossing between, SurfCrossOpt with state A state B, for conical intersection between two singlet states
Answer excerpt:
# ORCA manual KG answer

## Question

SurfCrossOpt state specification how does ORCA specify which two states to optimize the crossing between, SurfCrossOpt with state A state B, for conical intersection between two singlet states

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOpt

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Find a minimum energy crossing point between two spin states: The MECP optimization allows the user to optimize to structures where two different potential energy surfaces (PES1 and PES2) cross each other... For systems with more than two atoms a scan is not sufficient any more and you have to use the MECP optimization.
- [SyntaxCommand] ! B3LYP SV SurfCrossOpt SurfCrossNumFreq: ```\n! B3LYP SV SurfCrossOpt SurfCrossNumFreq\n%mecp\nMult 1\nend\n*xyz 1 3\nC 0.000000 0.000000 0.000000\nH 0.000000 0.000000 1.300000\nH 1.026719 0.000000 -0.363000\nO -0.879955 0.000000 -1.088889\nH -0.119662 -0.866667 0.961546\n*\n```
- [TemplateVariable] TZVP: ! B3LYP TZVP Opt SurfCrossOpt SlowConv
- [Syn
...CONTENT_TRUNCATED...
cp\nMult 4\nend\n* xyz +1 6\nFe 0.000000 0.000000 0.000000\nO 0.000000 0.000000 1.670000\n*\n```

## [SyntaxCommand] ! B3LYP SV SurfCrossOpt SurfCrossNumFreq @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP SV SurfCrossOpt SurfCrossNumFreq\n%mecp\nMult 1\nend\n*xyz 1 3\nC 0.000000 0.000000 0.000000\nH 0.000000 0.000000 1.300000\nH 1.026719 0.000000 -0.363000\nO -0.879955 0.000000 -1.088889\nH -0.119662 -0.866667 0.961546\n*\n```

## [SyntaxBlock] %mecp @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
%mecp

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 7
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- option:3750ad3a142338ee
- command:95f0b9202b25eec4
- section:875760bc905650c6
- command:04fc0fba81d0ab3a
- command:1e6f81603f3bb3d5
- block:42e6be89727f5093
- option:7b3bf4345663e6ac: B3LYP | SyntaxOption | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0
- section:df12d23db0203c04: 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0 | Section | 4 Structure and Reactivity > 4.9 Conical Intersections > 4.9.4 CI Minima Between Excited States > ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: surfcrossopt
- matched: surfcrossopt
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- option:3750ad3a142338ee: SurfCrossOpt
- command:95f0b9202b25eec4: ! SurfCrossOpt

### Related alternatives

- command:04fc0fba81d0ab3a: ! B3LYP TZVP Opt SurfCrossOpt SlowConv
- section:875760bc905650c6: Same-section syntax evidence
- command:1e6f81603f3bb3d5: ! B3LYP SV SurfCrossOpt SurfCrossNumFreq
- block:42e6be89727f5093: %mecp

Sources:
{
  "citations": [
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "section:875760bc905650c6"
    },
    {
      "uid": "command:04fc0fba81d0ab3a"
    },
    {
      "uid": "command:1e6f81603f3bb3d5"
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
      "uid": "section:df12d23db0203c04",
      "name": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "4 Structure and Reactivity > 4.9 Conical Intersections > 4.9.4 CI Minima Between Excited States > ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 7,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 4
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "surfcrossopt"
    ],
    "matched": [
      "surfcrossopt"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to c
...CONTENT_TRUNCATED...
ture and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "surfcrossopt"
      ]
    },
    {
      "uid": "command:95f0b9202b25eec4",
      "name": "! SurfCrossOpt",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "surfcrossopt"
      ]
    }
  ],
  "related_evidence": [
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
    },
    {
      "uid": "block:42e6be89727f5093",
      "name": "%mecp",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135640_873e017c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135640_873e017c/answer.md
Question: mecp mult keyword means the spin multiplicity of both crossing states, how to optimize crossing between singlet and triplet states, use mult 1 or mult 3, spin crossing between different multiplicities
Answer excerpt:
# ORCA manual KG answer

## Question

mecp mult keyword means the spin multiplicity of both crossing states, how to optimize crossing between singlet and triplet states, use mult 1 or mult 3, spin crossing between different multiplicities

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## mult: [Concept] multiplicity of system @ 3 Model Chemistries / 3.24 Molecular Mechanics / 3.24.2 Molecular Mechanics Force Field in ORCA / ORCA_manual_6_1_0
<MULT> = multiplicity of system

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:fa31e9bdc76ee744
- concept:01a9483a6936e976: requested multiplicity | Concept | 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.11 Keywords / ORCA_manual_6_1_0
- param:4796ba267d1459e5: mult 1 | SyntaxParameter | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
- option:0f9f2d92c2583ef9: mult | SyntaxOption | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0
- templatevar:743c4249e7bf92b5: mult 3,1 | TemplateVariable | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.9 Example_ Breaking Chemical Bonds / ORCA_manual_6_1_0
- concept:707a1c0a7d01b5ef: MULT block | Concept | 3 Model Chemistries / 3.18 Complete Active Space Peturbation Theory (CASPT2 and CASPT2-K) / 3.18.2 Keywords / ORCA_manual_6_1_0
- section:46c4553e7da2fef7: Same-section syntax evidence | Section | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0
- example:c4f4f6b65aed8f66: AILFT output markers for successful orbital purification and phase correction | ExampleTemplate | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.16 1- and 2-shell Abinitio Ligand Field Theory (AILFT) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: mult
- matched: mult
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- concept:01a9483a6936e976: requested multiplicity

### Related alternatives

- concept:fa31e9bdc76ee744: multiplicity of system
- param:4796ba267d1459e5: mult 1
- option:0f9f2d92c2583ef9: mult
- templatevar:743c4249e7bf92b5: mult 3,1

Sources:
{
  "citations": [
    {
      "uid": "concept:fa31e9bdc76ee744"
    },
    {
      "uid": "concept:01a9483a6936e976",
      "name": "requested multiplicity",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.11 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:4796ba267d1459e5",
      "name": "mult 1",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:0f9f2d92c2583ef9",
      "name": "mult",
      "kind": "SyntaxOption",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:743c4249e7bf92b5",
      "name": "mult 3,1",
      "kind": "TemplateVariable",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.9 Example_ Breaking Chemical Bonds / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:707a1c0a7d01b5ef",
      "name": "MULT block",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.18 Complete Active Space Peturbation Theory (CASPT2 and CASPT2-K) / 3.18.2 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:46c4553e7da2fef7",
      "name": "Same-section synta
...CONTENT_TRUNCATED...
does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "concept:01a9483a6936e976",
      "name": "requested multiplicity",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.11 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "mult"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "concept:fa31e9bdc76ee744",
      "name": "multiplicity of system",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.24 Molecular Mechanics / 3.24.2 Molecular Mechanics Force Field in ORCA / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:4796ba267d1459e5",
      "name": "mult 1",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:0f9f2d92c2583ef9",
      "name": "mult",
      "kind": "SyntaxOption",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:743c4249e7bf92b5",
      "name": "mult 3,1",
      "kind": "TemplateVariable",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.9 Example_ Breaking Chemical Bonds / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135740_e359fd15/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135740_e359fd15/answer.md
Question: Conical intersections section 4.9 optimizer SurfCrossOpt between excited states, how to specify state A and state B for the CI optimization, and how eigenvector following or the CI gradient is defined
Answer excerpt:
# ORCA manual KG answer

## Question

Conical intersections section 4.9 optimizer SurfCrossOpt between excited states, how to specify state A and state B for the CI optimization, and how eigenvector following or the CI gradient is defined

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CI module @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0
The CI module reads in the SCF wavefunction and optimizes the coefficient of the CI expansion.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxCommand] ! NEB-CI @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB-CI # Climbing Image NEB calculation

## [SyntaxCommand] ! B3LYP TZVP Opt SurfCrossOpt SlowConv @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP TZVP Opt SurfCrossOpt SlowConv\n%mecp\nMult 4\nend\n* xyz +1 6\nFe 0.000000 0.000000 0.000000\nO 0.000000 0.000000 1.670000\n*\n```

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOpt

## [SyntaxBlock] %CONICAL @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
%CONICAL
METHOD GRADIENT_PROJECTION #or simply GP
END

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:9a1ff87aec739789
- option:3750ad3a142338ee
- command:8e377e5c7a7819aa
- command:04fc0fba81d0ab3a
- command:95f0b9202b25eec4
- block:39f96b6cf2ce015a
- option:ea9f6aca279138c5: method | SyntaxOption | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
- option:e80201a204f2fc9f: ETol | SyntaxOption | 3 Model Chemistries / 3.13 Arbitrary Order Coupled-Cluster (MRCC interface) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: surfcrossopt, ci
- matched: surfcrossopt, ci
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- module:9a1ff87aec739789: CI module
- block:39f96b6cf2ce015a: %CONICAL
- command:8e377e5c7a7819aa: ! NEB-CI

Sources:
{
  "citations": [
    {
      "uid": "module:9a1ff87aec739789"
    },
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "command:8e377e5c7a7819aa"
    },
    {
      "uid": "command:04fc0fba81d0ab3a"
    },
    {
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "block:39f96b6cf2ce015a"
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
      "surfcrossopt",
      "ci"
    ],
    "matched": [
      "surfcrossopt",
      "ci"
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
      "uid": "module:9a1ff87aec739789",
      "name": "CI module",
      "kind": "Module",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0",
      "matched_literals": [
        "ci"
      ]
    },
    {
      "uid": "block:39f96b6cf2ce015a",
      "name": "%CONICAL",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:8e377e5c7a7819aa",
      "name": "! NEB-CI",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135741_6a3dcc56/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135741_6a3dcc56/answer.md
Question: TDA keyword, deactivate pseudopotential approximation, TDA vs RPA, StokesTDA, for spin-flip TDA calculation of singlet and triplet states
Answer excerpt:
# ORCA manual KG answer

## Question

TDA keyword, deactivate pseudopotential approximation, TDA vs RPA, StokesTDA, for spin-flip TDA calculation of singlet and triplet states

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## TDA: [Concept] Tamm-Dancoff Approximation @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.3 Hartree-Fock Wavefunctions / ORCA_manual_6_1_0
... the CI singles (CIS) model (when effectively using the Tamm-Dancoff Approximation, TDA).

## RPA: [UseCase] TD-DFT, TDA, RPA, and spin-flip TD-DFT restart @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.13 Restarting TD-DFT Calculations / ORCA_manual_6_1_0
This is supposed to work for all combinations of TDA or RPA, singlets and triplets and also for spin-flip TD-DFT calculations.

No direct graph match was found for: StokesTDA

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:17d3b14f13220cff
- usecase:9147f6cdadcefb84
- environmentvariable:272513685d04d18b: TDA | EnvironmentVariable | 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
- environmentvariable:5c0334da46ba2875: RPA | EnvironmentVariable | 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
- command:9f80a24901be17db: RPAC | SyntaxCommand | 3 Model Chemistries / 3.9 Random Phase Approximation (RPA) / ORCA_manual_6_1_0
- option:272513685d04d18b: Tda | SyntaxOption | 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0
- templatevar:272513685d04d18b: Tda | TemplateVariable | 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0
- concept:afb8aa9b037ea78f: vertical excitation energies | Concept | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.5 Fully Internally Contracted MRCI (FIC-MRCI) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tda, rpa, stokestda
- matched: tda, rpa
- missing: stokestda
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:272513685d04d18b: TDA
- environmentvariable:5c0334da46ba2875: RPA
- concept:17d3b14f13220cff: Tamm-Dancoff Approximation
- usecase:9147f6cdadcefb84: TD-DFT, TDA, RPA, and spin-flip TD-DFT restart

Sources:
{
  "citations": [
    {
      "uid": "concept:17d3b14f13220cff"
    },
    {
      "uid": "usecase:9147f6cdadcefb84"
    },
    {
      "uid": "environmentvariable:272513685d04d18b",
      "name": "TDA",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:5c0334da46ba2875",
      "name": "RPA",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:9f80a24901be17db",
      "name": "RPAC",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.9 Random Phase Approximation (RPA) / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:272513685d04d18b",
      "name": "Tda",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:272513685d04d18b",
      "name": "Tda",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:afb8aa9b037ea78f",
      "name": "vertical excitation energies",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic
...CONTENT_TRUNCATED...
,
      "stokestda"
    ],
    "matched": [
      "tda",
      "rpa"
    ],
    "missing": [
      "stokestda"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "environmentvariable:5c0334da46ba2875",
      "name": "RPA",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "rpa"
      ]
    },
    {
      "uid": "concept:17d3b14f13220cff",
      "name": "Tamm-Dancoff Approximation",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.3 Hartree-Fock Wavefunctions / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:9147f6cdadcefb84",
      "name": "TD-DFT, TDA, RPA, and spin-flip TD-DFT restart",
      "kind": "UseCase",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.13 Restarting TD-DFT Calculations / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135755_d9fc2d3d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_135755_d9fc2d3d/answer.md
Question: %CONICAL block conical intersection optimization keywords, index definition for which states, projection method, SurfCrossOpt with conical
Answer excerpt:
# ORCA manual KG answer

## Question

%CONICAL block conical intersection optimization keywords, index definition for which states, projection method, SurfCrossOpt with conical

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: optimization. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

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

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxCommand] ! B3LYP TZVP Opt SurfCrossOpt SlowConv @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP TZVP Opt SurfCrossOpt SlowConv\n%mecp\nMult 4\nend\n* xyz +1 6\nFe 0.000000 0.000000 0.000000\nO 0.000000 0.000000 1.670000\n*\n```

## [SyntaxPattern] simple-input method frequency optimization line @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.7 Iterative optimization / ORCA_manual_6_1_0
! &{method} freq Opt

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:ef375dc0871cb5f6
- pattern:5a622a0a5993f605
- block:39f96b6cf2ce015a
- option:3750ad3a142338ee
- command:04fc0fba81d0ab3a
- pattern:cffdb8a6eed2f023
- option:ea9f6aca279138c5: method | SyntaxOption | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
- option:e80201a204f2fc9f: ETol | SyntaxOption | 3 Model Chemistries / 3.13 Arbitrary Order Coupled-Cluster (MRCC interface) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: conical, surfcrossopt, optimization
- matched: surfcrossopt, conical
- missing: optimization
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- concept:ef375dc0871cb5f6: conical
- block:39f96b6cf2ce015a: %CONICAL
- pattern:cffdb8a6eed2f023: simple-input method frequency optimization line

Sources:
{
  "citations": [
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
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "command:04fc0fba81d0ab3a"
    },
    {
      "uid": "pattern:cffdb8a6eed2f023"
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
      "conical",
      "surfcrossopt",
      "optimization"
    ],
    "matched": [
      "surfcrossopt",
      "conical"
    ],
    "missing": [
      "optimization"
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
      "uid": "pattern:cffdb8a6eed2f023",
      "name": "simple-input method frequency optimization line",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.4 Compound Examples / 8.4.7 Iterative optimization / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_140033_862f99f6/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_140033_862f99f6/answer.md
Question: simple input line keyword to request a TDDFT or TDA or CIS calculation, e.g. TDDFT keyword on the simple input line, is TDA a valid simple keyword
Answer excerpt:
# ORCA manual KG answer

## Question

simple input line keyword to request a TDDFT or TDA or CIS calculation, e.g. TDDFT keyword on the simple input line, is TDA a valid simple keyword

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: simple. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TDA @ 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
TDA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Generate CD tables for the section example: The following input example may be used to generate the CD tables presented in this section: !B3LYP def2-QZVPP %CIS Nroots 4 Tda false Docd true DoDipoleLength true DoDipoleVelocity true DoFullSemiclassical true END * xyz 0 1 ...
- [SyntaxOption] Tda: Tda false
- [SyntaxOption] Docd: To initiate these calculations, the keyword DoCD should be set to true.
- [SyntaxBlock] %CIS: %CIS
- [SyntaxPattern] !B3LYP def2-QZVPP: !B3LYP def2-QZVPP
- [TemplateVariable] DoFullSemiclassical: There are three available implementations, which involve utilizing the length or velocity representations for the electric dipole moment, and also using the FFMIO, selected by including the keywords DoDipoleLength, DoDipoleVelocity, and DoFullSemiclassical respectively.

...
DoFullSemiclassical true
- [TemplateVariable] DoCD: To initiate these calculations, the keyword DoCD should be set to true.

... 
Docd true

## [S
...CONTENT_TRUNCATED...
ion Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] Tda @ 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0
Tda false

## [SyntaxBlock] %CIS @ 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0
%CIS

## [SyntaxPattern] simple input keyword line @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.7 Simple Keyword Lines / ORCA_manual_6_1_0
The syntax for this "simple input" is line-oriented. A keyword line starts with the "!" sign and can contain any number of space-separated keywords. The input file can contain any number of keyword lines and they do not need to be at the beginning

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:272513685d04d18b
- section:a8a631bdf3b2e6d7
- block:7c287728bad99d4d
- option:272513685d04d18b
- block:af8a2f968df949d6
- pattern:b3538df7567835c2
- pattern:10155c5b71deefc7: simple input keyword overwrite behavior | SyntaxPattern | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0
- pattern:e09e6dad8590f303: ORCA simple input example | SyntaxPattern | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, tda, cis, line, simple
- matched: tda, tddft, cis, line
- missing: simple
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:272513685d04d18b: Tda
- block:7c287728bad99d4d: %TDDFT
- pattern:b3538df7567835c2: simple input keyword line
- block:af8a2f968df949d6: %CIS

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:272513685d04d18b"
    },
    {
      "uid": "section:a8a631bdf3b2e6d7"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:272513685d04d18b"
    },
    {
      "uid": "block:af8a2f968df949d6"
    },
    {
      "uid": "pattern:b3538df7567835c2"
    },
    {
      "uid": "pattern:10155c5b71deefc7",
      "name": "simple input keyword overwrite behavior",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:e09e6dad8590f303",
      "name": "ORCA simple input example",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0"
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
      "tda",
      "cis",
      "line",
      "simple"
    ],
    "matched": [
      "tda",
      "tddft",
      "cis",
      "line"
    ],
    "missing": [
      "simple"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:272513685d04d18b",
      "name": "Tda",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0",
      "matched_literals": [
        "tda"
      ]
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft",
        "cis"
      ]
    },
    {
      "uid": "pattern:b3538df7567835c2",
      "name": "simple input keyword line",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.7 Simple Keyword Lines / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:af8a2f968df949d6",
      "name": "%CIS",
      "kind": "SyntaxBlock",
      "source": "5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_140034_2940903c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260910_215511_5edef5bb/artifacts/evidence/kg_queries/20260910_140034_2940903c/answer.md
Question: how to request spin flip TDA calculation, the simple keyword and the %tddft block, unrestricted triplet reference, doSF
Answer excerpt:
# ORCA manual KG answer

## Question

how to request spin flip TDA calculation, the simple keyword and the %tddft block, unrestricted triplet reference, doSF

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: dosf, simple. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Keyword overwrite behavior @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0
Some simple input keywords set multiple internal variables. Therefore, it is possible for one keyword to overwrite an option, set by another keyword.

## [Conceptual context] TDA @ 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
TDA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Understand ORCA input precedence and normalization: In more complicated calculations, the input can get quite involved. Therefore it is worth knowing how it is internally processed by the program.
- [SyntaxOption] SpecialGridIntacc: SpecialGridIntacc 8, 8, 8
- [SyntaxOption] correlation: correlation C_LYP
- [SyntaxOption] functional: functional BP86
- [SyntaxOption] SpecialGridAtoms: SpecialGridAtoms[1] 26, 27 ... SpecialGridAtoms 28, 29
- [SyntaxParameter] BLYP: ! UKS BLYP def2-SVP
- [SyntaxParameter] PBE: ! PBE def2-SVP RKS

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on th
...CONTENT_TRUNCATED...
CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxPattern] simple input keyword line @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.7 Simple Keyword Lines / ORCA_manual_6_1_0
The syntax for this "simple input" is line-oriented. A keyword line starts with the "!" sign and can contain any number of space-separated keywords. The input file can contain any number of keyword lines and they do not need to be at the beginning

## [SyntaxPattern] %tddft / FIRKEEPFIRSTREF TRUE @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0
%tddft
NRoots 5
IRoot 3
FOLLOWIROOT TRUE
FIRKEEPFIRSTREF TRUE # default false
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:26f070a7e665fdad
- environmentvariable:272513685d04d18b
- section:f3e311058078c49d
- block:7c287728bad99d4d
- pattern:b3538df7567835c2
- pattern:a65ef47329090dea
- pattern:10155c5b71deefc7: simple input keyword overwrite behavior | SyntaxPattern | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0
- pattern:d9407f54fc198673: %TDDFT / NROOTS 5 / IROOT 3 / END | SyntaxPattern | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tda, tddft, dosf, simple
- matched: tda, tddft
- missing: dosf, simple
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- environmentvariable:272513685d04d18b: TDA
- pattern:10155c5b71deefc7: simple input keyword overwrite behavior
- section:f3e311058078c49d: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:26f070a7e665fdad"
    },
    {
      "uid": "environmentvariable:272513685d04d18b"
    },
    {
      "uid": "section:f3e311058078c49d"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "pattern:b3538df7567835c2"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:10155c5b71deefc7",
      "name": "simple input keyword overwrite behavior",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:d9407f54fc198673",
      "name": "%TDDFT / NROOTS 5 / IROOT 3 / END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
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
      "tda",
      "tddft",
      "dosf",
      "simple"
    ],
    "matched": [
      "tda",
      "tddft"
    ],
    "missing": [
      "dosf",
      "simple"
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
      "uid": "environmentvariable:272513685d04d18b",
      "name": "TDA",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "tda"
      ]
    },
    {
      "uid": "pattern:10155c5b71deefc7",
      "name": "simple input keyword overwrite behavior",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:f3e311058078c49d",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.2 Input Priority and Processing Order / ORCA_manual_6_1_0"
    }
  ]
}

