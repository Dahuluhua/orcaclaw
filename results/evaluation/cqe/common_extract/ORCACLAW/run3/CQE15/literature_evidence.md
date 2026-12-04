## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113503_c1ba85ce/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113503_c1ba85ce/answer.md
Question: How to locate conical intersections and minimum energy crossing points (MECP) with TDDFT TDA in ORCA 6.0, including the %tddft and OptTS / SurfCross / MECP syntax?
Answer excerpt:
# ORCA manual KG answer

## Question

How to locate conical intersections and minimum energy crossing points (MECP) with TDDFT TDA in ORCA 6.0, including the %tddft and OptTS / SurfCross / MECP syntax?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: surfcross. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TDA @ 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
TDA

## [Conceptual context] MECP @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
MECP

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

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxCommand] ! OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 11
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:272513685d04d18b
- environmentvariable:7e453de9e6b4d28d
- section:89310437b72fe769
- block:7c287728bad99d4d
- option:cc8c9437ff7c790b
- command:697dfe5b77277310
- section:875760bc905650c6: 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0 | Section | 4 Structure and Reactivity > 4.10 Minimum Energy Crossing Points (MECP) > ORCA_manual_6_1_0
- section:a14e0ca057b5bc60: 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0 | Section | 4 Structure and Reactivity > 4.10 Minimum Energy Crossing Points (MECP) > 4.10.1 Keywords > ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mecp, tddft, tda, optts, surfcross
- matched: optts, tda, mecp, tddft
- missing: surfcross
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- environmentvariable:272513685d04d18b: TDA
- environmentvariable:7e453de9e6b4d28d: MECP
- block:7c287728bad99d4d: %TDDFT

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:272513685d04d18b"
    },
    {
      "uid": "environmentvariable:7e453de9e6b4d28d"
    },
    {
      "uid": "section:89310437b72fe769"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "command:697dfe5b77277310"
    },
    {
      "uid": "section:875760bc905650c6",
      "name": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "4 Structure and Reactivity > 4.10 Minimum Energy Crossing Points (MECP) > ORCA_manual_6_1_0"
    },
    {
      "uid": "section:a14e0ca057b5bc60",
      "name": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "4 Structure and Reactivity > 4.10 Minimum Energy Crossing Points (MECP) > 4.10.1 Keywords > ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 11,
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
      "tddft",
      "tda",
      "optts",
      "surfcross"
    ],
    "matched": [
      "optts",
      "tda",
      "mecp",
      "tddft"
    ],
    "missing": [
      "surfcross"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:cc8c9437ff7c790b",
      "name": "OptTS",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "optts"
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
      "uid": "environmentvariable:7e453de9e6b4d28d",
      "name": "MECP",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0",
      "matched_literals": [
        "mecp"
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


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113513_7d2feacf/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113513_7d2feacf/answer.md
Question: ORCA "%geom" block MECP and surface-crossing / SurfCrossNacMecp / SurfCrossOpt syntax and keywords for minimum energy crossing point optimization
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA "%geom" block MECP and surface-crossing / SurfCrossNacMecp / SurfCrossOpt syntax and keywords for minimum energy crossing point optimization

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: surfcrossnacmecp. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] MECP @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
MECP

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxCommand] ! B3LYP TZVP Opt SurfCrossOpt SlowConv @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
```\n! B3LYP TZVP Opt SurfCrossOpt SlowConv\n%mecp\nMult 4\nend\n* xyz +1 6\nFe 0.000000 0.000000 0.000000\nO 0.000000 0.000000 1.670000\n*\n```

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOpt

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:7e453de9e6b4d28d
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- option:3750ad3a142338ee
- command:04fc0fba81d0ab3a
- command:95f0b9202b25eec4
- block:8b756fe2db814cfd: %geom | SyntaxBlock | 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
- pattern:7152aa45b38c7172: %GEOM EnforceStrictConvergence FALSE END | SyntaxPattern | 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: geom, mecp, surfcrossnacmecp, surfcrossopt
- matched: surfcrossopt, geom, mecp
- missing: surfcrossnacmecp
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- block:8b756fe2db814cfd: %geom
- environmentvariable:7e453de9e6b4d28d: MECP
- block:7423ba74f93a4aac: % geom

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:7e453de9e6b4d28d"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "command:04fc0fba81d0ab3a"
    },
    {
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:7152aa45b38c7172",
      "name": "%GEOM EnforceStrictConvergence FALSE END",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0"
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
      "geom",
      "mecp",
      "surfcrossnacmecp",
      "surfcrossopt"
    ],
    "matched": [
      "surfcrossopt",
      "geom",
      "mecp"
    ],
    "missing": [
      "surfcrossnacmecp"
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
    },
    {
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113515_493f25da/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113515_493f25da/answer.md
Question: ORCA spin-flip TDDFT SF-TDA SF keyword %tddft DoSF SF and triplet reference for describing biradical twisted ethylene conical intersection
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA spin-flip TDDFT SF-TDA SF keyword %tddft DoSF SF and triplet reference for describing biradical twisted ethylene conical intersection

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: tddft, dosf. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SF-TDA @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
The collinear spin-flip version of CIS/TDA (always starting from an open-shell reference!) can be invoked in a similar manner, using: %tddft Nroots 5 sf true end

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

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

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

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:297dba9348e69c0d
- section:89310437b72fe769
- block:7c287728bad99d4d
- option:60d31eb37595dd44
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- section:5fe8d7c0f3d0e514: 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0 | Section | 5 Spectroscopy and Properties > 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA > 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) > ORCA_manual_6_1_0
- pattern:f1b58ec02d5e84f5: !def2-SVP USESYM | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, sftda, sf, dosf
- matched: sftda, sf
- missing: tddft, dosf
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:60d31eb37595dd44: SF
- concept:297dba9348e69c0d: SF-TDA
- block:7c287728bad99d4d: %TDDFT
- section:89310437b72fe769: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:297dba9348e69c0d"
    },
    {
      "uid": "section:89310437b72fe769"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "section:5fe8d7c0f3d0e514",
      "name": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties > 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA > 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) > ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:f1b58ec02d5e84f5",
      "name": "!def2-SVP USESYM",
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "tddft",
      "sftda",
      "sf",
      "dosf"
    ],
    "matched": [
      "sftda",
      "sf"
    ],
    "missing": [
      "tddft",
      "dosf"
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
        "sftda"
      ]
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:89310437b72fe769",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113525_4eb25b1b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113525_4eb25b1b/answer.md
Question: ORCA conical intersection optimization syntax for same-spin S0/S1 CI using TDDFT: "ConicalIntersect" and "CIroot" keywords and how to specify two states in the %geom block
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA conical intersection optimization syntax for same-spin S0/S1 CI using TDDFT: "ConicalIntersect" and "CIroot" keywords and how to specify two states in the %geom block

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s0, s1, conicalintersect. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] 0.500000: while for atoms three bonds apart depends on the type of force field, and in this case is 0.5
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxParameter] "chignolin.lj" @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% ljcoefficients "chignolin.lj"

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxPattern] %geom / InHessName Hessian input pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom
inhess Read # this command comes with:
InHessName "yourHessian.hess" # filename of Hessian input file
end

## [SyntaxParameter] "chignolin.pc" @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% pointcharges "chignolin.pc"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:fa28e27a49676496
- block:7c287728bad99d4d
- param:976100ed69c7a1a0
- block:7423ba74f93a4aac
- pattern:e8805ea217b62936
- param:6bd2bf0f50891ce2
- option:d178923285d63e99: constraints | SyntaxOption | 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: s0, s1, ci, tddft, conicalintersect
- matched: tddft, ci
- missing: s0, s1, conicalintersect
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- block:7423ba74f93a4aac: % geom
- section:fa28e27a49676496: Same-section syntax evidence
- pattern:e8805ea217b62936: %geom / InHessName Hessian input pattern

Sources:
{
  "citations": [
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "param:976100ed69c7a1a0"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "pattern:e8805ea217b62936"
    },
    {
      "uid": "param:6bd2bf0f50891ce2"
    },
    {
      "uid": "option:d178923285d63e99",
      "name": "constraints",
      "kind": "SyntaxOption",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:7f021a1415b86f2d",
      "name": "end",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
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
      "s0",
      "s1",
      "ci",
      "tddft",
      "conicalintersect"
    ],
    "matched": [
      "tddft",
      "ci"
    ],
    "missing": [
      "s0",
      "s1",
      "conicalintersect"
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
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:fa28e27a49676496",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:e8805ea217b62936",
      "name": "%geom / InHessName Hessian input pattern",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113527_784771b8/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113527_784771b8/answer.md
Question: ORCA MECP %mecp block keywords: Mult, End, and how to specify the two potential energy surfaces for minimum energy crossing point between different spin states
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA MECP %mecp block keywords: Mult, End, and how to specify the two potential energy surfaces for minimum energy crossing point between different spin states

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## %mecp: [UseCase] Find a minimum energy crossing point between two spin states @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
The MECP optimization allows the user to optimize to structures where two different potential energy surfaces (PES1 and PES2) cross each other... For systems with more than two atoms a scan is not sufficient any more and you have to use the MECP optimization.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- usecase:4358891fc92911d4
- concept:572c4c7d3bb900f2: mecp block | Concept | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
- block:42e6be89727f5093: %mecp | SyntaxBlock | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- environmentvariable:7e453de9e6b4d28d: MECP | EnvironmentVariable | 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
- concept:b5c54edf9973d8bd: MECP optimization | Concept | 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
- concept:9a2a0deb187f1ac3: MECP effective Hessian calculation | Concept | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- pattern:bf75647c9ce80079: MECP optimization input example | SyntaxPattern | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
- section:875760bc905650c6: Same-section syntax evidence | Section | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0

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
- concept:b5c54edf9973d8bd: MECP optimization
- concept:9a2a0deb187f1ac3: MECP effective Hessian calculation
- pattern:bf75647c9ce80079: MECP optimization input example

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
      "uid": "pattern:bf75647c9ce80079",
      "name": "MECP optimization input example",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:8
...CONTENT_TRUNCATED...
taxBlock",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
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
      "uid": "pattern:bf75647c9ce80079",
      "name": "MECP optimization input example",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113537_f368e36c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113537_f368e36c/answer.md
Question: ORCA %geom Conical Intersection optimization keywords: "Conical" "NStates" "CI" block, how to optimize a conical intersection between two same-spin states
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %geom Conical Intersection optimization keywords: "Conical" "NStates" "CI" block, how to optimize a conical intersection between two same-spin states

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nstates, ci, optimization. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] conical @ 4 Structure and Reactivity / 4.9 Conical Intersections / ORCA_manual_6_1_0
conical

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxBlock] % geom: % geom
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"
- [SyntaxParameter] 0.500000: while for atoms three bonds apart depends on the type of force field, and in this case is 0.5
- [SyntaxCommand] ElectronicState: system.electronicState = pMolecule.ElectronicState(charge=-1, multiplicity=1)

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxPattern] %casscf / CI-specific settings / ci / end @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0
%casscf
...
CI specific settings
ci
MaxIter 64
...
end
end

## [SyntaxPattern] %geom / InHessName Hessian input pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom
inhess Read # this command comes with:
InHessName "yourHessian.hess" # filename of Hessian input file
end

## [SyntaxOption] constraints @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
constraints

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:ef375dc0871cb5f6
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- pattern:3607c7f9a47558f9
- pattern:e8805ea217b62936
- option:d178923285d63e99
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
- block:9f6a9d7dc5557e60: %casscf | SyntaxBlock | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: geom, nstates, ci, conical, optimization
- matched: geom, conical
- missing: nstates, ci, optimization
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- concept:ef375dc0871cb5f6: conical
- pattern:3607c7f9a47558f9: %casscf / CI-specific settings / ci / end
- section:fa28e27a49676496: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:ef375dc0871cb5f6"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "pattern:3607c7f9a47558f9"
    },
    {
      "uid": "pattern:e8805ea217b62936"
    },
    {
      "uid": "option:d178923285d63e99"
    },
    {
      "uid": "option:7f021a1415b86f2d",
      "name": "end",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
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
      "geom",
      "nstates",
      "ci",
      "conical",
      "optimization"
    ],
    "matched": [
      "geom",
      "conical"
    ],
    "missing": [
      "nstates",
      "ci",
      "optimization"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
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
      "uid": "pattern:3607c7f9a47558f9",
      "name": "%casscf / CI-specific settings / ci / end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:fa28e27a49676496",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113547_e31a5fa2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113547_e31a5fa2/answer.md
Question: ORCA "ConicalIntersection" keyword and %geom Conical block, "Trust" "IRoot" settings to optimize minimum energy conical intersection between S0 and S1 states
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA "ConicalIntersection" keyword and %geom Conical block, "Trust" "IRoot" settings to optimize minimum energy conical intersection between S0 and S1 states

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: conicalintersection, s0. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The id on the last column is -1 for MM atoms and is equal to the atom number for the QM atoms.: The id on the last column is -1 for MM atoms and is equal to the atom number for the QM atoms.
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxParameter] s1 @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
Variable s1 = "alpha"; ... if (s1=s2) ... if (s1="alpha") ...

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxPattern] IROOT= n: energy au eV cm**-1 @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.4 Excited States with ADC2 / ORCA_manual_6_1_0
IROOT= 1: 0.146914 au 3.998 eV 32243.8 cm**-1

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:e888117612c7316f
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- param:8ddf878039b70767
- block:8b756fe2db814cfd
- pattern:9fb43d8ccd09e0a4
- pattern:70d21d10dee7b274: IROOT= <n>: <energy> au <energy> eV <energy> cm**-1 | SyntaxPattern | 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.6 Excited States with IH-FSMR-CCSD / ORCA_manual_6_1_0
- pattern:7152aa45b38c7172: %GEOM EnforceStrictConvergence FALSE END | SyntaxPattern | 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: conicalintersection, geom, iroot, s0, s1
- matched: iroot, geom, s1
- missing: conicalintersection, s0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:8b756fe2db814cfd: %geom
- param:8ddf878039b70767: s1
- environmentvariable:e888117612c7316f: IROOT
- block:7423ba74f93a4aac: % geom

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:e888117612c7316f"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "param:8ddf878039b70767"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "pattern:9fb43d8ccd09e0a4"
    },
    {
      "uid": "pattern:70d21d10dee7b274",
      "name": "IROOT= <n>: <energy> au <energy> eV <energy> cm**-1",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.6 Excited States with IH-FSMR-CCSD / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:7152aa45b38c7172",
      "name": "%GEOM EnforceStrictConvergence FALSE END",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0"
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
      "conicalintersection",
      "geom",
      "iroot",
      "s0",
      "s1"
    ],
    "matched": [
      "iroot",
      "geom",
      "s1"
    ],
    "missing": [
      "conicalintersection",
      "s0"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "param:8ddf878039b70767",
      "name": "s1",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0",
      "matched_literals": [
        "s1"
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
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113613_ba4b2104/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113613_ba4b2104/answer.md
Question: the complete input template for optimizing a conical intersection in ORCA, including the %geom Conical block and how to specify two states, IRoot, and the SurfCrossNAC keyword
Answer excerpt:
# ORCA manual KG answer

## Question

the complete input template for optimizing a conical intersection in ORCA, including the %geom Conical block and how to specify two states, IRoot, and the SurfCrossNAC keyword

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: surfcrossnac. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

## [Conceptual context] conical @ 4 Structure and Reactivity / 4.9 Conical Intersections / ORCA_manual_6_1_0
conical

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxBlock] %CONICAL @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
%CONICAL
METHOD GRADIENT_PROJECTION #or simply GP
END

## [UseCase] Request a conical intersection minimum between two excited states @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
In an analogous way, the conical intersection minima between two excited states can be requested by selection both an IROOT and a JROOT, shown below.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:e888117612c7316f
- concept:ef375dc0871cb5f6
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- block:39f96b6cf2ce015a
- usecase:a4a72dad189801b0
- block:8b756fe2db814cfd: %geom | SyntaxBlock | 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
- templatevar:62f5af543c819e4b: CONICAL block | TemplateVariable | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: geom, iroot, surfcrossnac, conical
- matched: iroot, geom, conical
- missing: surfcrossnac
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:8b756fe2db814cfd: %geom
- environmentvariable:e888117612c7316f: IROOT
- concept:ef375dc0871cb5f6: conical
- block:7423ba74f93a4aac: % geom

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
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "block:39f96b6cf2ce015a"
    },
    {
      "uid": "usecase:a4a72dad189801b0"
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:62f5af543c819e4b",
      "name": "CONICAL block",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0"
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
      "geom",
      "iroot",
      "surfcrossnac",
      "conical"
    ],
    "matched": [
      "iroot",
      "geom",
      "conical"
    ],
    "missing": [
      "surfcrossnac"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113623_01b0327a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113623_01b0327a/answer.md
Question: ORCA complete example input for S0-S1 conical intersection optimization using gradient projection: the %geom Conical, %conical block with IROOT and JROOT, and the "Conical" or "CIroot" keywords shown in full template
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA complete example input for S0-S1 conical intersection optimization using gradient projection: the %geom Conical, %conical block with IROOT and JROOT, and the "Conical" or "CIroot" keywords shown in full template

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s0s1. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

## [Conceptual context] conical @ 4 Structure and Reactivity / 4.9 Conical Intersections / ORCA_manual_6_1_0
conical

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Request a conical intersection minimum between two excited states: In an analogous way, the conical intersection minima between two excited states can be requested by selection both an IROOT and a JROOT, shown below.
- [SyntaxOption] SF: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
- [SyntaxOption] IROOTMULT: IROOTMULT TRIPLET would search in the triplet PES
- [SyntaxOption] JROOT: JROOT 1
- [SyntaxPattern] TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187: TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxOption] iroot @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0
iroot 0 # root for given imult counting from zero

## [SyntaxOption] JROOT @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
JROOT 1

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:e888117612c7316f
- concept:ef375dc0871cb5f6
- section:df12d23db0203c04
- block:8b756fe2db814cfd
- option:e888117612c7316f
- option:432a9b7e8ae2eb52
- usecase:a4a72dad189801b0: Request a conical intersection minimum between two excited states | UseCase | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
- usecase:bdb90fd48ffd3d84: iroot 1 # Change to 2 for S2-S0 IC rate, etc. | UseCase | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.5 Internal Conversion Rates (unpublished) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: s0s1, geom, conical, iroot, jroot
- matched: iroot, geom, conical, jroot
- missing: s0s1
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:8b756fe2db814cfd: %geom
- option:432a9b7e8ae2eb52: JROOT
- environmentvariable:e888117612c7316f: IROOT
- concept:ef375dc0871cb5f6: conical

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
      "uid": "section:df12d23db0203c04"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "option:e888117612c7316f"
    },
    {
      "uid": "option:432a9b7e8ae2eb52"
    },
    {
      "uid": "usecase:a4a72dad189801b0",
      "name": "Request a conical intersection minimum between two excited states",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:bdb90fd48ffd3d84",
      "name": "iroot 1 # Change to 2 for S2-S0 IC rate, etc.",
      "kind": "UseCase",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.5 Internal Conversion Rates (unpublished) / ORCA_manual_6_1_0"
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
      "s0s1",
      "geom",
      "conical",
      "iroot",
      "jroot"
    ],
    "matched": [
      "iroot",
      "geom",
      "conical",
      "jroot"
    ],
    "missing": [
      "s0s1"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "option:432a9b7e8ae2eb52",
      "name": "JROOT",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "jroot"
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


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113928_35df7ddb/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_113928_35df7ddb/answer.md
Question: ORCA %geom "Conical" keyword to switch on conical intersection optimization, and the exact %conical METHOD GRADIENT_PROJECTION plus IROOT JROOT template for two same-spin states, full example
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %geom "Conical" keyword to switch on conical intersection optimization, and the exact %conical METHOD GRADIENT_PROJECTION plus IROOT JROOT template for two same-spin states, full example

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: method. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

## [Conceptual context] GRADIENT_PROJECTION @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
GRADIENT_PROJECTION

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] %CONICAL / METHOD GRADIENT_PROJECTION / END @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
```
%CONICAL
METHOD GRADIENT_PROJECTION #or simply GP
END
```

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxBlock] %CONICAL @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
%CONICAL
METHOD GRADIENT_PROJECTION #or simply GP
END

## [SyntaxOption] method @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
``` %method
method HF
END ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:e888117612c7316f
- environmentvariable:54ef7360dce708a0
- pattern:5a622a0a5993f605
- block:8b756fe2db814cfd
- block:39f96b6cf2ce015a
- option:ea9f6aca279138c5
- templatevar:76c08488be79a3bc: METHOD value | TemplateVariable | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0
- templatevar:62f5af543c819e4b: CONICAL block | TemplateVariable | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: geom, conical, method, gradientprojection, iroot
- matched: conical, iroot, gradientprojection, geom
- missing: method
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:8b756fe2db814cfd: %geom
- block:39f96b6cf2ce015a: %CONICAL
- environmentvariable:e888117612c7316f: IROOT
- environmentvariable:54ef7360dce708a0: GRADIENT_PROJECTION

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:e888117612c7316f"
    },
    {
      "uid": "environmentvariable:54ef7360dce708a0"
    },
    {
      "uid": "pattern:5a622a0a5993f605"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "block:39f96b6cf2ce015a"
    },
    {
      "uid": "option:ea9f6aca279138c5"
    },
    {
      "uid": "templatevar:76c08488be79a3bc",
      "name": "METHOD value",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:62f5af543c819e4b",
      "name": "CONICAL block",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.3 Updated Branching Plane / ORCA_manual_6_1_0"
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
      "geom",
      "conical",
      "method",
      "gradientprojection",
      "iroot"
    ],
    "matched": [
      "conical",
      "iroot",
      "gradientprojection",
      "geom"
    ],
    "missing": [
      "method"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "block:39f96b6cf2ce015a",
      "name": "%CONICAL",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.1 Gradient Projection / ORCA_manual_6_1_0",
      "matched_literals": [
        "conical"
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


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_115028_74628c53/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_115028_74628c53/answer.md
Question: ORCA how to invoke conical intersection geometry optimization: is there a simple input keyword like OptConical or Conical, or a %geom flag "Conical true" or "ConicalCI", and how IRoot JRoot SF are set inside %geom for gradient projection CI
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA how to invoke conical intersection geometry optimization: is there a simple input keyword like OptConical or Conical, or a %geom flag "Conical true" or "ConicalCI", and how IRoot JRoot SF are set inside %geom for gradient projection CI

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: optconical, conicalci. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] 0.500000: while for atoms three bonds apart depends on the type of force field, and in this case is 0.5

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxOption] JROOT @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
JROOT 1

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxPattern] IROOT= n: energy au eV cm**-1 @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.4 Excited States with ADC2 / ORCA_manual_6_1_0
IROOT= 1: 0.146914 au 3.998 eV 32243.8 cm**-1

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:e888117612c7316f
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- option:432a9b7e8ae2eb52
- block:8b756fe2db814cfd
- pattern:9fb43d8ccd09e0a4
- chunk:1b07e6e6bc17c99b: Chunk 429 | Chunk | Chunk 429
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: optconical, geom, conicalci, iroot, jroot
- matched: iroot, geom, jroot
- missing: optconical, conicalci
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:8b756fe2db814cfd: %geom
- option:432a9b7e8ae2eb52: JROOT
- environmentvariable:e888117612c7316f: IROOT
- block:7423ba74f93a4aac: % geom

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:e888117612c7316f"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:432a9b7e8ae2eb52"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "pattern:9fb43d8ccd09e0a4"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "optconical",
      "geom",
      "conicalci",
      "iroot",
      "jroot"
    ],
    "matched": [
      "iroot",
      "geom",
      "jroot"
    ],
    "missing": [
      "optconical",
      "conicalci"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "option:432a9b7e8ae2eb52",
      "name": "JROOT",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "jroot"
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
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_115115_2174d654/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_twisted_ethylene_c2h4_20260911_193413_c036a815/artifacts/evidence/kg_queries/20260911_115115_2174d654/answer.md
Question: ORCA section 4.9.4 CI minima between excited states: show the full example input for conical intersection optimization including the %geom block with Conical keyword, IRoot, JRoot, and the "CI on S0/S1" or "Conical" trigger line, and how IROOTMULT and SF are used
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA section 4.9.4 CI minima between excited states: show the full example input for conical intersection optimization including the %geom block with Conical keyword, IRoot, JRoot, and the "CI on S0/S1" or "Conical" trigger line, and how IROOTMULT and SF are used

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s0. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

## [Conceptual context] usej true # Use Duschinsky rotation (recommended) @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.5 Internal Conversion Rates (unpublished) / ORCA_manual_6_1_0
usej true # Use Duschinsky rotation (recommended)

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Request a conical intersection minimum between two excited states: In an analogous way, the conical intersection minima between two excited states can be requested by selection both an IROOT and a JROOT, shown below.
- [SyntaxOption] SF: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
- [SyntaxOption] IROOTMULT: IROOTMULT TRIPLET would search in the triplet PES
- [SyntaxOption] JROOT: JROOT 1
- [SyntaxPattern] TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187: TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxOption] JROOT @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
JROOT 1

## [UseCase] iroot 1 # Change to 2 for S2-S0 IC rate, etc. @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.5 Internal Conversion Rates (unpublished) / ORCA_manual_6_1_0
iroot 1 # Change to 2 for S2-S0 IC rate, etc.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:e888117612c7316f
- recommendation:6f55f2a51868c8b0
- section:df12d23db0203c04
- block:7423ba74f93a4aac
- option:432a9b7e8ae2eb52
- usecase:bdb90fd48ffd3d84
- block:8b756fe2db814cfd: %geom | SyntaxBlock | 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
- usecase:a4a72dad189801b0: Request a conical intersection minimum between two excited states | UseCase | 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ci, geom, iroot, jroot, s0
- matched: iroot, geom, jroot, ci
- missing: s0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:8b756fe2db814cfd: %geom
- option:432a9b7e8ae2eb52: JROOT
- environmentvariable:e888117612c7316f: IROOT
- block:7423ba74f93a4aac: % geom

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:e888117612c7316f"
    },
    {
      "uid": "recommendation:6f55f2a51868c8b0"
    },
    {
      "uid": "section:df12d23db0203c04"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:432a9b7e8ae2eb52"
    },
    {
      "uid": "usecase:bdb90fd48ffd3d84"
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:a4a72dad189801b0",
      "name": "Request a conical intersection minimum between two excited states",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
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
      "geom",
      "iroot",
      "jroot",
      "s0"
    ],
    "matched": [
      "iroot",
      "geom",
      "jroot",
      "ci"
    ],
    "missing": [
      "s0"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "option:432a9b7e8ae2eb52",
      "name": "JROOT",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "jroot"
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
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}

